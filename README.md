<div align="right">

**English** · [简体中文](./README.zh-CN.md)

</div>

<div align="center">

## Hi, I’m Cocoyu 👋

![Animated introduction](./assets/typing.svg)

[![GitHub](https://img.shields.io/badge/GitHub-wycocoyu-181717?style=flat-square&logo=github)](https://github.com/wycocoyu)
[![Email](https://img.shields.io/badge/Email-weiyu9484%40gmail.com-0969DA?style=flat-square&logo=gmail&logoColor=white)](mailto:weiyu9484@gmail.com)

</div>

Backend & AI Agent Infrastructure Engineer focusing on **Agent Execution Harnesses**, **Context Engineering**, **MCP / ACP Toolchains**, and **Go Distributed Systems**.

---

### Open-Source Telemetry

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/bento-dashboard-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/bento-dashboard-light.svg" />
    <img src="./assets/bento-dashboard-light.svg" alt="Cocoyu Open Source Bento Dashboard" width="100%" />
  </picture>
</p>

---

### Maintained Open-Source Projects

| Project | Stars | Release / License | Focus & Impact |
| :--- | :--- | :--- | :--- |
| [**wycocoyu/agy-context-dashboard**](https://github.com/wycocoyu/agy-context-dashboard) | **407** | `v1.0.16` · MIT | Context window breakdown, token cache hit rate, quota forecast & localization plugin for Antigravity (`22` forks) |
| [**wycocoyu/cococv**](https://github.com/wycocoyu/cococv) | **190** | Live · MIT | Full-stack AI Resume & LaTeX PDF editor ([cococv.cn](https://cococv.cn)) with ATS diagnostics and Agent CLI/Skill |
| [**wycocoyu/agy-project-sidebar**](https://github.com/wycocoyu/agy-project-sidebar) | **2** | MIT | Persistent project, requirement & session tree sidebar for Antigravity via Sidecar + CDP injection |
| [**wycocoyu/agy-bots**](https://github.com/wycocoyu/agy-bots) | **1** | Active | Contact-roster style persistent AI bots inside Antigravity Desktop (native MCP App) |
| [**wycocoyu/agy-desktop**](https://github.com/wycocoyu/agy-desktop) | — | MIT | Agent Execution Harness & ACP gateway combining context compiler, sandbox, and desktop tooling |

---

### AI Agent Stack Map & Verifiable Merged PRs

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/agent-stack-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/agent-stack-light.svg" />
    <img src="./assets/agent-stack-light.svg" alt="Open Source Map Across the AI Agent & Backend Stack" width="100%" />
  </picture>
</p>

| Layer | Repository | Stars | Merged Contributions | Verified PRs |
| :--- | :--- | :--- | :--- | :--- |
| **L3 · Context** | [**volcengine/OpenViking**](https://github.com/volcengine/OpenViking) | 43.2k | Use `read_visible` when prefetching recalled context bodies | [#8621](https://github.com/volcengine/OpenViking/pull/8621) |
| **L2 · Runtime** | [**trycua/cua**](https://github.com/trycua/cua) | 34.3k | Screenshot compression, screenshot-only mode & `screenshot_clip` crop in `cua-driver` | [#7731](https://github.com/trycua/cua/pull/7731) |
| **L4 · Connectors** | [**TencentCloud/Octop**](https://github.com/TencentCloud/Octop) | 12.9k | Built-in GitHub (remote MCP + PAT) & Gitea connectors | [#3061](https://github.com/TencentCloud/Octop/pull/3061) · [#3067](https://github.com/TencentCloud/Octop/pull/3067) |
| **L1 · Desktop** | [**makecindy/cindy**](https://github.com/makecindy/cindy) | 11.0k | Fix macOS split-view flicker, scrollbar oscillation, mutual latch & subpixel pane seams | [#9310](https://github.com/makecindy/cindy/pull/9310) · [#10719](https://github.com/makecindy/cindy/pull/10719) |
| **L4 · Protocol** | [**mark3labs/mcp-go**](https://github.com/mark3labs/mcp-go) | 9.3k | Fix `AddTaskTool` result payload handling & client SSE examples | [#747](https://github.com/mark3labs/mcp-go/pull/747) · [#765](https://github.com/mark3labs/mcp-go/pull/765) |
| **L2 · Runtime** | [**agegr/pi-web**](https://github.com/agegr/pi-web) | 8.6k | Load subagent project context files in append mode | [#1896](https://github.com/agegr/pi-web/pull/1896) |
| **L2 · Runtime** | [**Tencent/LoopForge**](https://github.com/Tencent/LoopForge) | 6.4k | Add ZCode CLI executor & workspace clone/image build progress reporting | [#150](https://github.com/Tencent/LoopForge/pull/150) · [#161](https://github.com/Tencent/LoopForge/pull/161) |
| **L4 · Distributed** | [**apache/dubbo-admin**](https://github.com/apache/dubbo-admin) | 4.1k | Per-subscriber async eventbus dispatch with graceful drain & local cache counter | [5 merged PRs →](https://github.com/apache/dubbo-admin/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged) |
| **L3 · Context** | [**oceanbase/powercontext**](https://github.com/oceanbase/powercontext) | 2.0k | Dashboard Profile prompt editor & ignore ephemeral `st_dev` in env-file identity | [#2721](https://github.com/oceanbase/powercontext/pull/2721) · [#2939](https://github.com/oceanbase/powercontext/pull/2939) |
| **L4 · Distributed** | [**apache/incubator-seata-go**](https://github.com/apache/incubator-seata-go) | 1.7k | Align RM undo log codec with Java wire format, graceful goroutine exit & version support | [#895](https://github.com/apache/incubator-seata-go/pull/895) · [#996](https://github.com/apache/incubator-seata-go/pull/996) · [#1135](https://github.com/apache/incubator-seata-go/pull/1135) |

<details>
<summary><strong>More Merged Open-Source Contributions (5 PRs · OpenMeld / OpenCode Goal Plugin / AIResume / Pairlet)</strong></summary>

| Repository | Stars | Contribution | PR |
| :--- | :--- | :--- | :--- |
| [**amplifthq/openmeld**](https://github.com/amplifthq/openmeld) | 1.4k | Add Discord adapter & protocol support for Agent message routing gateway | [#70](https://github.com/amplifthq/openmeld/pull/70) |
| [**prevalentWare/opencode-goal-plugin**](https://github.com/prevalentWare/opencode-goal-plugin) | 535 | Scope command-level `session.wait` to ACP path to avoid Desktop 60s timeout | [#118](https://github.com/prevalentWare/opencode-goal-plugin/pull/118) |
| [**weidong-repo/AIResume**](https://github.com/weidong-repo/AIResume) | 209 | Improve resume template date range edge-case rendering | [#9](https://github.com/weidong-repo/AIResume/pull/9) |
| [**heypandax/pairlet**](https://github.com/heypandax/pairlet) | 162 | Multi-pane parallel input & drag-and-drop split view on desktop | [#327](https://github.com/heypandax/pairlet/pull/327) · [#335](https://github.com/heypandax/pairlet/pull/335) |

</details>

---

### Tech Stack

![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-333333?style=flat-square&logo=linux&logoColor=white)

<details>
<summary><strong>Currently Looping · 10 Tracks on NetEase Cloud Music</strong></summary>

<table>
  <tr>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=29751570">
        <img src="https://p2.music.126.net/v4fNM7hOPOiFinkgruZxMw==/109951167915906885.jpg?param=200y200" width="84" height="84" alt="旅行中忘记 专辑封面" />
      </a>
      <br/>
      <strong>旅行中忘记</strong><br/>
      <sub>袁娅维 · 《T.I.A.》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=29751570">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=209536">
        <img src="https://p1.music.126.net/6hvlyAShwmxqzEDuX_Al9A==/109951170517281778.jpg?param=200y200" width="84" height="84" alt="嫉妒 专辑封面" />
      </a>
      <br/>
      <strong>嫉妒</strong><br/>
      <sub>陈绮贞 · 《让我想一想》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=209536">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=223994">
        <img src="https://p2.music.126.net/rskOQly_BrQ2_31NN6hjFA==/109951172402265270.jpg?param=200y200" width="84" height="84" alt="你要的爱 专辑封面" />
      </a>
      <br/>
      <strong>你要的爱</strong><br/>
      <sub>戴佩妮 · 《怎样》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=223994">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=306855">
        <img src="https://p1.music.126.net/Bz8Oa6pWnH_cLUsZ2cTMZw==/109951172271408112.jpg?param=200y200" width="84" height="84" alt="苏州河 专辑封面" />
      </a>
      <br/>
      <strong>苏州河</strong><br/>
      <sub>薛凯琪 · 《Read Me》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=306855">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=2008017517">
        <img src="https://p2.music.126.net/Hb-sGzuMq_EIhPIab4-Zkg==/109951169165009022.jpg?param=200y200" width="84" height="84" alt="Ditto 专辑封面" />
      </a>
      <br/>
      <strong>Ditto</strong><br/>
      <sub>NewJeans · 《OMG》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=2008017517">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
  </tr>
  <tr>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=2100346386">
        <img src="https://p2.music.126.net/UNIxa1FEyj4urgG8MHyHng==/109951169058901760.jpg?param=200y200" width="84" height="84" alt="过季短袖 专辑封面" />
      </a>
      <br/>
      <strong>过季短袖</strong><br/>
      <sub>廖俊涛 · 《过季短袖》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=2100346386">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=286959">
        <img src="https://p2.music.126.net/I9O-KpO4bLC6LWOKYfJj4Q==/109951165992337446.jpg?param=200y200" width="84" height="84" alt="当冬夜渐暖 专辑封面" />
      </a>
      <br/>
      <strong>当冬夜渐暖</strong><br/>
      <sub>孙燕姿 · 《是时候》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=286959">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=548556869">
        <img src="https://p2.music.126.net/lLe5qRI7G9UV1NTEEvLa-g==/109951166155142333.jpg?param=200y200" width="84" height="84" alt="半句再见 专辑封面" />
      </a>
      <br/>
      <strong>半句再见</strong><br/>
      <sub>孙燕姿 · 《半句再见》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=548556869">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=208891">
        <img src="https://p1.music.126.net/5TTqb3sID_G-u2YOS2P0aA==/109951171536245206.jpg?param=200y200" width="84" height="84" alt="Letting Go 专辑封面" />
      </a>
      <br/>
      <strong>Letting Go</strong><br/>
      <sub>蔡健雅 · 《说到爱》</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=208891">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
    <td align="center" width="20%">
      <a href="https://music.163.com/#/song?id=22833991">
        <img src="https://p2.music.126.net/cXDTkRDFKSUDMdJPARzdag==/109951170151706631.jpg?param=200y200" width="84" height="84" alt="聚集记忆的时间 专辑封面" />
      </a>
      <br/>
      <strong>聚集记忆的时间</strong><br/>
      <sub>Nell · 기억을 걷는 시간</sub><br/><br/>
      <a href="https://music.163.com/#/song?id=22833991">
        <img src="https://img.shields.io/badge/%E7%BD%91%E6%98%93%E4%BA%91%E9%9F%B3%E4%B9%90-%E5%8E%BB%E5%90%AC%E6%AD%8C-C20C0C?style=flat-square&logo=neteasecloudmusic&logoColor=white" alt="网易云音乐" />
      </a>
    </td>
  </tr>
</table>

</details>

---

<div align="center">

Open to collaborating on AI Agent Infrastructure, Context Engineering, and Distributed Backend Systems.

</div>
