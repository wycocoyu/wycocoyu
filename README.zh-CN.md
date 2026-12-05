<div align="right">

[English](https://github.com/wycocoyu) · **简体中文**

</div>

<div align="center">

## Hi, I’m Cocoyu 👋

![Animated introduction](./assets/typing.svg)

[![GitHub](https://img.shields.io/badge/GitHub-wycocoyu-181717?style=flat-square&logo=github)](https://github.com/wycocoyu)
[![Email](https://img.shields.io/badge/Email-weiyu9484%40gmail.com-0969DA?style=flat-square&logo=gmail&logoColor=white)](mailto:weiyu9484@gmail.com)

</div>

后端与 AI Agent 基础设施工程师，聚焦 **Agent Execution Harness**、**上下文工程（Context Engineering）**、**MCP / ACP 工具链**与 **Go 分布式系统**。

---

### 开源影响力总览

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/bento-dashboard-zh-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/bento-dashboard-zh-light.svg" />
    <img src="./assets/bento-dashboard-zh-light.svg" alt="Cocoyu 开源影响力 Bento 仪表盘" width="100%" />
  </picture>
</p>

---

### 独立维护的开源项目

| 项目 | Stars | 版本 / 协议 | 定位与核心能力 |
| :--- | :--- | :--- | :--- |
| [**wycocoyu/agy-context-dashboard**](https://github.com/wycocoyu/agy-context-dashboard) | **407** | `v1.0.16` · MIT | Google Antigravity 上下文窗口拆解、Token 缓存命中率、额度预测与界面汉化插件（`22` forks） |
| [**wycocoyu/cococv**](https://github.com/wycocoyu/cococv) | **190** | 在线运行 · MIT | 全栈 AI 简历与 LaTeX PDF 编辑器（[cococv.cn](https://cococv.cn)），支持 ATS 诊断与 Agent CLI/Skill |
| [**wycocoyu/agy-project-sidebar**](https://github.com/wycocoyu/agy-project-sidebar) | **2** | MIT | 基于 Sidecar + CDP 注入的 Antigravity 持久化项目、需求与会话树侧边栏插件 |
| [**wycocoyu/agy-bots**](https://github.com/wycocoyu/agy-bots) | **1** | 维护中 | Antigravity 桌面端联系人名册式持久化 AI Bot（原生 MCP App） |
| [**wycocoyu/agy-desktop**](https://github.com/wycocoyu/agy-desktop) | — | MIT | 融合上下文编译器、沙箱与桌面工具链的 Agent Execution Harness 与 ACP 网关 |

---

### AI Agent 全栈架构版图与已合并 PR 索引

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/agent-stack-zh-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/agent-stack-zh-light.svg" />
    <img src="./assets/agent-stack-zh-light.svg" alt="AI Agent 全栈与分布式底座开源贡献版图" width="100%" />
  </picture>
</p>

| 架构层级 | 仓库 | Stars | 核心贡献 | 已合并 PR |
| :--- | :--- | :--- | :--- | :--- |
| **L3 · 上下文** | [**volcengine/OpenViking**](https://github.com/volcengine/OpenViking) | 43.2k | 修复召回上下文正文预取时使用 `read_visible`，避免越界读取 | [#8621](https://github.com/volcengine/OpenViking/pull/8621) |
| **L2 · 运行时** | [**trycua/cua**](https://github.com/trycua/cua) | 34.3k | 为 `cua-driver` 新增 `get_browser_state` 截图压缩、纯截图模式与区域裁剪 | [#7731](https://github.com/trycua/cua/pull/7731) |
| **L4 · 连接器** | [**TencentCloud/Octop**](https://github.com/TencentCloud/Octop) | 12.9k | 新增内置 GitHub（官方远程 MCP + PAT）与 Gitea 连接器 | [#3061](https://github.com/TencentCloud/Octop/pull/3061) · [#3067](https://github.com/TencentCloud/Octop/pull/3067) |
| **L1 · 桌面端** | [**makecindy/cindy**](https://github.com/makecindy/cindy) | 11.0k | 修复 macOS 分屏闪烁、滚动条抖动、互斥锁死与亚像素接缝问题 | [#9310](https://github.com/makecindy/cindy/pull/9310) · [#10719](https://github.com/makecindy/cindy/pull/10719) |
| **L4 · 协议** | [**mark3labs/mcp-go**](https://github.com/mark3labs/mcp-go) | 9.3k | 修复 `AddTaskTool` 执行结果负载处理与客户端 SSE 示例 | [#747](https://github.com/mark3labs/mcp-go/pull/747) · [#765](https://github.com/mark3labs/mcp-go/pull/765) |
| **L2 · 运行时** | [**agegr/pi-web**](https://github.com/agegr/pi-web) | 8.6k | 修复子 Agent 以 append 模式加载项目上下文文件 | [#1896](https://github.com/agegr/pi-web/pull/1896) |
| **L2 · 运行时** | [**Tencent/LoopForge**](https://github.com/Tencent/LoopForge) | 6.4k | 接入 ZCode 作为 CLI 执行器，优化工作区克隆与镜像构建进度上报 | [#150](https://github.com/Tencent/LoopForge/pull/150) · [#161](https://github.com/Tencent/LoopForge/pull/161) |
| **L4 · 分布式** | [**apache/dubbo-admin**](https://github.com/apache/dubbo-admin) | 4.1k | 参与事件总线异步分发、优雅排空与本地缓存计数改进 | [5 merged PRs →](https://github.com/apache/dubbo-admin/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged) |
| **L3 · 上下文** | [**oceanbase/powercontext**](https://github.com/oceanbase/powercontext) | 2.0k | 支持 Dashboard 编辑 Profile 提示词，修复 env 文件标识忽略临时 `st_dev` | [#2721](https://github.com/oceanbase/powercontext/pull/2721) · [#2939](https://github.com/oceanbase/powercontext/pull/2939) |
| **L4 · 分布式** | [**apache/incubator-seata-go**](https://github.com/apache/incubator-seata-go) | 1.7k | 对齐 RM undo log 编解码与 Java 线协议、协程优雅退出与版本支持 | [#895](https://github.com/apache/incubator-seata-go/pull/895) · [#996](https://github.com/apache/incubator-seata-go/pull/996) · [#1135](https://github.com/apache/incubator-seata-go/pull/1135) |

<details>
<summary><strong>更多已合并开源贡献（5 merged PRs · OpenMeld / OpenCode Goal Plugin / AIResume / Pairlet）</strong></summary>

| 仓库 | Stars | 贡献内容 | PR |
| :--- | :--- | :--- | :--- |
| [**amplifthq/openmeld**](https://github.com/amplifthq/openmeld) | 1.4k | 为 Agent 消息路由网关添加 Discord adapter 与协议支持 | [#70](https://github.com/amplifthq/openmeld/pull/70) |
| [**prevalentWare/opencode-goal-plugin**](https://github.com/prevalentWare/opencode-goal-plugin) | 535 | 将命令级 `session.wait` 限制在 ACP 路径，规避 Desktop 60s 超时 | [#118](https://github.com/prevalentWare/opencode-goal-plugin/pull/118) |
| [**weidong-repo/AIResume**](https://github.com/weidong-repo/AIResume) | 209 | 优化简历模板起止时间边界显示逻辑 | [#9](https://github.com/weidong-repo/AIResume/pull/9) |
| [**heypandax/pairlet**](https://github.com/heypandax/pairlet) | 162 | 桌面端主内容区分屏并行输入 & 拖拽会话行触发分屏 | [#327](https://github.com/heypandax/pairlet/pull/327) · [#335](https://github.com/heypandax/pairlet/pull/335) |

</details>

---

### 常用技术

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
<summary><strong>正在循环 · 网易云音乐 10 首精选</strong></summary>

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

欢迎交流 AI Agent 基础设施、上下文工程与后端架构。

</div>
