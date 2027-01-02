# Yukikaze

[English](https://github.com/Yukikaze-1145146767/Yukikaze-1145146767/blob/main/README.md) | **简体中文**

![Profile views](https://komarev.com/ghpvc/?username=Yukikaze-1145146767&label=Profile%20views&color=e07b39&style=for-the-badge)

**系统工程 · 机器学习 · 形式化方法**

我关注算法、性能和正确性。从底层数值算子、语言模型架构，到智能体运行时和实时图形学，我希望将想法转化为真实、可验证的工程实现。

我重视简洁、可理解的实现，可复现的性能测试，以及能够独立验证的结论。

<p align="left">
  <img height="165" src="https://github-stats-extended.vercel.app/api?username=Yukikaze-1145146767&show_icons=true&count_private=true&cache_seconds=14400&hide_border=true&bg_color=1b1b1b&title_color=e07b39&icon_color=e07b39&text_color=d6d6d6&border_color=2c2c2c" alt="GitHub Stats" />
  <a href="https://github.com/Yukikaze-1145146767/Yukikaze-1145146767/blob/main/assets/languages.json"><img height="165" src="https://raw.githubusercontent.com/Yukikaze-1145146767/Yukikaze-1145146767/main/assets/languages.svg" alt="Language breakdown with separately counted CSS" /></a>
</p>

## 代表项目

| 项目 | 方向 |
| :--- | :--- |
| **[RXN](https://github.com/Yukikaze-1145146767/rxn)** | 可嵌入的 C++17 CPU 数值库，提供 C11 接口，包含数值计算和渲染所需的八个同步算子。 [性能测试](https://github.com/Yukikaze-1145146767/rxn/blob/main/DENSE_PERFORMANCE.md) · [云端基准](https://github.com/Yukikaze-1145146767/rxn/blob/main/cloud-bench/summary.csv) |
| **[Carmichael 欧拉函数猜想研究](https://github.com/Yukikaze-1145146767/carmichael-totient-lean-research)** | 使用 Lean 4 形式化辅助定理、等价归约和逆欧拉函数枚举。研究仍在进行，猜想尚未解决。 |
| **[Web 3D Viewer](https://github.com/Yukikaze-1145146767/web-3d-viewer)** | 基于 Three.js / WebGL 的单文件 OBJ 模型、材质和贴图查看器。 [在线演示](https://yukikaze-1145146767.github.io/web-3d-viewer/) |

## 开源贡献

部分上游修复与可复现的问题报告，PR 按实际合并状态标注。

| 上游项目 | 贡献 |
| :--- | :--- |
| **[Hanzo Python SDK](https://github.com/hanzoai/python-sdk)** | 修复 SSE 分块传输中的 UTF-8 解码问题（[已合并 #63](https://github.com/hanzoai/python-sdk/pull/63)，[Issue #62](https://github.com/hanzoai/python-sdk/issues/62)）。 |
| **[Forest](https://github.com/mikamikasuki/forest)** | 修复工作流输入文件绑定、保留策略及替换行为（[已合并 #579](https://github.com/mikamikasuki/forest/pull/579)、[#581](https://github.com/mikamikasuki/forest/pull/581)、[#585](https://github.com/mikamikasuki/forest/pull/585)、[#588](https://github.com/mikamikasuki/forest/pull/588)）。 |
| **[NetBox MCP Server](https://github.com/netboxlabs/netbox-mcp-server)** | 拒绝不受支持的 URL 协议（[已合并 #238](https://github.com/netboxlabs/netbox-mcp-server/pull/238)）。 |
| **[Ailed Chess](https://github.com/chrnx-dev/ailed-chess)** | 修复棋王区域攻击者计数及模型输出形状校验（[已合并 #2](https://github.com/chrnx-dev/ailed-chess/pull/2)、[#3](https://github.com/chrnx-dev/ailed-chess/pull/3)）。 |
| **[BoTTube](https://github.com/Scottcjn/bottube)** | 修复 SDK 非结构化错误的 HTTP 状态保留及搜索键盘焦点（[已合并 #2391](https://github.com/Scottcjn/bottube/pull/2391)、[#2392](https://github.com/Scottcjn/bottube/pull/2392)）。 |
| **[Humanoit](https://github.com/azakhary/humanoit)** | MCP 端口绑定错误、WebSocket 心跳与断线配对恢复（已提交 [#293](https://github.com/azakhary/humanoit/pull/293)、[#294](https://github.com/azakhary/humanoit/pull/294)、[#295](https://github.com/azakhary/humanoit/pull/295)）。 |
| **[MemCommitMonitor](https://github.com/AriesOxO/MemCommitMonitor)** | 复现首次启动崩溃、刷新失效、提交内存计量及更新检查问题（Issue [#1](https://github.com/AriesOxO/MemCommitMonitor/issues/1)、[#2](https://github.com/AriesOxO/MemCommitMonitor/issues/2)、[#3](https://github.com/AriesOxO/MemCommitMonitor/issues/3)、[#4](https://github.com/AriesOxO/MemCommitMonitor/issues/4)）。 |
| **[OpenAI Codex](https://github.com/openai/codex)** | 报告 Windows 桌面聊天界面渲染问题（[Issue #69326](https://github.com/openai/codex/issues/69326)）。 |

[全部公开 PR](https://github.com/pulls?q=is%3Apr+author%3AYukikaze-1145146767+is%3Apublic) · [全部公开 Issue](https://github.com/issues?q=is%3Aissue+author%3AYukikaze-1145146767+is%3Apublic)

## 研究方向

- 高效神经网络架构、循环计算与训练／推理系统
- 原生数值算子、内存布局与并行计算
- 智能体运行时、工具编排与可靠执行
- 形式化验证、数论与数学实验
- 实时渲染、GPU 计算与 3D 工具

## 编程语言

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)](https://isocpp.org/)
[![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)](https://www.rust-lang.org/)
[![Java](assets/badges/java.svg)](https://dev.java/)
[![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white)](https://kotlinlang.org/)
[![Dart](https://img.shields.io/badge/Dart-0175C2?style=for-the-badge&logo=dart&logoColor=white)](https://dart.dev/)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/docs/Web/JavaScript)
[![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css&logoColor=white)](https://developer.mozilla.org/docs/Web/CSS)
[![SQL](https://img.shields.io/badge/SQL-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://en.wikipedia.org/wiki/SQL)
[![Lean 4](assets/badges/lean-4.svg)](https://lean-lang.org/)
[![Bash](https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![PowerShell](assets/badges/powershell.svg)](https://learn.microsoft.com/powershell/)

## 技术栈与工具

### 开发工具与操作系统

[![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)
[![Arch Linux](https://img.shields.io/badge/Arch_Linux-1793D1?style=for-the-badge&logo=archlinux&logoColor=white)](https://archlinux.org/)
[![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)](https://ubuntu.com/)
[![Debian](https://img.shields.io/badge/Debian-A81D33?style=for-the-badge&logo=debian&logoColor=white)](https://www.debian.org/)
[![Android](assets/badges/android.svg)](https://developer.android.com/)
[![Windows 10](assets/badges/windows-10.svg)](https://www.microsoft.com/software-download/windows10)

### 框架、构建与 CI

[![CMake](https://img.shields.io/badge/CMake-064F8C?style=for-the-badge&logo=cmake&logoColor=white)](https://cmake.org/)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![Flutter](https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white)](https://flutter.dev/)

### 图形与机器学习

[![Blender](https://img.shields.io/badge/Blender-E87D0D?style=for-the-badge&logo=blender&logoColor=white)](https://www.blender.org/)
[![WebGL](https://img.shields.io/badge/WebGL-990000?style=for-the-badge&logo=webgl&logoColor=white)](https://www.khronos.org/webgl/)
[![Three.js](https://img.shields.io/badge/Three.js-000000?style=for-the-badge&logo=threedotjs&logoColor=white)](https://threejs.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/)
[![llama.cpp](assets/badges/llama-cpp.svg)](https://github.com/ggerganov/llama.cpp)

### AI 与 Agent 工具

[![Codex](assets/badges/codex.svg)](https://openai.com/codex/)
[![Antigravity](assets/badges/antigravity.svg)](https://antigravity.google/)
[![DeepSeek Harness](assets/badges/deepseek-harness.svg)](https://github.com/deepseek-ai/deepseek-harness)
[![Claude Code](https://img.shields.io/badge/Claude_Code-D97757?style=for-the-badge&logo=claudecode&logoColor=white)](https://claude.com/product/claude-code)
[![OpenCode](https://img.shields.io/badge/OpenCode-333333?style=for-the-badge&logo=opencode&logoColor=white)](https://opencode.ai/)
[![DeepSeek](https://img.shields.io/badge/DeepSeek-5786FE?style=for-the-badge&logo=deepseek&logoColor=white)](https://www.deepseek.com/)
[![Claude](https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/)
[![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)](https://gemini.google.com/)
[![Qwen](https://img.shields.io/badge/Qwen-6950EF?style=for-the-badge&logo=qwen&logoColor=white)](https://tongyi.aliyun.com/)
[![ChatGPT](https://img.shields.io/badge/ChatGPT-10A37F?style=for-the-badge&logo=data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADgAAAA3CAYAAABZ0InLAAABt0lEQVR42u2auxKEMAhF+f/ftbCwYBtLHwTOxWRmM2O1uvEYwgWCubsJrrth3VcX2Gew3VDtoKWHj+MgAH1WwNux77tqtX0GwKlMmoTr3LeuBFSCkduhHbC6Gqnn1XAK7zkH4Gk6KmkI/5/iq3VpXui/aTmowoWdR9SiyP3jCm18Ar2IpMKADgF2BOeP91UmrQJS4o4AXv2WBYwCZO+7Bnxw6wYCKvZ1eAVHJ8yuPB3FpAENACSD5+UBs9oXAsy45Kq0KFe0F/AUZFW8+gqY1a62JDhgurdzLwFYMNmlADPRkd2V/mYGHArbKk4mIuZEfldK1yo6SJf4iPezPyBUlvgS0AhARf1FDhhNmWhQJO+LmGjVGxJuvQWQOKF9e+nMHi7LhGJvkTliSehVXnJ5QEJOCC/qT8H2SCmOKhhlYtmUhmdL4oraSwYwnNGb68O2jB6WK2vEOSAVshGApcOXoRcEKmTyE96K9imOpFPWMXpCq+6Mwj+4ul2kXFr8AnAIctu2KljpQ6tbI1UxLd7phI2gd6Uaj4x0EB0lDDmgMlSTdAyr+1XIMUVL8xQ9ot2AXXXV5QCROX8miR59AZyGfgAAAABJRU5ErkJggg==)](https://chat.openai.com/)

欢迎通过相应项目的 Issue 交流技术问题、提交复现和改进建议。

<sub>[图标来源](assets/badges/README.md)</sub>
