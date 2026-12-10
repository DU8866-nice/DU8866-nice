<!-- README.md 由 scripts/update.py 根据本模板生成，每周自动刷新。请改模板，不要直接改 README.md。 -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="James Du · 把难懂的东西，做成能动手玩的小实验 · Interactive explainers, awesome lists and open-source fixes" src="assets/banner-light.svg" width="100%">
</picture>

我做三类东西：**能在浏览器里动手玩的中文互动教程**，**有人在用的 awesome 清单**，以及**给开源项目修 bug**，多数是国际化和无障碍问题。

I build hands-on interactive explainers (in Chinese), curated awesome lists, and fix bugs in open-source projects, mostly i18n and accessibility.

## 🎛️ 动手玩系列 · Explorables

拖滑块、按琴键、改参数，马上看到结果。全是静态网页，打开就能玩，配有单元测试和浏览器测试。

<table>
<tr>
<td width="50%" valign="top">
<a href="https://du8866-nice.github.io/dive-into-signals/"><img src="https://raw.githubusercontent.com/DU8866-nice/dive-into-signals/main/docs/fourier.gif" alt="傅里叶级数实验：用正弦波逐项逼近方波"></a>
<br><b><a href="https://du8866-nice.github.io/dive-into-signals/">动手学信号与系统</a></b>
<br>傅里叶、卷积、采样与混叠、DFT、零极点、调幅 · 7 个实验
<br><sub><a href="https://github.com/DU8866-nice/dive-into-signals">源码</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://du8866-nice.github.io/llm-explorables/"><img src="https://raw.githubusercontent.com/DU8866-nice/llm-explorables/main/docs/tokenizer.gif" alt="分词实验：一句话被切成 token 的过程"></a>
<br><b><a href="https://du8866-nice.github.io/llm-explorables/">动手玩大模型</a></b>
<br>分词、采样温度、注意力、RoPE、KV Cache、LoRA · 6 个实验
<br><sub><a href="https://github.com/DU8866-nice/llm-explorables">源码</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://du8866-nice.github.io/agent-explorables/"><img src="https://raw.githubusercontent.com/DU8866-nice/agent-explorables/main/docs/context.png" alt="上下文压缩实验：对话变长时 token 怎么增长"></a>
<br><b><a href="https://du8866-nice.github.io/agent-explorables/">动手玩智能体</a></b>
<br>token 成本、上下文压缩、RAG 分块、MMR、pass@k · 5 个实验
<br><sub><a href="https://github.com/DU8866-nice/agent-explorables">源码</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://du8866-nice.github.io/sound-explorables/"><img src="https://raw.githubusercontent.com/DU8866-nice/sound-explorables/main/docs/filter.gif" alt="滤波器实验：截止频率扫过锯齿波的谐波"></a>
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

## 🤝 开源贡献 · Open-source contributions

{{contrib_summary}}

{{contrib_table}}

<sub>每周自动更新 · Updated weekly · {{updated}}</sub>
