<div align="center">

## Hi, I’m Cocoyu 👋

![Animated introduction](./assets/typing.svg)

[![GitHub](https://img.shields.io/badge/GitHub-wycocoyu-181717?style=flat-square&logo=github)](https://github.com/wycocoyu)

</div>

### 关于我

我是 Cocoyu，主要做后端工程与 AI Agent 基础设施开发：

- **后端工程** · Go、分布式服务、中间件与微服务治理。
- **AI & Agent 工程** · Agent Execution Harness、上下文工程、MCP / ACP 接入与桌面端工具链。
- **开源协作** · 独立维护 `agy-context-dashboard`、`CocoCV` 等开源项目，累计向 OpenViking、CUA、TencentCloud Octop、Cindy、mcp-go、Apache Dubbo、Apache Seata-Go 等 14 个开源项目合入 26 个 PR。

### 开源项目与贡献

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/volcengine/OpenViking">volcengine/OpenViking</a> · 1 merged PR</h3>
      <p><sub>🌟 43.2k stars</sub><br/>开源 Agent 上下文数据库。修复召回上下文正文预取时使用 <code>read_visible</code>，避免越界读取。</p>
      <a href="https://github.com/volcengine/OpenViking/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contribution →</a>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/trycua/cua">trycua/cua</a> · 1 merged PR</h3>
      <p><sub>🌟 34.3k stars</sub><br/>Computer-Use Agent 基础设施。为 <code>cua-driver</code> 新增 <code>get_browser_state</code> 截图压缩、纯截图模式与区域裁剪。</p>
      <a href="https://github.com/trycua/cua/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contribution →</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/TencentCloud/Octop">TencentCloud/Octop</a> · 2 merged PRs</h3>
      <p><sub>🌟 12.9k stars</sub><br/>腾讯云开源 Agent 平台。新增内置 GitHub（官方远程 MCP + PAT）与 Gitea 连接器支持。</p>
      <a href="https://github.com/TencentCloud/Octop/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contributions →</a>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/makecindy/cindy">makecindy/cindy</a> · 2 merged PRs</h3>
      <p><sub>🌟 11.0k stars</sub><br/>修复 macOS 桌面端分屏切换整窗闪烁、分屏滚动条抖动、互斥锁死与边缘接缝问题。</p>
      <a href="https://github.com/makecindy/cindy/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contributions →</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/mark3labs/mcp-go">mark3labs/mcp-go</a> · 2 merged PRs</h3>
      <p><sub>🌟 9.3k stars</sub><br/>Go 语言 Model Context Protocol (MCP) 核心实现。修复 <code>AddTaskTool</code> 执行结果负载处理与客户端 SSE 示例。</p>
      <a href="https://github.com/mark3labs/mcp-go/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contributions →</a>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/agegr/pi-web">agegr/pi-web</a> · 1 merged PR</h3>
      <p><sub>🌟 8.6k stars</sub><br/>修复子 Agent 以 append 模式加载项目上下文文件，避免覆盖主上下文配置。</p>
      <a href="https://github.com/agegr/pi-web/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contribution →</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/Tencent/LoopForge">Tencent/LoopForge</a> · 2 merged PRs</h3>
      <p><sub>🌟 6.4k stars</sub><br/>云原生 Agent 研发交付环境。接入 ZCode 作为 CLI 执行器，优化工作区克隆与容器构建进度上报。</p>
      <a href="https://github.com/Tencent/LoopForge/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contributions →</a>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/apache/dubbo-admin">Apache Dubbo</a> · 5 merged PRs</h3>
      <p><sub>🌟 4.1k stars</sub><br/>在 <code>dubbo-admin</code> 中参与事件总线异步分发、优雅排空和本地缓存计数改进。</p>
      <a href="https://github.com/apache/dubbo-admin/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contributions →</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/oceanbase/powercontext">oceanbase/powercontext</a> · 2 merged PRs</h3>
      <p><sub>🌟 2.0k stars</sub><br/>OceanBase 开源上下文工程项目。支持 Dashboard 查看与编辑 Profile 生成提示词，修复持久化 env 文件标识。</p>
      <a href="https://github.com/oceanbase/powercontext/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contributions →</a>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/apache/incubator-seata-go">Apache Seata-Go</a> · 3 merged PRs</h3>
      <p><sub>🌟 1.7k stars</sub><br/>分布式事务框架。修复 RM undo log 编解码兼容问题、后台协程优雅退出，完善版本支持。</p>
      <a href="https://github.com/apache/incubator-seata-go/pulls?q=is%3Apr+author%3Awycocoyu+is%3Amerged">View contributions →</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/wycocoyu/agy-context-dashboard">agy-context-dashboard</a> · Creator</h3>
      <p><sub>🌟 407 stars</sub><br/>Google Antigravity (agy) 上下文窗口、Token 用量、缓存命中率、额度仪表盘与界面汉化插件。</p>
      <a href="https://github.com/wycocoyu/agy-context-dashboard">Explore project →</a>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/wycocoyu/cococv">CocoCV (Resume-Agent)</a> · Creator</h3>
      <p><sub>🌟 190 stars</sub><br/>Full-stack AI Resume Platform & LaTeX Editor (<a href="https://cococv.cn">cococv.cn</a>)。一句话生成在线可修改的高清 LaTeX PDF 简历与 ATS 诊断。</p>
      <a href="https://github.com/wycocoyu/cococv">Explore project →</a>
    </td>
  </tr>
</table>

<details>
<summary><strong>更多已合并开源贡献（5 merged PRs · OpenMeld / OpenCode Goal Plugin / AIResume / Pairlet）</strong></summary>

| 项目 | Stars | 贡献内容 | PR |
| :--- | :--- | :--- | :--- |
| [**amplifthq/openmeld**](https://github.com/amplifthq/openmeld) | 🌟 1.4k | 为 Agent 消息路由网关添加 Discord adapter 与协议支持 | [#70](https://github.com/amplifthq/openmeld/pull/70) |
| [**prevalentWare/opencode-goal-plugin**](https://github.com/prevalentWare/opencode-goal-plugin) | 🌟 535 | 将命令级 `session.wait` 限制在 ACP 路径，规避 Desktop 60s 超时 | [#118](https://github.com/prevalentWare/opencode-goal-plugin/pull/118) |
| [**weidong-repo/AIResume**](https://github.com/weidong-repo/AIResume) | 🌟 209 | 优化简历模板起止时间边界显示逻辑 | [#9](https://github.com/weidong-repo/AIResume/pull/9) |
| [**heypandax/pairlet**](https://github.com/heypandax/pairlet) | 🌟 162 | 桌面端主内容区分屏并行输入 & 拖拽会话行触发分屏 | [#327](https://github.com/heypandax/pairlet/pull/327) · [#335](https://github.com/heypandax/pairlet/pull/335) |

</details>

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

### 正在循环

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

---

<div align="center">

欢迎交流后端工程、AI 应用与开源协作。<br/>

</div>
