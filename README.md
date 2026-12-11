# Social Intel Skill

全網 social media 情報資料搜尋引擎，做成一個可分享嘅 skill。

當你叫 AI agent 幫你做 research，呢個 skill 會叫佢掃晒全網社交平台資料——X、Instagram、Threads、Facebook、YouTube、TikTok、小紅書、抖音——比較唔同角度同理據，去重，唔重複講同一樣嘢，最後交一份對話重點加一份報告檔案。

## 點解要呢個 skill

以前淨係用 Grok X search 做 research，睇到嘅嘢得一小撮。速度就係領導地位：邊個最快攞到最新資訊，邊個贏。呢個 skill 逼 agent 睇晒全網，唔同角度、唔同地方、唔同人做緊咩都要搵到，再比較佢哋嘅理據。

## 安裝

```bash
git clone https://github.com/utopia2283/social-intel-skill.git
cp -r social-intel-skill ~/workspace/custom-skills/social-intel
```

或者直接將成個資料夾複製去你嘅 Muse custom skills 目錄。

## 點用

對 agent 講：「用 social-intel skill 幫我 research（題目）」。Agent 會按 `SKILL.md` 嘅方法掃晒各平台，輸出對話重點加報告檔案。

進階用法：直接跑 scripts。

```bash
# 多角度 X 搜尋（Grok，呢部 VM 已登入）
python3 scripts/sweep.py "即時對話數字人系統" --out raw/2026-12-11-digital-human

# 單次 X 搜尋（自動重試 preamble-only 回覆）
python3 scripts/x_search.py "LiveTalking MuseTalk 比較" --out raw/

# 跨檔案去重，列出所有來源
python3 scripts/dedupe.py raw/2026-12-11-digital-human --out sources.md
```

## 內容

- `SKILL.md`：方法全文
- `skill.yaml`：skill 描述
- `scripts/`：`x_search.py`（Grok X 搜尋包裝）、`sweep.py`（多角度掃描）、`dedupe.py`（來源去重）
- `references/platforms.md`：每個平台嘅資料獲取方法，包括小紅書、抖音、TikTok 登入牆嘅解決方法
- `reports/`：試用題目嘅報告檔案

## 要求

- Grok CLI（X 搜尋用，`~/.grok/bin/grok`，要事先登入）
- Python 3
- Instagram、Threads、Facebook 搜尋要各自嘅 connector，睇返你嗰邊嘅接駁

## 唔寫入 skill 嘅嘢

Skill 入面唔會有密碼、API key、token。Credential 行返你自己嘅 Secure Vault 或者 connector 流程。

## License

MIT
