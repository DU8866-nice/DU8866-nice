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
  <a href="#contributions"><img src="https://img.shields.io/badge/Merged%20PRs-{{merged}}-f6a35b?style=for-the-badge&logo=git&logoColor=white&labelColor=24292f" alt="Merged PRs: {{merged}}"></a>
  <img src="https://komarev.com/ghpvc/?username=DU8866-nice&style=for-the-badge&color=0ea5e9&label=Profile+views" alt="Profile views">
</p>

## 👋 关于我 · About Me

- 🎛️ 做**中文互动教程**：把信号与系统、大模型、智能体、声音合成做成能拖动、能弹、能改参数的网页实验
- 📚 维护 **8 个 awesome 清单**，从 AI 短剧工具到数学建模、边玩边学
- 🤝 给开源项目修 bug：**{{merged}} 个 PR** 已合并进 AFFiNE、docling、Pillow 等 **{{projects}} 个项目**，多数是国际化和无障碍问题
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
| [awesome-ai-drama](https://github.com/DU8866-nice/awesome-ai-drama) | AI 短剧、漫剧的开源工具：剧本、分镜、角色一致性、视频生成、配音 | {{stars:DU8866-nice/awesome-ai-drama}} |
| [awesome-math-modeling](https://github.com/DU8866-nice/awesome-math-modeling) | 数学建模竞赛的 AI 工具、模板、算法和各赛事 AI 使用规定 | {{stars:DU8866-nice/awesome-math-modeling}} |
| [awesome-play-to-learn](https://github.com/DU8866-nice/awesome-play-to-learn) | 能动手玩的学习资源：互动讲解、学习游戏、科学仿真 | {{stars:DU8866-nice/awesome-play-to-learn}} |
| [awesome-phone-agents](https://github.com/DU8866-nice/awesome-phone-agents) | 替你操作安卓和 iPhone 的手机 AI 智能体 | {{stars:DU8866-nice/awesome-phone-agents}} |
| [awesome-ai-transcription](https://github.com/DU8866-nice/awesome-ai-transcription) | 实时字幕、同传、会议纪要、语音转文字 | {{stars:DU8866-nice/awesome-ai-transcription}} |
| [awesome-ai-job-search](https://github.com/DU8866-nice/awesome-ai-job-search) | 用 AI 找工作：职位搜索、简历匹配、面试准备 | {{stars:DU8866-nice/awesome-ai-job-search}} |
| [awesome-clean-tv](https://github.com/DU8866-nice/awesome-clean-tv) | 各品牌电视去广告、换桌面和隐私设置 | {{stars:DU8866-nice/awesome-clean-tv}} |
| [awesome-offline-productivity](https://github.com/DU8866-nice/awesome-offline-productivity) | 断网也能用的桌面效率工具 | {{stars:DU8866-nice/awesome-offline-productivity}} |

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

{{contrib_summary}}

{{contrib_table}}

<sub>每周自动更新 · Updated weekly · {{updated}}</sub>
