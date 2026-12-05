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
    if lang == "zh":
        status_label = "在线 · 开源维护者 &amp; AGENT 基础设施工程师"
        subtitle = "维护 agy-context-dashboard (★407) 与 CocoCV (★190) · 14 个开源仓贡献者"
        kpi_title = "开源影响力总览"
        kpi_stars = "自研 Stars"
        kpi_prs = "已合并 PR"
        kpi_repos = "外部开源仓"
        comp_title = "外部贡献分布 · 26 个已合并 PR（按领域）"
        comp_tag = "VERIFIED OSS"
        leg1 = "上下文与记忆 (3): OpenViking, PowerContext"
        leg2 = "Agent 运行时与连接器 (7): CUA, Octop, LoopForge, pi-web, Goal"
        leg3 = "桌面端与界面 (5): Cindy, Pairlet, AIResume"
        leg4 = "协议与分布式底座 (11): mcp-go, OpenMeld, Dubbo, Seata-Go"
        feed_title = "近期已合并外部 PR 精选"
        p1_desc = "Antigravity 上下文窗口、Token 缓存"
        p1_desc2 = "命中率与额度仪表盘插件"
        p2_desc = "AI 对话式 LaTeX PDF 简历与"
        p2_desc2 = "ATS 诊断平台（含 CLI / Skill）"
    else:
        status_label = "ONLINE · OSS MAINTAINER &amp; AGENT INFRA"
        subtitle = "Maintainer of agy-context-dashboard (★407) &amp; CocoCV (★190) · 14 OSS Repos"
        kpi_title = "OPEN SOURCE IMPACT"
        kpi_stars = "Own Stars"
        kpi_prs = "Merged PRs"
        kpi_repos = "OSS Repos"
        comp_title = "Contribution Composition · 26 External Merged PRs"
        comp_tag = "VERIFIED OSS"
        leg1 = "Context &amp; Memory (3): OpenViking, PowerContext"
        leg2 = "Agent Runtime (7): CUA, Octop, LoopForge, pi-web, Goal"
        leg3 = "Desktop &amp; UI (5): Cindy, Pairlet, AIResume"
        leg4 = "Protocols &amp; Distributed (11): mcp-go, OpenMeld, Dubbo, Seata-Go"
        feed_title = "Recent Merged PRs (External OSS)"
        p1_desc = "Context window, token cache hit rate"
        p1_desc2 = "&amp; quota telemetry plugin for Antigravity"
        p2_desc = "Full-stack AI Resume &amp; LaTeX PDF"
        p2_desc2 = "editor with ATS diagnostics &amp; CLI Skill"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 492" width="860" height="492" role="img" aria-label="Cocoyu Open Source Bento Dashboard">
  <rect width="860" height="492" rx="14" fill="{t['canvas']}" stroke="{t['border']}" stroke-width="1.5"/>

  <!-- Top-Left Identity Card -->
  <rect x="20" y="20" width="540" height="112" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <circle cx="44" cy="48" r="5.5" fill="{t['green']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="58" y="52" fill="{t['muted']}" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{status_label}</text>
  <text x="38" y="84" fill="{t['text']}" font-size="23" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">Hi, I'm Cocoyu (@wycocoyu)</text>
  <text x="38" y="110" fill="{t['muted']}" font-size="12.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{subtitle}</text>

  <!-- Top-Right KPI Card -->
  <rect x="576" y="20" width="264" height="112" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="596" y="47" fill="{t['muted']}" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{kpi_title}</text>
  <text x="596" y="86" fill="{t['amber']}" font-size="28" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">600</text>
  <text x="596" y="108" fill="{t['muted']}" font-size="11" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_stars}</text>
  <text x="684" y="86" fill="{t['blue']}" font-size="28" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">26</text>
  <text x="684" y="108" fill="{t['muted']}" font-size="11" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_prs}</text>
  <text x="766" y="86" fill="{t['green']}" font-size="28" font-weight="800" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">14</text>
  <text x="766" y="108" fill="{t['muted']}" font-size="11" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{kpi_repos}</text>

  <!-- Middle Contribution Composition Card -->
  <rect x="20" y="148" width="820" height="106" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="38" y="174" fill="{t['text']}" font-size="13" font-weight="600" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{comp_title}</text>
  <text x="822" y="174" text-anchor="end" fill="{t['muted']}" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{comp_tag}</text>

  <!-- Segmented Bar (3 + 7 + 5 + 11 = 26 PRs, total width 784) -->
  <rect x="38" y="188" width="88" height="12" rx="3" fill="{t['green']}"/>
  <rect x="130" y="188" width="208" height="12" rx="3" fill="{t['purple']}"/>
  <rect x="342" y="188" width="148" height="12" rx="3" fill="{t['blue']}"/>
  <rect x="494" y="188" width="328" height="12" rx="3" fill="{t['amber']}"/>

  <!-- 2x2 Legend Grid -->
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="11.5" fill="{t['muted']}">
    <circle cx="44" cy="218" r="4" fill="{t['green']}"/><text x="55" y="222">{leg1}</text>
    <circle cx="434" cy="218" r="4" fill="{t['purple']}"/><text x="445" y="222">{leg2}</text>
    <circle cx="44" cy="239" r="4" fill="{t['blue']}"/><text x="55" y="243">{leg3}</text>
    <circle cx="434" cy="239" r="4" fill="{t['amber']}"/><text x="445" y="243">{leg4}</text>
  </g>

  <!-- Bottom-Left Recent Merged PRs Feed -->
  <rect x="20" y="270" width="510" height="202" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="38" y="297" fill="{t['text']}" font-size="13" font-weight="600" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{feed_title}</text>
  <line x1="38" y1="308" x2="512" y2="308" stroke="{t['divider']}" stroke-width="1"/>
  <g font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.2">
    <text x="38" y="330" fill="{t['green']}">MERGED</text><text x="92" y="330" fill="{t['text']}">volcengine/OpenViking#8621</text><text x="310" y="330" fill="{t['muted']}">read_visible prefetch</text>
    <text x="38" y="355" fill="{t['green']}">MERGED</text><text x="92" y="355" fill="{t['text']}">agegr/pi-web#1896</text><text x="310" y="355" fill="{t['muted']}">append-mode subagent ctx</text>
    <text x="38" y="380" fill="{t['green']}">MERGED</text><text x="92" y="380" fill="{t['text']}">oceanbase/powercontext#2939</text><text x="310" y="380" fill="{t['muted']}">ignore ephemeral st_dev</text>
    <text x="38" y="405" fill="{t['green']}">MERGED</text><text x="92" y="405" fill="{t['text']}">trycua/cua#7731</text><text x="310" y="405" fill="{t['muted']}">cua-driver clip &amp; compress</text>
    <text x="38" y="430" fill="{t['green']}">MERGED</text><text x="92" y="430" fill="{t['text']}">TencentCloud/Octop#3061,#3067</text><text x="310" y="430" fill="{t['muted']}">GitHub &amp; Gitea MCP</text>
    <text x="38" y="455" fill="{t['green']}">MERGED</text><text x="92" y="455" fill="{t['text']}">makecindy/cindy#9310,#10719</text><text x="310" y="455" fill="{t['muted']}">macOS split-view seams</text>
  </g>

  <!-- Bottom-Right Flagship Maintainer Cards -->
  <rect x="546" y="270" width="294" height="94" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="562" y="295" fill="{t['blue']}" font-size="13" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">agy-context-dashboard</text>
  <text x="824" y="295" text-anchor="end" fill="{t['amber']}" font-size="11" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">★ 407 · v1.0.16</text>
  <text x="562" y="319" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p1_desc}</text>
  <text x="562" y="338" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p1_desc2}</text>

  <rect x="546" y="378" width="294" height="94" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <text x="562" y="403" fill="{t['purple']}" font-size="13" font-weight="700" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">CocoCV (cococv.cn)</text>
  <text x="824" y="403" text-anchor="end" fill="{t['amber']}" font-size="11" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">★ 190 · MIT</text>
  <text x="562" y="427" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p2_desc}</text>
  <text x="562" y="446" fill="{t['muted']}" font-size="11.5" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif">{p2_desc2}</text>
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


def main() -> None:
    assets_dir = Path(__file__).resolve().parent.parent / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    for mode, theme in THEMES.items():
        (assets_dir / f"bento-dashboard-{mode}.svg").write_text(render_bento(theme, "en"), encoding="utf-8")
        (assets_dir / f"bento-dashboard-zh-{mode}.svg").write_text(render_bento(theme, "zh"), encoding="utf-8")
        (assets_dir / f"agent-stack-{mode}.svg").write_text(render_stack(theme, "en"), encoding="utf-8")
        (assets_dir / f"agent-stack-zh-{mode}.svg").write_text(render_stack(theme, "zh"), encoding="utf-8")
    print("Generated 8 SVGs in", assets_dir)


if __name__ == "__main__":
    main()
