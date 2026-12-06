#!/usr/bin/env python3
"""Fetch live GitHub OSS metrics, generate light/dark SVGs, and sync README numbers.

Uses only the Python 3 standard library so GitHub Actions runs in seconds with zero deps.
"""

from __future__ import annotations

import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

USERNAME = "wycocoyu"

THEMES = {
    "dark": {
        "canvas": "#0d1117",
        "card": "#161b22",
        "subcard": "#0d1117",
        "border": "#30363d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "blue": "#58a6ff",
        "green": "#3fb950",
        "purple": "#a371f7",
        "amber": "#d29922",
        "divider": "#21262d",
    },
    "light": {
        "canvas": "#ffffff",
        "card": "#f6f8fa",
        "subcard": "#ffffff",
        "border": "#d0d7de",
        "text": "#1f2328",
        "muted": "#57606a",
        "blue": "#0969da",
        "green": "#1a7f37",
        "purple": "#8250df",
        "amber": "#9a6700",
        "divider": "#d8dee4",
    },
}

REPO_DOMAIN = {
    "volcengine/OpenViking": "context",
    "oceanbase/powercontext": "context",
    "trycua/cua": "runtime",
    "TencentCloud/Octop": "runtime",
    "Tencent/LoopForge": "runtime",
    "agegr/pi-web": "runtime",
    "prevalentWare/opencode-goal-plugin": "runtime",
    "makecindy/cindy": "desktop",
    "heypandax/pairlet": "desktop",
    "weidong-repo/AIResume": "desktop",
    "mark3labs/mcp-go": "infra",
    "amplifthq/openmeld": "infra",
    "apache/dubbo-admin": "infra",
    "apache/incubator-seata-go": "infra",
}

CURATED_DESCRIPTIONS = {
    "volcengine/OpenViking": "read_visible prefetch",
    "agegr/pi-web": "append-mode subagent ctx",
    "oceanbase/powercontext": "ephemeral st_dev identity",
    "trycua/cua": "cua-driver clip & compress",
    "TencentCloud/Octop": "GitHub & Gitea MCP",
    "makecindy/cindy": "macOS split-view seams",
    "Tencent/LoopForge": "ZCode CLI & clone guard",
    "mark3labs/mcp-go": "AddTaskTool & SSE docs",
    "apache/dubbo-admin": "async eventbus & cache",
    "apache/incubator-seata-go": "RM undo log codec & exit",
}

TRACKED_EXTERNAL_REPOS = list(REPO_DOMAIN.keys())


def gh_get(path: str, token: str | None) -> dict:
    url = f"https://api.github.com{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "wycocoyu-profile-sync",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fmt_stars(n: int) -> str:
    if n >= 1000:
        return f"{n / 1000:.1f}k"
    return str(n)


def shorten_title(title: str, max_len: int = 25) -> str:
    cleaned = re.sub(r"^[a-zA-Z]+(\([^)]*\))?:\s*", "", title).strip()
    cleaned = re.sub(r"\s*\(#\d+\)\s*$", "", cleaned).strip()
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[: max_len - 1].rstrip() + "…"


def fetch_live_metrics() -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

    agy_repo = gh_get(f"/repos/{USERNAME}/agy-context-dashboard", token)
    cococv_repo = gh_get(f"/repos/{USERNAME}/cococv", token)
    try:
        agy_rel = gh_get(f"/repos/{USERNAME}/agy-context-dashboard/releases/latest", token).get("tag_name", "v1.0.16")
    except urllib.error.HTTPError:
        agy_rel = "v1.0.16"

    all_items: list[dict] = []
    page = 1
    while True:
        q = urllib.parse.quote(f"is:pr is:merged author:{USERNAME} is:public -user:{USERNAME}")
        res = gh_get(f"/search/issues?q={q}&sort=updated&order=desc&per_page=100&page={page}", token)
        items = res.get("items", [])
        all_items.extend(items)
        if len(items) < 100 or page >= 5:
            break
        page += 1

    by_repo: dict[str, list[dict]] = {}
    for it in all_items:
        repo_url = it.get("repository_url", "")
        repo = "/".join(repo_url.rstrip("/").split("/")[-2:])
        by_repo.setdefault(repo, []).append(
            {
                "number": it["number"],
                "title": it["title"],
                "closed_at": it.get("closed_at") or it.get("updated_at") or "",
            }
        )

    total_prs = len(all_items)
    total_repos = len(by_repo)

    domain_counts = {"context": 0, "runtime": 0, "desktop": 0, "infra": 0}
    for repo, prs in by_repo.items():
        dom = REPO_DOMAIN.get(repo, "runtime")
        domain_counts[dom] += len(prs)

    recent_repos = sorted(
        by_repo.items(),
        key=lambda kv: max(p["closed_at"] for p in kv[1]),
        reverse=True,
    )[:6]

    recent_rows: list[tuple[str, str]] = []
    for repo, prs in recent_repos:
        prs_sorted = sorted(prs, key=lambda p: p["number"])
        nums = [p["number"] for p in prs_sorted]
        if len(nums) == 1:
            label = f"{repo}#{nums[0]}"
        elif len(nums) == 2 and len(f"{repo}#{nums[0]},#{nums[1]}") <= 29:
            label = f"{repo}#{nums[0]},#{nums[1]}"
        else:
            label = f"{repo}#{nums[-1]} (+{len(nums) - 1})"
        if len(label) > 29:
            label = label[:28] + "…"
        desc = CURATED_DESCRIPTIONS.get(repo) or shorten_title(prs_sorted[-1]["title"])
        recent_rows.append((label, desc))

    ext_stars: dict[str, int] = {}
    for repo in set(TRACKED_EXTERNAL_REPOS) | set(by_repo.keys()):
        try:
            rinfo = gh_get(f"/repos/{repo}", token)
            ext_stars[repo] = int(rinfo.get("stargazers_count", 0))
        except Exception:
            ext_stars[repo] = 0

    return {
        "agy_stars": int(agy_repo.get("stargazers_count", 407)),
        "agy_forks": int(agy_repo.get("forks_count", 22)),
        "agy_release": agy_rel,
        "cococv_stars": int(cococv_repo.get("stargazers_count", 190)),
        "own_stars": int(agy_repo.get("stargazers_count", 407)) + int(cococv_repo.get("stargazers_count", 190)),
        "total_prs": total_prs,
        "total_repos": total_repos,
        "domain_counts": domain_counts,
        "recent_rows": recent_rows,
        "ext_stars": ext_stars,
        "by_repo": by_repo,
    }


def compute_bar_widths(counts: dict[str, int], total_width: int = 780) -> dict[str, int]:
    keys = ["context", "runtime", "desktop", "infra"]
    total = sum(counts[k] for k in keys) or 1
    raw = {k: max(24, round(total_width * counts[k] / total)) for k in keys}
    diff = total_width - sum(raw.values())
    largest = max(keys, key=lambda k: raw[k])
    raw[largest] += diff
    return raw


def render_bento(t: dict[str, str], m: dict, lang: str = "en") -> str:
    is_dark = t["canvas"] == "#0d1117"
    dot_opacity = "0.14" if is_dark else "0.18"
    spec_opacity = "0.45" if is_dark else "0.8"
    kpi_box_fill = "#0d1117" if is_dark else "#ffffff"

    dc = m["domain_counts"]
    tot = m["total_prs"] or 1
    pct = {k: f"{dc[k] * 100 / tot:.1f}%" for k in dc}
    w = compute_bar_widths(dc, 780)
    x_ctx = 34
    x_run = x_ctx + w["context"] + 4
    x_dsk = x_run + w["runtime"] + 4
    x_inf = x_dsk + w["desktop"] + 4

    agy_s = m["agy_stars"]
    agy_f = m["agy_forks"]
    agy_r = html.escape(m["agy_release"])
    ccv_s = m["cococv_stars"]
    own_s = m["own_stars"]
    prs_n = m["total_prs"]
    rep_n = m["total_repos"]

    if lang == "zh":
        status_label = "在线 · 开源维护者 &amp; AGENT 基础设施"
        hero_title = "AI Agent 基础设施 &amp; 开源维护"
        subtitle = f"维护 agy-context-dashboard (★{agy_s}) 与 CocoCV (★{ccv_s}) · {rep_n} 个开源仓贡献"
        kpi_title = "OPEN SOURCE IMPACT"
        kpi_stars = "自研 Stars"
        kpi_prs = "已合并 PR"
        kpi_repos = "外部开源仓"
        comp_title = f"外部贡献分布 · {prs_n} 个已合并 PR（按领域）"
        comp_tag = "VERIFIED OSS"
        leg1 = f"上下文与记忆 ({pct['context']}): OpenViking, PowerContext"
        leg2 = f"Agent 运行时 ({pct['runtime']}): CUA, Octop, LoopForge, pi-web"
        leg3 = f"桌面端与界面 ({pct['desktop']}): Cindy, Pairlet, AIResume"
        leg4 = f"协议与分布式 ({pct['infra']}): mcp-go, OpenMeld, Dubbo, Seata-Go"
        feed_title = "近期已合并外部 PR 精选"
        p1_desc = "Antigravity 上下文窗口、Token 缓存"
        p1_desc2 = f"命中率与额度仪表盘插件 · {agy_f} forks"
        p2_desc = "AI 对话式 LaTeX PDF 简历与"
        p2_desc2 = "ATS 诊断平台（含 CLI / Skill）"
    else:
        status_label = "ONLINE · OSS MAINTAINER &amp; AGENT INFRA"
        hero_title = "AI Agent Infra &amp; OSS Maintainer"
        subtitle = f"Maintainer of agy-context-dashboard (★{agy_s}) &amp; CocoCV (★{ccv_s}) · {rep_n} OSS Repos"
        kpi_title = "OPEN SOURCE IMPACT"
        kpi_stars = "Own Stars"
        kpi_prs = "Merged PRs"
        kpi_repos = "OSS Repos"
        comp_title = f"Contribution Composition · {prs_n} External Merged PRs"
        comp_tag = "VERIFIED OSS"
        leg1 = f"Context &amp; Memory ({pct['context']}): OpenViking, PowerContext"
        leg2 = f"Agent Runtime ({pct['runtime']}): CUA, Octop, LoopForge, pi-web"
        leg3 = f"Desktop &amp; UI ({pct['desktop']}): Cindy, Pairlet, AIResume"
        leg4 = f"Protocols &amp; Infra ({pct['infra']}): mcp-go, OpenMeld, Dubbo, Seata-Go"
        feed_title = "Recent Merged PRs (External OSS)"
        p1_desc = "Context window, token cache hit rate"
        p1_desc2 = f"&amp; quota telemetry plugin · {agy_f} forks"
        p2_desc = "Full-stack AI Resume &amp; LaTeX PDF"
        p2_desc2 = "editor with ATS diagnostics &amp; CLI Skill"

    rows_svg = "\n".join(
        f'    <g transform="translate(32, {316 + idx * 25})">\n'
        f'      <rect x="0" y="0" width="66" height="18" rx="5" fill="{t["purple"]}" fill-opacity="0.15" stroke="{t["purple"]}" stroke-opacity="0.38"/>\n'
        f'      <circle cx="10" cy="9" r="2.6" fill="{t["purple"]}"/>\n'
        f'      <text x="17" y="12.5" fill="{t["purple"]}" font-size="9.5" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">MERGED</text>\n'
        f'      <text x="76" y="13" fill="{t["text"]}" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{html.escape(repo_pr)}</text>\n'
        f'      <text x="292" y="13" fill="{t["muted"]}" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{html.escape(desc)}</text>\n'
        f'    </g>'
        for idx, (repo_pr, desc) in enumerate(m["recent_rows"])
    )

    uid = f"{'d' if is_dark else 'l'}_{lang}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 492" width="860" height="492" role="img" aria-label="Cocoyu Open Source Bento Dashboard">
  <defs>
    <pattern id="dots_{uid}" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="1" fill="{t['muted']}" fill-opacity="{dot_opacity}"/>
    </pattern>
    <radialGradient id="glow1_{uid}" cx="18%" cy="18%" r="55%">
      <stop offset="0%" stop-color="{t['blue']}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{t['blue']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2_{uid}" cx="85%" cy="82%" r="55%">
      <stop offset="0%" stop-color="{t['purple']}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{t['purple']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="shimmer_{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="barClip_{uid}">
      <rect x="34" y="188" width="792" height="12" rx="4"/>
    </clipPath>
  </defs>

  <rect width="860" height="492" rx="14" fill="url(#dots_{uid})"/>
  <rect width="860" height="492" rx="14" fill="url(#glow1_{uid})"/>
  <rect width="860" height="492" rx="14" fill="url(#glow2_{uid})"/>

  <rect x="16" y="16" width="540" height="114" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <line x1="28" y1="16.5" x2="544" y2="16.5" stroke="{t['blue']}" stroke-opacity="{spec_opacity}" stroke-width="1"/>
  <circle cx="40" cy="44" r="5" fill="{t['green']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="53" y="48" fill="{t['muted']}" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{status_label}</text>
  <text x="34" y="81" fill="{t['text']}" font-size="22" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{hero_title}</text>
  <text x="34" y="108" fill="{t['muted']}" font-size="12.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{subtitle}</text>

  <rect x="572" y="16" width="272" height="114" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <line x1="584" y1="16.5" x2="832" y2="16.5" stroke="{t['amber']}" stroke-opacity="{spec_opacity}" stroke-width="1"/>
  <text x="588" y="42" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{kpi_title}</text>

  <rect x="588" y="54" width="76" height="60" rx="8" fill="{kpi_box_fill}" stroke="{t['border']}" stroke-opacity="0.7"/>
  <text x="626" y="85" text-anchor="middle" fill="{t['amber']}" font-size="23" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{own_s}</text>
  <text x="626" y="104" text-anchor="middle" fill="{t['muted']}" font-size="10.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_stars}</text>

  <rect x="670" y="54" width="76" height="60" rx="8" fill="{kpi_box_fill}" stroke="{t['border']}" stroke-opacity="0.7"/>
  <text x="708" y="85" text-anchor="middle" fill="{t['blue']}" font-size="23" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{prs_n}</text>
  <text x="708" y="104" text-anchor="middle" fill="{t['muted']}" font-size="10.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_prs}</text>

  <rect x="752" y="54" width="76" height="60" rx="8" fill="{kpi_box_fill}" stroke="{t['border']}" stroke-opacity="0.7"/>
  <text x="790" y="85" text-anchor="middle" fill="{t['green']}" font-size="23" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{rep_n}</text>
  <text x="790" y="104" text-anchor="middle" fill="{t['muted']}" font-size="10.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_repos}</text>

  <rect x="16" y="144" width="828" height="108" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="34" y="170" fill="{t['text']}" font-size="13" font-weight="600" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{comp_title}</text>
  <rect x="740" y="155" width="86" height="20" rx="5" fill="{t['green']}" fill-opacity="0.14" stroke="{t['green']}" stroke-opacity="0.35"/>
  <text x="783" y="168.5" text-anchor="middle" fill="{t['green']}" font-size="9.5" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{comp_tag}</text>

  <g clip-path="url(#barClip_{uid})">
    <rect x="{x_ctx}" y="188" width="{w['context']}" height="12" fill="{t['green']}"/>
    <rect x="{x_run}" y="188" width="{w['runtime']}" height="12" fill="{t['purple']}"/>
    <rect x="{x_dsk}" y="188" width="{w['desktop']}" height="12" fill="{t['blue']}"/>
    <rect x="{x_inf}" y="188" width="{w['infra']}" height="12" fill="{t['amber']}"/>
    <rect x="-120" y="188" width="120" height="12" fill="url(#shimmer_{uid})">
      <animate attributeName="x" values="-120;900" dur="4.2s" repeatCount="indefinite"/>
    </rect>
  </g>

  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="11.2" fill="{t['muted']}">
    <circle cx="40" cy="219" r="4" fill="{t['green']}"/><text x="51" y="223">{leg1}</text>
    <circle cx="436" cy="219" r="4" fill="{t['purple']}"/><text x="447" y="223">{leg2}</text>
    <circle cx="40" cy="240" r="4" fill="{t['blue']}"/><text x="51" y="244">{leg3}</text>
    <circle cx="436" cy="240" r="4" fill="{t['amber']}"/><text x="447" y="244">{leg4}</text>
  </g>

  <rect x="16" y="266" width="518" height="210" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="34" y="294" fill="{t['text']}" font-size="13" font-weight="600" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{feed_title}</text>
  <line x1="34" y1="305" x2="516" y2="305" stroke="{t['divider']}" stroke-width="1"/>
  <g>
{rows_svg}
  </g>

  <rect x="548" y="266" width="296" height="98" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <rect x="548" y="278" width="3.5" height="74" rx="1.5" fill="{t['blue']}"/>
  <text x="564" y="293" fill="{t['blue']}" font-size="13" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">agy-context-dashboard</text>
  <rect x="720" y="279" width="48" height="19" rx="5" fill="{t['amber']}" fill-opacity="0.14" stroke="{t['amber']}" stroke-opacity="0.35"/>
  <text x="744" y="292" text-anchor="middle" fill="{t['amber']}" font-size="10" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">★ {agy_s}</text>
  <rect x="774" y="279" width="54" height="19" rx="5" fill="{t['blue']}" fill-opacity="0.14" stroke="{t['blue']}" stroke-opacity="0.35"/>
  <text x="801" y="292" text-anchor="middle" fill="{t['blue']}" font-size="10" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{agy_r}</text>
  <text x="564" y="321" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p1_desc}</text>
  <text x="564" y="340" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p1_desc2}</text>

  <rect x="548" y="378" width="296" height="98" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <rect x="548" y="390" width="3.5" height="74" rx="1.5" fill="{t['purple']}"/>
  <text x="564" y="405" fill="{t['purple']}" font-size="13" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">CocoCV (cococv.cn)</text>
  <rect x="734" y="391" width="48" height="19" rx="5" fill="{t['amber']}" fill-opacity="0.14" stroke="{t['amber']}" stroke-opacity="0.35"/>
  <text x="758" y="404" text-anchor="middle" fill="{t['amber']}" font-size="10" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">★ {ccv_s}</text>
  <rect x="788" y="391" width="40" height="19" rx="5" fill="{t['green']}" fill-opacity="0.14" stroke="{t['green']}" stroke-opacity="0.35"/>
  <text x="808" y="404" text-anchor="middle" fill="{t['green']}" font-size="10" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">MIT</text>
  <text x="564" y="433" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p2_desc}</text>
  <text x="564" y="452" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p2_desc2}</text>
</svg>
"""


def render_stack(t: dict[str, str], m: dict, lang: str = "en") -> str:
    es = m["ext_stars"]
    br = m["by_repo"]

    def s(repo: str, fallback: str) -> str:
        return fmt_stars(es[repo]) if es.get(repo, 0) > 0 else fallback

    def c(repo: str, fallback: int) -> int:
        return len(br.get(repo, [])) or fallback

    prs_n = m["total_prs"]
    agy_s = m["agy_stars"]
    agy_r = html.escape(m["agy_release"])
    ccv_s = m["cococv_stars"]

    if lang == "zh":
        title = "AI Agent 全栈与分布式底座 · 开源贡献版图"
        subtitle = f"{prs_n} 个外部已合并 PR 与自研开源项目在 4 层技术架构上的真实落点"
        l1 = "L1 · 桌面端与开发者交互层"
        l2 = "L2 · AGENT 运行时与沙箱执行层"
        l3 = "L3 · 上下文工程与记忆检索层"
        l4 = "L4 · MCP 协议连接器与分布式基础设施"
    else:
        title = "Open Source Map Across the AI Agent &amp; Backend Stack"
        subtitle = f"{prs_n} merged PRs and flagship OSS projects aligned across 4 architectural layers"
        l1 = "L1 · DESKTOP &amp; DEVELOPER SURFACE"
        l2 = "L2 · AGENT RUNTIME &amp; COMPUTER-USE HARNESS"
        l3 = "L3 · CONTEXT &amp; MEMORY INFRASTRUCTURE"
        l4 = "L4 · MCP CONNECTORS &amp; DISTRIBUTED BACKEND"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 536" width="860" height="536" role="img" aria-label="AI Agent Stack Open Source Map">
  <rect width="860" height="536" rx="14" fill="{t['canvas']}" stroke="{t['border']}" stroke-width="1.5"/>

  <text x="32" y="42" fill="{t['text']}" font-size="18.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{title}</text>
  <text x="32" y="64" fill="{t['muted']}" font-size="12" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{subtitle}</text>

  <line x1="430" y1="88" x2="430" y2="504" stroke="{t['border']}" stroke-width="2" stroke-dasharray="5 4"/>
  <circle cx="430" cy="110" r="4" fill="{t['blue']}">
    <animate attributeName="cy" values="92;500;92" dur="6s" repeatCount="indefinite"/>
  </circle>

  <rect x="28" y="86" width="804" height="94" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="46" y="109" fill="{t['blue']}" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{l1}</text>
  <g transform="translate(46,120)">
    <rect width="244" height="46" rx="8" fill="{t['subcard']}" stroke="{t['blue']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">agy-context-dashboard</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">Creator · ★ {agy_s} · {agy_r}</text>
  </g>
  <g transform="translate(304,120)">
    <rect width="248" height="46" rx="8" fill="{t['subcard']}" stroke="{t['blue']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">makecindy/cindy (★ {s('makecindy/cindy', '11.0k')})</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('makecindy/cindy', 2)} PRs · split-view flicker/seams</text>
  </g>
  <g transform="translate(566,120)">
    <rect width="248" height="46" rx="8" fill="{t['subcard']}" stroke="{t['blue']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">CocoCV &amp; pairlet</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">Creator ★ {ccv_s} · +{c('heypandax/pairlet', 2)} split-pane PRs</text>
  </g>

  <rect x="28" y="196" width="804" height="94" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="46" y="219" fill="{t['purple']}" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{l2}</text>
  <g transform="translate(46,230)">
    <rect width="244" height="46" rx="8" fill="{t['subcard']}" stroke="{t['purple']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">trycua/cua (★ {s('trycua/cua', '34.3k')})</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('trycua/cua', 1)} PR · cua-driver clip/compress</text>
  </g>
  <g transform="translate(304,230)">
    <rect width="248" height="46" rx="8" fill="{t['subcard']}" stroke="{t['purple']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Tencent/LoopForge (★ {s('Tencent/LoopForge', '6.4k')})</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('Tencent/LoopForge', 2)} PRs · ZCode CLI &amp; clone guard</text>
  </g>
  <g transform="translate(566,230)">
    <rect width="248" height="46" rx="8" fill="{t['subcard']}" stroke="{t['purple']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">agegr/pi-web (★ {s('agegr/pi-web', '8.6k')})</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('agegr/pi-web', 1)} PR · append-mode subagent ctx</text>
  </g>

  <rect x="28" y="306" width="804" height="94" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="46" y="329" fill="{t['green']}" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{l3}</text>
  <g transform="translate(46,340)">
    <rect width="376" height="46" rx="8" fill="{t['subcard']}" stroke="{t['green']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">volcengine/OpenViking (★ {s('volcengine/OpenViking', '43.2k')})</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('volcengine/OpenViking', 1)} PR · read_visible prefetch for recalled context</text>
  </g>
  <g transform="translate(438,340)">
    <rect width="376" height="46" rx="8" fill="{t['subcard']}" stroke="{t['green']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">oceanbase/powercontext (★ {s('oceanbase/powercontext', '2.0k')})</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('oceanbase/powercontext', 2)} PRs · prompt editor &amp; ephemeral st_dev fix</text>
  </g>

  <rect x="28" y="416" width="804" height="98" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="46" y="439" fill="{t['amber']}" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{l4}</text>
  <g transform="translate(46,450)">
    <rect width="182" height="46" rx="8" fill="{t['subcard']}" stroke="{t['amber']}" stroke-opacity="0.55"/>
    <text x="10" y="19" fill="{t['text']}" font-size="11.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Octop (★ {s('TencentCloud/Octop', '12.9k')})</text>
    <text x="10" y="36" fill="{t['muted']}" font-size="10" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('TencentCloud/Octop', 2)} PRs · GitHub/Gitea MCP</text>
  </g>
  <g transform="translate(240,450)">
    <rect width="182" height="46" rx="8" fill="{t['subcard']}" stroke="{t['amber']}" stroke-opacity="0.55"/>
    <text x="10" y="19" fill="{t['text']}" font-size="11.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">mcp-go (★ {s('mark3labs/mcp-go', '9.3k')})</text>
    <text x="10" y="36" fill="{t['muted']}" font-size="9.8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('mark3labs/mcp-go', 2)} PRs · AddTaskTool &amp; SSE</text>
  </g>
  <g transform="translate(434,450)">
    <rect width="182" height="46" rx="8" fill="{t['subcard']}" stroke="{t['amber']}" stroke-opacity="0.55"/>
    <text x="10" y="19" fill="{t['text']}" font-size="11.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Dubbo (★ {s('apache/dubbo-admin', '4.1k')})</text>
    <text x="10" y="36" fill="{t['muted']}" font-size="10" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('apache/dubbo-admin', 5)} PRs · async eventbus</text>
  </g>
  <g transform="translate(628,450)">
    <rect width="186" height="46" rx="8" fill="{t['subcard']}" stroke="{t['amber']}" stroke-opacity="0.55"/>
    <text x="10" y="19" fill="{t['text']}" font-size="11.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Seata-Go (★ {s('apache/incubator-seata-go', '1.7k')})</text>
    <text x="10" y="36" fill="{t['muted']}" font-size="10" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{c('apache/incubator-seata-go', 3)} PRs · codec &amp; exit</text>
  </g>
</svg>
"""


def render_playlist(t: dict[str, str], mode: str) -> str:
    vinyl_bg = "#1f2937" if mode == "dark" else "#24292f"
    vinyl_stroke = t["border"] if mode == "dark" else t["muted"]
    track_bar_bg = t["divider"]
    tracks = [
        ("01 · PLAYING", "旅行中忘记", "袁娅维 · 《T.I.A.》", t["green"], t["green"]),
        ("02 · INDIE", "嫉妒", "陈绮贞 · 《让我想一想》", t["blue"], t["border"]),
        ("03 · CLASSIC", "你要的爱", "戴佩妮 · 《怎样》", t["purple"], t["border"]),
        ("04 · CANTO", "苏州河", "薛凯琪 · 《Read Me》", t["amber"], t["border"]),
        ("05 · K-POP", "Ditto", "NewJeans · 《OMG》", t["blue"], t["border"]),
        ("06 · ACOUSTIC", "过季短袖", "廖俊涛 · 《过季短袖》", t["muted"], t["border"]),
        ("07 · MANDOPOP", "当冬夜渐暖", "孙燕姿 · 《是时候》", t["blue"], t["border"]),
        ("08 · BALLAD", "半句再见", "孙燕姿 · 《半句再见》", t["blue"], t["border"]),
        ("09 · SOUL", "Letting Go", "蔡健雅 · 《说到爱》", t["purple"], t["border"]),
        ("10 · K-ROCK", "聚集记忆的时间", "Nell · 기억을 걷는 시간", t["green"], t["border"]),
    ]
    bars_spec = [
        ("14;52;22;46;14", "64;26;56;32;64", "1.1s"), ("42;18;56;26;42", "36;60;22;52;36", "0.9s"),
        ("20;58;30;48;20", "58;20;48;30;58", "1.3s"), ("48;16;44;60;48", "30;62;34;18;30", "1.0s"),
        ("28;60;18;50;28", "50;18;60;28;50", "1.25s"), ("54;22;48;14;54", "24;56;30;64;24", "0.95s"),
        ("18;46;58;24;18", "60;32;20;54;60", "1.15s"), ("36;58;20;44;36", "42;20;58;34;42", "0.85s"),
        ("50;18;54;28;50", "28;60;24;50;28", "1.35s"), ("22;50;16;56;22", "56;28;62;22;56", "1.05s"),
        ("44;24;60;18;44", "34;54;18;60;34", "1.2s"), ("16;48;36;54;16", "62;30;42;24;62", "0.92s"),
        ("56;20;44;30;56", "22;58;34;48;22", "1.28s"), ("26;56;22;46;26", "52;22;56;32;52", "1.08s"),
        ("40;14;52;36;40", "38;64;26;42;38", "0.88s"), ("18;54;28;48;18", "60;24;50;30;60", "1.18s"),
        ("52;24;46;18;52", "26;54;32;60;26", "1.02s"), ("30;58;16;42;30", "48;20;62;36;48", "1.32s"),
        ("46;18;54;26;46", "32;60;24;52;32", "0.96s"), ("20;48;34;58;20", "58;30;44;20;58", "1.14s"),
        ("54;22;40;16;54", "24;56;38;62;24", "1.22s"), ("24;50;18;46;24", "54;28;60;32;54", "0.91s"),
        ("38;16;56;28;38", "40;62;22;50;40", "1.11s"), ("14;44;26;50;14", "64;34;52;28;64", "1.27s"),
    ]
    bars_svg = "\n".join(
        f'      <rect x="{i*13}" y="30" width="8" height="40" rx="3">'
        f'<animate attributeName="height" values="{h}" dur="{d}" repeatCount="indefinite"/>'
        f'<animate attributeName="y" values="{y}" dur="{d}" repeatCount="indefinite"/></rect>'
        for i, (h, y, d) in enumerate(bars_spec)
    )
    cards_svg = []
    for idx, (tag, name, artist, tag_color, border_color) in enumerate(tracks):
        col = idx % 5
        row = idx // 5
        x = 20 + col * 166
        y = 154 + row * 98
        w = 156 if col == 4 else 154
        cards_svg.append(
            f'    <g transform="translate({x}, {y})">\n'
            f'      <rect width="{w}" height="84" rx="9" fill="{t["card"]}" stroke="{border_color}"/>\n'
            f'      <text x="12" y="24" fill="{tag_color}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{tag}</text>\n'
            f'      <text x="12" y="47" fill="{t["text"]}" font-size="13.5" font-weight="700">{name}</text>\n'
            f'      <text x="12" y="67" fill="{t["muted"]}" font-size="11">{artist}</text>\n'
            f'    </g>'
        )
    cards_joined = "\n".join(cards_svg)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 360" width="860" height="360" role="img" aria-label="Now Looping Playlist Equalizer">
  <defs>
    <linearGradient id="eqGrad_{mode}" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0%" stop-color="{t['green']}"/>
      <stop offset="55%" stop-color="{t['blue']}"/>
      <stop offset="100%" stop-color="{t['purple']}"/>
    </linearGradient>
  </defs>
  <rect width="860" height="360" rx="14" fill="{t['canvas']}" stroke="{t['border']}" stroke-width="1.5"/>
  <rect x="20" y="20" width="820" height="118" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <g transform="translate(78,79)">
    <g>
      <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="8s" repeatCount="indefinite"/>
      <circle r="40" fill="{vinyl_bg}" stroke="{vinyl_stroke}" stroke-width="1.5"/>
      <circle r="31" fill="none" stroke="{vinyl_stroke}" stroke-width="0.7" stroke-opacity="0.6"/>
      <circle r="22" fill="none" stroke="{vinyl_stroke}" stroke-width="0.7" stroke-opacity="0.6"/>
      <circle r="13" fill="{t['amber']}"/>
      <circle r="4" fill="{t['canvas']}"/>
    </g>
  </g>
  <circle cx="144" cy="46" r="4.5" fill="{t['green']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="156" y="50" fill="{t['muted']}" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">NOW LOOPING · NETEASE CLOUD MUSIC (10 TRACKS)</text>
  <text x="140" y="80" fill="{t['text']}" font-size="21" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans SC', sans-serif">旅行中忘记</text>
  <text x="140" y="103" fill="{t['muted']}" font-size="13" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans SC', sans-serif">袁娅维 · 《T.I.A.》</text>
  <rect x="140" y="116" width="320" height="4" rx="2" fill="{track_bar_bg}"/>
  <rect x="140" y="116" width="120" height="4" rx="2" fill="url(#eqGrad_{mode})">
    <animate attributeName="width" values="60;290;60" dur="14s" repeatCount="indefinite"/>
  </rect>
  <g transform="translate(500, 42)">
    <text x="318" y="8" text-anchor="end" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">HI-RES AUDIO SPECTRUM</text>
    <g fill="url(#eqGrad_{mode})">
{bars_svg}
    </g>
  </g>
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans SC', sans-serif">
{cards_joined}
  </g>
</svg>
"""


def sync_readme_numbers(root: Path, m: dict) -> None:
    for fname in ("README.md", "README.zh-CN.md"):
        p = root / fname
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        txt = re.sub(
            r"(\[\*\*wycocoyu/agy-context-dashboard\*\*\]\([^)]+\)\s*\|\s*\*\*)\d+(\*\*\s*\|\s*`)[^`]+(`[^|\n]*\|[^\n]*?`)\d+(`\s*forks)",
            rf"\g<1>{m['agy_stars']}\g<2>{m['agy_release']}\g<3>{m['agy_forks']}\g<4>",
            txt,
        )
        txt = re.sub(
            r"(\[\*\*wycocoyu/cococv\*\*\]\([^)]+\)\s*\|\s*\*\*)\d+(\*\*)",
            rf"\g<1>{m['cococv_stars']}\g<2>",
            txt,
        )
        for repo, stars in m["ext_stars"].items():
            if stars <= 0:
                continue
            formatted = fmt_stars(stars)
            escaped = re.escape(repo)
            txt = re.sub(
                rf"(\[\*\*{escaped}\*\*\]\([^)]+\)\s*\|\s*)[0-9.]+k?(\s*\|)",
                rf"\g<1>{formatted}\g<2>",
                txt,
            )
        p.write_text(txt, encoding="utf-8")


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    assets_dir = root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    metrics = fetch_live_metrics()
    outputs = {}
    for mode, theme in THEMES.items():
        outputs[f"bento-dashboard-{mode}.svg"] = render_bento(theme, metrics, "en")
        outputs[f"bento-dashboard-zh-{mode}.svg"] = render_bento(theme, metrics, "zh")
        outputs[f"agent-stack-{mode}.svg"] = render_stack(theme, metrics, "en")
        outputs[f"agent-stack-zh-{mode}.svg"] = render_stack(theme, metrics, "zh")
        outputs[f"playlist-equalizer-{mode}.svg"] = render_playlist(theme, mode)

    for name, content in outputs.items():
        ET.fromstring(content)
        (assets_dir / name).write_text(content, encoding="utf-8")

    sync_readme_numbers(root, metrics)
    print(
        f"Synced {len(outputs)} SVGs & READMEs: "
        f"own_stars={metrics['own_stars']} (agy={metrics['agy_stars']} {metrics['agy_release']}, cococv={metrics['cococv_stars']}), "
        f"ext_prs={metrics['total_prs']}, ext_repos={metrics['total_repos']}"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
