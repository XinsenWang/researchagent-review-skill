<p align="center">
  <img src="showcase/hero_zh.png" alt="ProfessorReview v4.1 中文旗舰主视觉" width="100%" />
</p>

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong> · <a href="docs/index.html">独立展示官网</a> · <a href="demo/demo_real_professor_audit.html">在线交互 Demo</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/版本-v12.3%20(Audit%20v4.1)-111827?style=for-the-badge" alt="版本" />
  <img src="https://img.shields.io/badge/审稿口径-真实教授直说%20·%20禁绝假大空-dc2626?style=for-the-badge" alt="审稿口径" />
  <img src="https://img.shields.io/badge/独立工作台-三栏仿Word批注%20+%20实时JSON同步-2563eb?style=for-the-badge" alt="独立工作台" />
  <img src="https://img.shields.io/badge/支持平台-Claude%20·%20Codex%20·%20Antigravity-059669?style=for-the-badge" alt="支持平台" />
</p>

---

## 为什么做 ProfessorReview？

绝大多数 AI 审稿 Prompt 写出来的都是**四平八稳、看了等于没看的假大空官话**（比如*“本文选题具有一定创新性，但方法论严谨性和讨论深度有待进一步提升”*）。作者看完根本不知道：**到底哪一页错了？审稿人会怎么一枪毙命？改哪一句就能过关？**

**ProfessorReview（`researchagent-review` v12.3 独立版）** 强制执行**「真实教授直说语言规范 v4.1」**：像一位拿着红笔的顶刊资深教授/副主编，直接拿计算器验算你的方程与表格、抓出样本量加法漏洞与混杂变量、指出结论前后自打脸的地方，并配有一套**完全独立的双工作台交互 HTML UI（自动弹浏览器 + 实时 JSON 同步）**。

<p align="center">
  <img src="showcase/comparison_ai_vs_prof.png" alt="AI 假大空审稿 vs 真实教授直说对比" width="100%" />
</p>

---

## 核心能力与硬约束

1. **真实教授四段人话诊断（彻底封杀假大空黑名单）**
   - 开篇先给 **🧑‍🏫 教授一句话总评**：不吹彩虹屁，直接给出真实录用预判（小修 / 大修 / 拒稿风险）与最致命的 2–3 个硬坎。
   - 每条主要意见强制四段直给：
     - **🧑‍🏫 教授直说**：1 句大白话直指病灶，3 秒看懂到底错在哪；
     - **🔍 卡在哪了**：精确到页码、原句、表格与现场算术/逻辑拆解；
     - **⚡ 不改会怎样**：预判真实审稿人/编辑看到这里会如何质疑或拒稿；
     - **🛠️ 怎么改最省事**：直接给出可复制替换句或最小增删指令，不让作者猜。
2. **最高优先级双闸门**
   - **闸门一（研究问题 ↔ 结论 5 列逐项对读）**：检查引言每一问是否在结论给出了对应答案，专抓“只说做了什么没给答案”和“结论前后自打脸”。
   - **闸门二（引言-摘要-结尾应用闭环）**：检查服务对象、场景与落地建议是否层层推进、是否超出自己实测数据边界。
3. **三视角轻评审团 + 五项实务免检原则（零误报）**
   - 每条核心问题标注 **`[编辑/Desk-Reject]`**、**`[方法论/魔鬼代言人]`** 或 **`[实证硬错核查]`**。
   - **五项免检防误报**：投稿系统自动生成的声明（`CRediT` / `利益冲突` / `数据可用性` / `AI 声明`）一律免检；正文未写伦理批号不判 A 级硬伤；尊重引用前无空格惯例（如 `patients[1,2]`）；涉及图片读数强制标注 AI 识图局限人工终核提醒；参考文献核查聚焦真实性与相关性、放宽旧版标准年份。
4. **独立品牌交互 UI + 自动弹出 + 实时 JSON 同步**
   - **独立审稿工作台**（`assets/audit_v4_word_mode_template.html`）：内嵌教授总评卡、双闸门对读表、三栏仿 Word 逐页高亮批注、多维雷达评分、魔鬼代言人 3 问、深浅毛玻璃一键切换，以及**一键转入返修台**。
   - **独立返修工作台**（`assets/rebuttal_studio_template.html`）：支持补实验分诊（`必补分析 / 已有数据回应 / 边界说明`）、AE 双受众总结与红绿 Diff。
   - **实时同步引擎**（`scripts/launch_review_ui.py`）：运行即自动弹出默认浏览器，你的每一次勾选、闭环状态切换与文本改动都会实时写入 `.sync.json`，无需手动导出。

---

## 独立 UI 实拍预览

<table>
  <tr>
    <td width="50%">
      <strong>教授一句话总评 & 双闸门对读</strong><br/>
      <img src="showcase/shot_core_verdict.png" alt="教授总评与双闸门视图" width="100%" />
    </td>
    <td width="50%">
      <strong>三栏仿 Word 逐页批注（四段人话直说）</strong><br/>
      <img src="showcase/shot_word_annotations.png" alt="三栏逐页批注视图" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>综合评分雷达图 & 魔鬼代言人压测</strong><br/>
      <img src="showcase/shot_score_radar.png" alt="综合评分与魔鬼代言人视图" width="100%" />
    </td>
    <td width="50%">
      <strong>一键联动 · 逐条论文返修工作台</strong><br/>
      <img src="showcase/shot_rebuttal_studio.png" alt="逐条论文返修工作台" width="100%" />
    </td>
  </tr>
</table>

---

## 快速上手

### 1. 一键安装 Skill（支持 Codex / Antigravity / Claude Code）

**Windows（PowerShell）：**
```powershell
git clone https://github.com/XinsenWang/researchagent-review-skill.git
cd researchagent-review-skill
.\install.ps1 -AlsoClaude
```

**macOS / Linux：**
```bash
git clone https://github.com/XinsenWang/researchagent-review-skill.git
cd researchagent-review-skill
bash install.sh --also-claude
```

### 2. 单文件便携版（开箱即用）
如果你只需要一个完整的 `.md` 文件直接拖进任意 AI 助手或 Skill 目录，直接使用 [`dist/professor-review-standalone.md`](dist/professor-review-standalone.md)（已内置全部语言规范、审稿契约与独立 HTML 模板代码）。

### 3. 本地一键体验交互 Demo（自动弹浏览器 + 实时 JSON 同步）
```bash
python scripts/launch_review_ui.py demo/demo_real_professor_audit.html
```

---

## 开源协议
MIT © 2026 [XinsenWang](https://github.com/XinsenWang)
