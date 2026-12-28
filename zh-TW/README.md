# 繁體中文選單說明（修改版註記）

本庫是 [Imbad0202/academic-research-skills-codex](https://github.com/Imbad0202/academic-research-skills-codex) 的修改版。原作者是 Cheng-I Wu，授權為 CC BY-NC 4.0，授權全文以根目錄的 `LICENSE` 為準。本修改版並非原作者發布，也不代表原作者認可。

## 改了什麼

- 技能 `SKILL.md` 的 `description` 開頭改為中文，後面的自動啟動關鍵字保留原文。
- 技能 `agents/openai.yaml` 的 `short_description`、`default_prompt`，以及外掛 `plugin.json` 的 `description`、`interface.shortDescription`、`interface.longDescription`、`interface.defaultPrompt` 改為中文。
- 新增這份說明與重新套用中文的小程式。功能與技能內文沒有改動。

## 安裝與更新

安裝這個修改版：

```bash
codex plugin marketplace add bruce091112/academic-research-skills-codex --ref main
codex plugin add ars-codex@ars-codex
```

更新時先執行 `codex plugin marketplace upgrade ars-codex`，再執行一次上面的 `codex plugin add`。既有 README 裡的安裝指令會裝到原作者的英文版。

## 怎麼使用

Codex 只會顯示一個 ARS-Codex 項目，不會像 Claude 列出 16 個指令。在對話中輸入，例如：

```text
$ars-codex:academic-research-suite ars-plan 你的需求
```

把 `ars-plan` 換成下列別名，就可以使用對應功能：

| 別名 | 說明 |
|---|---|
| `ars-full` | 從頭到尾寫一篇論文：研究、撰寫、審查、修改到定稿 |
| `ars-plan` | 還沒想清楚怎麼寫時用：以問答方式逐章引導你規劃論文 |
| `ars-outline` | 只要大綱時用：產出詳細大綱，並列出各段對應的證據 |
| `ars-abstract` | 寫摘要：產出中英雙語摘要與關鍵字 |
| `ars-lit-review` | 整理文獻：產出論文格式的文獻回顧，附各篇重點評述 |
| `ars-3w` | 快速比較幾篇論文：為何研究、怎麼做、發現什麼 |
| `ars-reviewer` | 投稿或口試前用：模擬多位審查委員，替論文找問題 |
| `ars-revision-coach` | 剛收到審查意見時用：整理成修改計畫與回覆信架構，不動論文；也可處理研究倫理審查意見 |
| `ars-revision` | 動手修改論文：依審查意見改稿並逐點回覆，或只改你指定的段落 |
| `ars-rebuttal-audit` | 回覆信寫好後用：對照審查意見，檢查有沒有漏答或答得不足 |
| `ars-citation-check` | 檢查引用：找出缺漏的文獻、內文與書目不符及格式錯誤 |
| `ars-format-convert` | 轉換論文格式：LaTeX、Word（DOCX）、PDF 或 Markdown |
| `ars-disclosure` | 投稿前用：依期刊或會議規定，產出 AI 使用聲明 |
| `ars-mark-read` | 標記文獻為「我已讀過」，需提供文獻代號（citation key）與閱讀範圍 |
| `ars-unmark-read` | 取消文獻的「我已讀過」標記，需提供文獻代號（citation key） |
| `ars-cache-invalidate` | 清除某篇文獻的舊查證紀錄，下次重新查證，需提供文獻代號（citation key） |

## 併入原作者更新後，重新套用中文

在本庫根目錄執行：

```bash
python3 zh-TW/apply_zh_descriptions.py .
```

## English notice

Modified version of academic-research-skills-codex by Cheng-I Wu, licensed under CC BY-NC 4.0; see the root LICENSE. Menu descriptions are translated into Traditional Chinese. Not published or endorsed by the original author.
