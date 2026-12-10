<!-- README.md 由 scripts/update.py 根据本模板生成，每周自动刷新。请改模板，不要直接改 README.md。 -->
<p align="center">
  <img src="assets/banner.svg" width="100%" alt="James Du · Interactive Explainers · Awesome Lists · Open-source Fixes">
</p>

<p align="center">
  <img src="assets/typing.svg" width="620" alt="把难懂的东西，做成能动手玩的小实验 / Hands-on explainers you can drag, play and break">
</p>

<p align="center">
  <a href="https://github.com/DU8866-nice?tab=followers"><img src="https://img.shields.io/github/followers/DU8866-nice?style=for-the-badge&logo=github&label=Followers&labelColor=24292f&color=7c6cf2" alt="Followers"></a>
  <a href="https://github.com/DU8866-nice?tab=repositories&sort=stargazers"><img src="https://img.shields.io/github/stars/DU8866-nice?style=for-the-badge&logo=github&label=Total%20stars&labelColor=24292f&color=e2649a" alt="Total stars"></a>
  <a href="#contributions"><img src="https://img.shields.io/badge/Merged%20PRs-13-f6a35b?style=for-the-badge&logo=git&logoColor=white&labelColor=24292f" alt="Merged PRs: 13"></a>
  <img src="https://komarev.com/ghpvc/?username=DU8866-nice&style=for-the-badge&color=0ea5e9&label=Profile+views" alt="Profile views">
</p>

## 👋 关于我 · About Me

- 🎛️ 做**中文互动教程**：把信号与系统、大模型、智能体、声音合成做成能拖动、能弹、能改参数的网页实验
- 📚 维护 **8 个 awesome 清单**，从 AI 短剧工具到数学建模、边玩边学
- 🤝 给开源项目修 bug：**13 个 PR** 已合并进 AFFiNE、docling、Pillow 等 **9 个项目**，多数是国际化和无障碍问题
- 🧰 写给 Claude Code、Codex 等编程助手用的 Agent Skills
- 💬 中文、English 都可以，欢迎提 issue 和 PR

I build hands-on interactive explainers (in Chinese), curate awesome lists, and fix bugs in open-source projects, mostly i18n and accessibility.

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS-663399?style=flat-square&logo=css&logoColor=white" alt="CSS">
  <img src="https://img.shields.io/badge/Web%20Audio-555?style=flat-square" alt="Web Audio">
  <img src="https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white" alt="Playwright">
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions">
</p>

## 🎛️ 动手玩系列 · Explorables

拖滑块、按琴键、改参数，马上看到结果。全是静态网页，打开就能玩，配有单元测试和浏览器测试。

<table>
<tr>
<td width="50%" valign="top">
<a href="https://du8866-nice.github.io/dive-into-signals/"><img src="assets/cards/signals.gif" alt="傅里叶级数实验：用正弦波逐项逼近方波"></a>
<br><b><a href="https://du8866-nice.github.io/dive-into-signals/">动手学信号与系统</a></b>
<br>傅里叶、卷积、采样与混叠、DFT、零极点、调幅 · 7 个实验
<br><sub><a href="https://github.com/DU8866-nice/dive-into-signals">源码</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://du8866-nice.github.io/llm-explorables/"><img src="assets/cards/llm.gif" alt="分词实验：一句话被切成 token 的过程"></a>
<br><b><a href="https://du8866-nice.github.io/llm-explorables/">动手玩大模型</a></b>
<br>分词、采样温度、注意力、RoPE、KV Cache、LoRA · 6 个实验
<br><sub><a href="https://github.com/DU8866-nice/llm-explorables">源码</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://du8866-nice.github.io/agent-explorables/"><img src="assets/cards/agent.png" alt="智能体成本实验：每一步发送的 token 和累计花费"></a>
<br><b><a href="https://du8866-nice.github.io/agent-explorables/">动手玩智能体</a></b>
<br>token 成本、上下文压缩、RAG 分块、MMR、pass@k · 5 个实验
<br><sub><a href="https://github.com/DU8866-nice/agent-explorables">源码</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://du8866-nice.github.io/sound-explorables/"><img src="assets/cards/sound.gif" alt="滤波器实验：截止频率扫过锯齿波的谐波"></a>
<br><b><a href="https://du8866-nice.github.io/sound-explorables/">动手玩声音</a></b>
<br>波形与音色、ADSR、滤波器、平均律、鼓机音序器 · 5 个实验
<br><sub><a href="https://github.com/DU8866-nice/sound-explorables">源码</a></sub>
</td>
</tr>
</table>

## 📚 Awesome 清单

| 清单 | 收录什么 | ⭐ |
| --- | --- | --: |
| [awesome-ai-drama](https://github.com/DU8866-nice/awesome-ai-drama) | AI 短剧、漫剧的开源工具：剧本、分镜、角色一致性、视频生成、配音 | 43 |
| [awesome-math-modeling](https://github.com/DU8866-nice/awesome-math-modeling) | 数学建模竞赛的 AI 工具、模板、算法和各赛事 AI 使用规定 | 16 |
| [awesome-play-to-learn](https://github.com/DU8866-nice/awesome-play-to-learn) | 能动手玩的学习资源：互动讲解、学习游戏、科学仿真 |  |
| [awesome-phone-agents](https://github.com/DU8866-nice/awesome-phone-agents) | 替你操作安卓和 iPhone 的手机 AI 智能体 | 4 |
| [awesome-ai-transcription](https://github.com/DU8866-nice/awesome-ai-transcription) | 实时字幕、同传、会议纪要、语音转文字 |  |
| [awesome-ai-job-search](https://github.com/DU8866-nice/awesome-ai-job-search) | 用 AI 找工作：职位搜索、简历匹配、面试准备 |  |
| [awesome-clean-tv](https://github.com/DU8866-nice/awesome-clean-tv) | 各品牌电视去广告、换桌面和隐私设置 | 3 |
| [awesome-offline-productivity](https://github.com/DU8866-nice/awesome-offline-productivity) | 断网也能用的桌面效率工具 | 2 |

## 🧰 Agent Skills 和小工具

给 Claude Code、Codex 等编程助手用的技能，每个都带能独立运行的检查脚本。

- [**i18n-anything**](https://github.com/DU8866-nice/i18n-anything)：把应用翻译成任何语言，并检查占位符、复数和漏译
- [**a11y-anything**](https://github.com/DU8866-nice/a11y-anything)：让网页能用键盘和读屏软件操作，在真实浏览器里验证
- [**repo-launch-skill**](https://github.com/DU8866-nice/repo-launch-skill)：体检开源项目的 README，判断能投哪些渠道并写好投稿
- [**make-it-juicy**](https://github.com/DU8866-nice/make-it-juicy)：给 AI 做的小游戏加上手感：屏幕震动、顿帧、粒子和音效
- [**xungen**](https://github.com/DU8866-nice/xungen)：寻根，让 AI 帮你整理族谱、换算年号干支、查移民档案
- [**lurescan**](https://github.com/DU8866-nice/lurescan)：运行之前，先分辨一个 GitHub 仓库是不是伪装的恶意软件诱饵
- [**leanstat**](https://github.com/DU8866-nice/leanstat)：给 Lean 4 证明项目统计代码量的 cloc

<a id="contributions"></a>

## 🤝 开源贡献 · Open-source contributions

在 **9 个项目**里合并了 **13 个 PR**，另有 12 个在审核中。

13 merged pull requests in 9 projects, 12 more in review.

| 项目 · Project | ⭐ | 合并的 PR · Merged | 最近一个 · Latest |
| --- | --: | --- | --- |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | 82.7k | [#16011](https://github.com/toeverything/AFFiNE/pull/16011) [#15964](https://github.com/toeverything/AFFiNE/pull/15964) [#15942](https://github.com/toeverything/AFFiNE/pull/15942) | fix(i18n): add the missing Russian, Ukrainian and Polish plural forms |
| [docling-project/docling](https://github.com/docling-project/docling) | 71.8k | [#5115](https://github.com/docling-project/docling/pull/5115) | fix(asciidoc): turn links in paragraphs into hyperlinks |
| [usememos/memos](https://github.com/usememos/memos) | 65k | [#6676](https://github.com/usememos/memos/pull/6676) [#6651](https://github.com/usememos/memos/pull/6651) | fix(web): translate the user dialog title and Quick Find search as whole phrases |
| [CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio) | 54.3k | [#25474](https://github.com/CherryHQ/cherry-studio/pull/25474) | fix(i18n): add the Russian few and many plural forms |
| [ColorlibHQ/AdminLTE](https://github.com/ColorlibHQ/AdminLTE) | 45.7k | [#6177](https://github.com/ColorlibHQ/AdminLTE/pull/6177) | fix(a11y): name icon-only controls and the timeline video |
| [joke2k/faker](https://github.com/joke2k/faker) | 19.5k | [#2513](https://github.com/joke2k/faker/pull/2513) | Add current mobile prefixes to zh_CN phone numbers |
| [faker-js/faker](https://github.com/faker-js/faker) | 15.6k | [#4247](https://github.com/faker-js/faker/pull/4247) [#4233](https://github.com/faker-js/faker/pull/4233) | fix(locale): use valid area codes and mobile prefixes for zh_CN phone numbers |
| [python-pillow/Pillow](https://github.com/python-pillow/Pillow) | 14.1k | [#10374](https://github.com/python-pillow/Pillow/pull/10374) | Do not treat trailing whitespace as text that did not fit when wrapping |
| [lk-geimfari/mimesis](https://github.com/lk-geimfari/mimesis) | 4.9k | [#1756](https://github.com/lk-geimfari/mimesis/pull/1756) | fix(zh): correct mistranslated language names and academic degree |

<sub>每周自动更新 · Updated weekly · 2026-12-10</sub>
