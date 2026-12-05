#!/usr/bin/env python3
"""Generate light and dark GitHub-Primer-aligned SVG assets for wycocoyu profile."""

from pathlib import Path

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


def render_bento(t: dict[str, str], lang: str = "en") -> str:
    is_dark = t["canvas"] == "#0d1117"
    dot_opacity = "0.14" if is_dark else "0.18"
    spec_opacity = "0.45" if is_dark else "0.8"
    kpi_box_fill = "#0d1117" if is_dark else "#ffffff"
    if lang == "zh":
        status_label = "在线 · 开源维护者 &amp; AGENT 基础设施"
        hero_title = "AI Agent 基础设施 &amp; 开源维护"
        subtitle = "维护 agy-context-dashboard (★407) 与 CocoCV (★190) · 14 个开源仓贡献"
        kpi_title = "OPEN SOURCE IMPACT"
        kpi_stars = "自研 Stars"
        kpi_prs = "已合并 PR"
        kpi_repos = "外部开源仓"
        comp_title = "外部贡献分布 · 26 个已合并 PR（按领域）"
        comp_tag = "VERIFIED OSS"
        leg1 = "上下文与记忆 (11.5%): OpenViking, PowerContext"
        leg2 = "Agent 运行时 (26.9%): CUA, Octop, LoopForge, pi-web"
        leg3 = "桌面端与界面 (19.2%): Cindy, Pairlet, AIResume"
        leg4 = "协议与分布式 (42.3%): mcp-go, OpenMeld, Dubbo, Seata-Go"
        feed_title = "近期已合并外部 PR 精选"
        p1_desc = "Antigravity 上下文窗口、Token 缓存"
        p1_desc2 = "命中率与额度仪表盘插件 · 22 forks"
        p2_desc = "AI 对话式 LaTeX PDF 简历与"
        p2_desc2 = "ATS 诊断平台（含 CLI / Skill）"
    else:
        status_label = "ONLINE · OSS MAINTAINER &amp; AGENT INFRA"
        hero_title = "AI Agent Infra &amp; OSS Maintainer"
        subtitle = "Maintainer of agy-context-dashboard (★407) &amp; CocoCV (★190) · 14 OSS Repos"
        kpi_title = "OPEN SOURCE IMPACT"
        kpi_stars = "Own Stars"
        kpi_prs = "Merged PRs"
        kpi_repos = "OSS Repos"
        comp_title = "Contribution Composition · 26 External Merged PRs"
        comp_tag = "VERIFIED OSS"
        leg1 = "Context &amp; Memory (11.5%): OpenViking, PowerContext"
        leg2 = "Agent Runtime (26.9%): CUA, Octop, LoopForge, pi-web"
        leg3 = "Desktop &amp; UI (19.2%): Cindy, Pairlet, AIResume"
        leg4 = "Protocols &amp; Infra (42.3%): mcp-go, OpenMeld, Dubbo, Seata-Go"
        feed_title = "Recent Merged PRs (External OSS)"
        p1_desc = "Context window, token cache hit rate"
        p1_desc2 = "&amp; quota telemetry plugin · 22 forks"
        p2_desc = "Full-stack AI Resume &amp; LaTeX PDF"
        p2_desc2 = "editor with ATS diagnostics &amp; CLI Skill"

    rows = [
        ("volcengine/OpenViking#8621", "read_visible prefetch"),
        ("agegr/pi-web#1896", "append-mode subagent ctx"),
        ("oceanbase/powercontext#2939", "ephemeral st_dev identity"),
        ("trycua/cua#7731", "cua-driver clip &amp; compress"),
        ("TencentCloud/Octop#3061,#3067", "GitHub &amp; Gitea MCP"),
        ("makecindy/cindy#9310,#10719", "macOS split-view seams"),
    ]
    rows_svg = "\n".join(
        f'    <g transform="translate(32, {316 + idx * 25})">\n'
        f'      <rect x="0" y="0" width="66" height="18" rx="5" fill="{t["purple"]}" fill-opacity="0.15" stroke="{t["purple"]}" stroke-opacity="0.38"/>\n'
        f'      <circle cx="10" cy="9" r="2.6" fill="{t["purple"]}"/>\n'
        f'      <text x="17" y="12.5" fill="{t["purple"]}" font-size="9.5" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">MERGED</text>\n'
        f'      <text x="76" y="13" fill="{t["text"]}" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{repo_pr}</text>\n'
        f'      <text x="292" y="13" fill="{t["muted"]}" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{desc}</text>\n'
        f'    </g>'
        for idx, (repo_pr, desc) in enumerate(rows)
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

  <!-- Subtle Dot Grid & Ambient Spotlight (no heavy outer frame) -->
  <rect width="860" height="492" rx="14" fill="url(#dots_{uid})"/>
  <rect width="860" height="492" rx="14" fill="url(#glow1_{uid})"/>
  <rect width="860" height="492" rx="14" fill="url(#glow2_{uid})"/>

  <!-- Top-Left Identity Card -->
  <rect x="16" y="16" width="540" height="114" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <line x1="28" y1="16.5" x2="544" y2="16.5" stroke="{t['blue']}" stroke-opacity="{spec_opacity}" stroke-width="1"/>
  <circle cx="40" cy="44" r="5" fill="{t['green']}">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="53" y="48" fill="{t['muted']}" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{status_label}</text>
  <text x="34" y="81" fill="{t['text']}" font-size="22" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{hero_title}</text>
  <text x="34" y="108" fill="{t['muted']}" font-size="12.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{subtitle}</text>

  <!-- Top-Right KPI Card -->
  <rect x="572" y="16" width="272" height="114" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <line x1="584" y1="16.5" x2="832" y2="16.5" stroke="{t['amber']}" stroke-opacity="{spec_opacity}" stroke-width="1"/>
  <text x="588" y="42" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{kpi_title}</text>

  <rect x="588" y="54" width="76" height="60" rx="8" fill="{kpi_box_fill}" stroke="{t['border']}" stroke-opacity="0.7"/>
  <text x="626" y="85" text-anchor="middle" fill="{t['amber']}" font-size="23" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">597</text>
  <text x="626" y="104" text-anchor="middle" fill="{t['muted']}" font-size="10.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_stars}</text>

  <rect x="670" y="54" width="76" height="60" rx="8" fill="{kpi_box_fill}" stroke="{t['border']}" stroke-opacity="0.7"/>
  <text x="708" y="85" text-anchor="middle" fill="{t['blue']}" font-size="23" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">26</text>
  <text x="708" y="104" text-anchor="middle" fill="{t['muted']}" font-size="10.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_prs}</text>

  <rect x="752" y="54" width="76" height="60" rx="8" fill="{kpi_box_fill}" stroke="{t['border']}" stroke-opacity="0.7"/>
  <text x="790" y="85" text-anchor="middle" fill="{t['green']}" font-size="23" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">14</text>
  <text x="790" y="104" text-anchor="middle" fill="{t['muted']}" font-size="10.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_repos}</text>

  <!-- Middle Contribution Composition Card -->
  <rect x="16" y="144" width="828" height="108" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="34" y="170" fill="{t['text']}" font-size="13" font-weight="600" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{comp_title}</text>
  <rect x="740" y="155" width="86" height="20" rx="5" fill="{t['green']}" fill-opacity="0.14" stroke="{t['green']}" stroke-opacity="0.35"/>
  <text x="783" y="168.5" text-anchor="middle" fill="{t['green']}" font-size="9.5" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{comp_tag}</text>

  <!-- Segmented Bar with Shimmer -->
  <g clip-path="url(#barClip_{uid})">
    <rect x="34" y="188" width="90" height="12" fill="{t['green']}"/>
    <rect x="128" y="188" width="212" height="12" fill="{t['purple']}"/>
    <rect x="344" y="188" width="151" height="12" fill="{t['blue']}"/>
    <rect x="499" y="188" width="327" height="12" fill="{t['amber']}"/>
    <rect x="-120" y="188" width="120" height="12" fill="url(#shimmer_{uid})">
      <animate attributeName="x" values="-120;900" dur="4.2s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- 2x2 Legend Grid -->
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="11.2" fill="{t['muted']}">
    <circle cx="40" cy="219" r="4" fill="{t['green']}"/><text x="51" y="223">{leg1}</text>
    <circle cx="436" cy="219" r="4" fill="{t['purple']}"/><text x="447" y="223">{leg2}</text>
    <circle cx="40" cy="240" r="4" fill="{t['blue']}"/><text x="51" y="244">{leg3}</text>
    <circle cx="436" cy="240" r="4" fill="{t['amber']}"/><text x="447" y="244">{leg4}</text>
  </g>

  <!-- Bottom-Left Recent Merged PRs Feed -->
  <rect x="16" y="266" width="518" height="210" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="34" y="294" fill="{t['text']}" font-size="13" font-weight="600" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{feed_title}</text>
  <line x1="34" y1="305" x2="516" y2="305" stroke="{t['divider']}" stroke-width="1"/>
  <g>
{rows_svg}
  </g>

  <!-- Bottom-Right Flagship Maintainer Cards -->
  <rect x="548" y="266" width="296" height="98" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <rect x="548" y="278" width="3.5" height="74" rx="1.5" fill="{t['blue']}"/>
  <text x="564" y="293" fill="{t['blue']}" font-size="13" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">agy-context-dashboard</text>
  <rect x="720" y="279" width="48" height="19" rx="5" fill="{t['amber']}" fill-opacity="0.14" stroke="{t['amber']}" stroke-opacity="0.35"/>
  <text x="744" y="292" text-anchor="middle" fill="{t['amber']}" font-size="10" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">★ 407</text>
  <rect x="774" y="279" width="54" height="19" rx="5" fill="{t['blue']}" fill-opacity="0.14" stroke="{t['blue']}" stroke-opacity="0.35"/>
  <text x="801" y="292" text-anchor="middle" fill="{t['blue']}" font-size="10" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">v1.0.16</text>
  <text x="564" y="321" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p1_desc}</text>
  <text x="564" y="340" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p1_desc2}</text>

  <rect x="548" y="378" width="296" height="98" rx="11" fill="{t['card']}" stroke="{t['border']}"/>
  <rect x="548" y="390" width="3.5" height="74" rx="1.5" fill="{t['purple']}"/>
  <text x="564" y="405" fill="{t['purple']}" font-size="13" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">CocoCV (cococv.cn)</text>
  <rect x="734" y="391" width="48" height="19" rx="5" fill="{t['amber']}" fill-opacity="0.14" stroke="{t['amber']}" stroke-opacity="0.35"/>
  <text x="758" y="404" text-anchor="middle" fill="{t['amber']}" font-size="10" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">★ 190</text>
  <rect x="788" y="391" width="40" height="19" rx="5" fill="{t['green']}" fill-opacity="0.14" stroke="{t['green']}" stroke-opacity="0.35"/>
  <text x="808" y="404" text-anchor="middle" fill="{t['green']}" font-size="10" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">MIT</text>
  <text x="564" y="433" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p2_desc}</text>
  <text x="564" y="452" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p2_desc2}</text>
</svg>
"""


def render_stack(t: dict[str, str], lang: str = "en") -> str:
    if lang == "zh":
        title = "AI Agent 全栈与分布式底座 · 开源贡献版图"
        subtitle = "26 个外部已合并 PR 与自研开源项目在 4 层技术架构上的真实落点"
        l1 = "L1 · 桌面端与开发者交互层"
        l2 = "L2 · AGENT 运行时与沙箱执行层"
        l3 = "L3 · 上下文工程与记忆检索层"
        l4 = "L4 · MCP 协议连接器与分布式基础设施"
    else:
        title = "Open Source Map Across the AI Agent &amp; Backend Stack"
        subtitle = "26 merged PRs and flagship OSS projects aligned across 4 architectural layers"
        l1 = "L1 · DESKTOP &amp; DEVELOPER SURFACE"
        l2 = "L2 · AGENT RUNTIME &amp; COMPUTER-USE HARNESS"
        l3 = "L3 · CONTEXT &amp; MEMORY INFRASTRUCTURE"
        l4 = "L4 · MCP CONNECTORS &amp; DISTRIBUTED BACKEND"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 536" width="860" height="536" role="img" aria-label="AI Agent Stack Open Source Map">
  <rect width="860" height="536" rx="14" fill="{t['canvas']}" stroke="{t['border']}" stroke-width="1.5"/>

  <text x="32" y="42" fill="{t['text']}" font-size="18.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{title}</text>
  <text x="32" y="64" fill="{t['muted']}" font-size="12" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{subtitle}</text>

  <!-- Animated vertical backbone -->
  <line x1="430" y1="88" x2="430" y2="504" stroke="{t['border']}" stroke-width="2" stroke-dasharray="5 4"/>
  <circle cx="430" cy="110" r="4" fill="{t['blue']}">
    <animate attributeName="cy" values="92;500;92" dur="6s" repeatCount="indefinite"/>
  </circle>

  <!-- L1 -->
  <rect x="28" y="86" width="804" height="94" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="46" y="109" fill="{t['blue']}" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{l1}</text>
  <g transform="translate(46,120)">
    <rect width="244" height="46" rx="8" fill="{t['subcard']}" stroke="{t['blue']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">agy-context-dashboard</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">Creator · ★ 407 · v1.0.16</text>
  </g>
  <g transform="translate(304,120)">
    <rect width="248" height="46" rx="8" fill="{t['subcard']}" stroke="{t['blue']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">makecindy/cindy (★ 11.0k)</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">2 PRs · split-view flicker/seams</text>
  </g>
  <g transform="translate(566,120)">
    <rect width="248" height="46" rx="8" fill="{t['subcard']}" stroke="{t['blue']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">CocoCV &amp; pairlet</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">Creator ★ 190 · +2 split-pane PRs</text>
  </g>

  <!-- L2 -->
  <rect x="28" y="196" width="804" height="94" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="46" y="219" fill="{t['purple']}" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{l2}</text>
  <g transform="translate(46,230)">
    <rect width="244" height="46" rx="8" fill="{t['subcard']}" stroke="{t['purple']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">trycua/cua (★ 34.3k)</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">#7731 · cua-driver clip/compress</text>
  </g>
  <g transform="translate(304,230)">
    <rect width="248" height="46" rx="8" fill="{t['subcard']}" stroke="{t['purple']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Tencent/LoopForge (★ 6.4k)</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">2 PRs · ZCode CLI &amp; clone guard</text>
  </g>
  <g transform="translate(566,230)">
    <rect width="248" height="46" rx="8" fill="{t['subcard']}" stroke="{t['purple']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">agegr/pi-web (★ 8.6k)</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">#1896 · append-mode subagent ctx</text>
  </g>

  <!-- L3 -->
  <rect x="28" y="306" width="804" height="94" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="46" y="329" fill="{t['green']}" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{l3}</text>
  <g transform="translate(46,340)">
    <rect width="376" height="46" rx="8" fill="{t['subcard']}" stroke="{t['green']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">volcengine/OpenViking (★ 43.2k)</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">#8621 · read_visible prefetch for recalled context</text>
  </g>
  <g transform="translate(438,340)">
    <rect width="376" height="46" rx="8" fill="{t['subcard']}" stroke="{t['green']}" stroke-opacity="0.55"/>
    <text x="12" y="19" fill="{t['text']}" font-size="12" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">oceanbase/powercontext (★ 2.0k)</text>
    <text x="12" y="36" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">2 PRs · prompt editor &amp; ephemeral st_dev fix</text>
  </g>

  <!-- L4 -->
  <rect x="28" y="416" width="804" height="98" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="46" y="439" fill="{t['amber']}" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{l4}</text>
  <g transform="translate(46,450)">
    <rect width="182" height="46" rx="8" fill="{t['subcard']}" stroke="{t['amber']}" stroke-opacity="0.55"/>
    <text x="10" y="19" fill="{t['text']}" font-size="11.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Octop (★ 12.9k)</text>
    <text x="10" y="36" fill="{t['muted']}" font-size="10" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">2 PRs · GitHub/Gitea MCP</text>
  </g>
  <g transform="translate(240,450)">
    <rect width="182" height="46" rx="8" fill="{t['subcard']}" stroke="{t['amber']}" stroke-opacity="0.55"/>
    <text x="10" y="19" fill="{t['text']}" font-size="11.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">mcp-go (★ 9.3k)</text>
    <text x="10" y="36" fill="{t['muted']}" font-size="9.8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">2 PRs · AddTaskTool &amp; SSE</text>
  </g>
  <g transform="translate(434,450)">
    <rect width="182" height="46" rx="8" fill="{t['subcard']}" stroke="{t['amber']}" stroke-opacity="0.55"/>
    <text x="10" y="19" fill="{t['text']}" font-size="11.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Dubbo (★ 4.1k)</text>
    <text x="10" y="36" fill="{t['muted']}" font-size="10" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">5 PRs · async eventbus</text>
  </g>
  <g transform="translate(628,450)">
    <rect width="186" height="46" rx="8" fill="{t['subcard']}" stroke="{t['amber']}" stroke-opacity="0.55"/>
    <text x="10" y="19" fill="{t['text']}" font-size="11.5" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Seata-Go (★ 1.7k)</text>
    <text x="10" y="36" fill="{t['muted']}" font-size="10" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">3 PRs · codec &amp; exit</text>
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


def main() -> None:
    assets_dir = Path(__file__).resolve().parent.parent / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    for mode, theme in THEMES.items():
        (assets_dir / f"bento-dashboard-{mode}.svg").write_text(render_bento(theme, "en"), encoding="utf-8")
        (assets_dir / f"bento-dashboard-zh-{mode}.svg").write_text(render_bento(theme, "zh"), encoding="utf-8")
        (assets_dir / f"agent-stack-{mode}.svg").write_text(render_stack(theme, "en"), encoding="utf-8")
        (assets_dir / f"agent-stack-zh-{mode}.svg").write_text(render_stack(theme, "zh"), encoding="utf-8")
        (assets_dir / f"playlist-equalizer-{mode}.svg").write_text(render_playlist(theme, mode), encoding="utf-8")
    print("Generated 10 SVGs in", assets_dir)


if __name__ == "__main__":
    main()
