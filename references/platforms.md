# 各平台資料獲取方法

研究日期 2026-12-11。每一項都註明驗證狀態。未驗證嘅方法唔好當做得。

## 最大警告：MediaCrawler 已死

- `NanmiCoder/MediaCrawler`（曾經 72,069 stars）已經喺 2026-12-05 至 12-08 期間永久停更，倉庫已封存，全部源碼同文件已刪除，只留一紙公告。原因係收到平台合規通知。
- 任何依賴 MediaCrawler 嘅設計必須廢棄。2026-12-04 至 12-06 嘅 X 帖仲喺度推介佢，全部已過期。
- 教訓：逆向爬蟲工具可以一夜消失，skill 設計要分層，唔好將全部希望押喺一個非官方工具上面。

## X

- Grok X search（已驗證，2026-12-11）。呢部 VM 有 Grok CLI，`~/.grok/bin/grok -p "..." < /dev/null`，帳號已登入。每次約 1 分鐘。適合話題加輿情研究，唔適合結構化大批量拉取。Grok 間中第一次只回 preamble，`scripts/x_search.py` 會自動重試。
- 官方 API（只係搜尋結果）：2026 年 2 月 6 日起新開發者只有 pay-per-use，無免費層。讀一則帖子約 $0.005，首次送 $20 credit。適合少量精確拉取。
- twscrape（只係搜尋結果）：開源 Python 庫，約 2.5k 至 2.9k stars，行 X 內部 GraphQL，要自備 X 帳號 cookies，帳號有被鎖風險。舊 snscrape 已停更，唔好用。
- 未登入嘅 x.com 搜尋基本俾登入牆擋住，唔可靠。

## Instagram

- 已有 Instagram connector（已驗證接通）。只覆蓋自己帳號同授權範圍，唔等於全網搜尋。
- 官方 Graph API（只係搜尋結果）：Hashtag Search 每帳號每 7 日最多 30 個 hashtag，recent 只返最近 24 小時，要過 App Review 加商業驗證。Business Discovery 只讀到其他專業帳號，唔讀個人帳號、follower 清單、Stories。Basic Display API 已喺 2024-12-04 全面停用。
- oEmbed（只係搜尋結果）：自 2026 年 5 月起唔使 access token，每小時 1,000 次，輸入一條公開帖子 URL 攞 embed 資料。條款禁止用佢做 analytics 數據來源。
- 未登入睇到極少，搜尋要登入，無官方公開搜尋 API。

## Threads

- 已有 Threads connector（已驗證接通）。覆蓋範圍受官方 API 同一限制。
- 官方 Threads API（只係搜尋結果）：免費，但讀他人公開內容要過 App Review。`threads_keyword_search` 每用戶每 24 小時 2,200 次，每 call 最多 100 則。`threads_profile_discovery` 每 24 小時 1,000 次，只限 100 followers 以上嘅公開帳號。未批之前，keyword search 只搜到自己嘅帖。
- junhoyeo/threads-api 已喺 2023-09-08 archived，唔好用。

## Facebook

- 已有 Facebook connector（已驗證接通）。只覆蓋自己 Page 範圍。
- 官方 Graph API（只係搜尋結果）：只讀你擁有或者管理嘅 Page，無公開關鍵字、hashtag、Page 搜尋。讀他人 Page 要極難批嘅 Page Public Content Access。個人檔案數據完全唔開放。
- Meta Ad Library API（只係搜尋結果）：公開，唔使商業驗證，但只限廣告，唔包括 organic 帖子。
- Meta Content Library API（只係搜尋結果）：只限經 ICPSR 審批嘅學術或者研究機構，商業用戶唔合資格。

## YouTube（最開放）

- yt-dlp（已驗證本 VM 已裝）：`yt-dlp "ytsearch10:關鍵字"` 直接做關鍵字搜尋攞 metadata，`yt-dlp -J` 攞單片詳情，`--write-comments` 攞留言，`--write-auto-subs` 攞自動字幕。唔使 key，濫用會食 429。
- RSS（只係搜尋結果）：每個公開頻道有 RSS，`https://www.youtube.com/feeds/videos.xml?channel_id=UC...`，返最新 15 條，含觀看數加讚數。只限已知頻道，唔可以關鍵字搜尋。
- 官方 YouTube Data API v3（只係搜尋結果）：免費，每日 10,000 quota units，`search.list` 每日 100 次。超額要過合規 audit 申請。
- youtube-transcript-api（只係搜尋結果）：攞他人影片字幕，補官方 API 嘅不足。
- Invidious 同 Piped（只係搜尋結果）：開源替代前端，公開實例成日被限流。

## TikTok

- DTK `Evil0ctal/Douyin_TikTok_Download_API`（已讀 README，2026-12-11）：21,852 stars，3,035 forks，Apache-2.0，Python 3.12 加 FastAPI。一個 `docker compose up` 起晒 REST API、MCP server、CLI、PostgreSQL 存檔。v5 用無頭瀏覽器自動鑄造訪客身份，唔使登入就讀到公開帖、作者、評論、熱榜。TikTok 帖子搜尋要登入先得。風險係簽名算法要作者不斷追平台改版。
- 官方 Research API（只係搜尋結果）：只限美國、歐洲等地非牟利大學、研究機構，商業用戶明確唔合資格。
- 官方 Display API 只讀授權用戶自己嘅影片，唔可以 hashtag 或者創作者搜尋公開影片。
- 付費代管（只係搜尋結果）：Apify TikTok Scraper 約 $1.70 每 1,000 結果，TikHub、EveryInfra 都有，價錢未獨立驗證。

## 小紅書（重點難點）

- 已知事實（2026-12-09 驗證）：搜尋俾登入牆擋住，未登入唔得。官方開放平台無讀取他人公開筆記嘅 API。
- `xpzouying/xiaohongshu-mcp`（已讀 README，2026-12-11）：17,651 stars，2,577 forks，Apache-2.0，Go 寫。MCP server，功能包括登入、搜尋內容、推薦列表、帖子詳情連評論、用戶主頁、發圖文同影片。第一次必須手動掃碼登入，之後用 session 或者 cookie 維持。風險：X 上 2026-12-08 至 12-10 有用戶話即使純唯讀搜尋都收到第三方工具警告或者被封號。建議只用 research 小號，唯讀，限量，唔好用主帳號。
- `cv-cat/Spider_XHS`（已讀 README，2026-12-11）：8,736 stars，1,493 forks。逆向工程 Python 庫，還原小紅書簽名算法，功能最全，包括搜尋筆記、筆記詳情、評論、用戶主頁、直播、私信、蒲公英 KOL 數據。登入三揀一：QR 掃碼、手機驗證碼、貼 cookie。README 寫明僅供學習交流，禁止商業化。
- `JoeanAmier/XHS-Downloader`（已讀 README，2026-12-11）：13,598 stars，1,974 forks，GPL-3.0。連結提取加下載工具，唔係關鍵字搜尋器。Cookie 係非強制項，有連結就攞到基本資料，唔使登入帳號。有 MCP 模式。適合已知連結拉詳情嘅流程。
- `cv-cat/catbus`（未讀 README）：Spider_XHS 作者嘅新統一 CLI，覆蓋小紅書、抖音、TikTok、Bilibili、快手、微博等，約 692 stars，最後 push 2026-12-09。值得跟進，未驗證。
- 付費代管（只係搜尋結果）：TikHub 小紅書每 1,000 calls 約 $10，EveryInfra 約 $5.56 每 1,000 calls，Apify RedNote 搜尋 Actor 約 $0.59 至 $0.99 每 1,000 則。優點係唔使小紅書帳號，缺點係要畀錢，價錢未獨立驗證。

## 抖音（重點難點）

- 已知事實（2026-12-09 驗證）：有同類登入加風控限制。官方開放平台絕大部分數據要用戶授權，關鍵字搜尋只返最近 1 日。
- DTK `Evil0ctal/Douyin_TikTok_Download_API`（已讀 README，2026-12-11）：同上，訪客身份讀公開帖、作者、評論、熱榜，唔使登入。但 README 明言，抖音方面關鍵字搜尋帖子加 hashtag 下嘅帖子唔提供，抖音 followers 同 following 唔提供。
- `cv-cat/DouYin_Spider`（未讀 README）：約 3.8k stars，最後活動約 2026-10-23。次選。
- 付費代管（只係搜尋結果）：EveryInfra 抖音搜尋約 $0.42 每 1,000 結果，TikHub 約 $1.00 至 $1.67 每 1,000。

## 分層使用原則

- 第一層直接可用：Grok X search、yt-dlp、RSS、已有 Meta connectors、XHS-Downloader、DTK 自托管。
- 第二層要額外設定：YouTube Data API key、Threads 同 IG App Review、xiaohongshu-mcp 小號登入、DTK 自托管。
- 第三層暫時做唔到：免登入小紅書關鍵字搜尋、Facebook 全網公開帖子搜尋、TikTok 官方 Research API（商業用戶唔合資格）。做唔到就講明做唔到，唔好扮做到。
- 小紅書加抖音用逆向工具嗰陣，要用小號登入，唔好用主帳號。平台一改版就可能失效，要預留維護。作者已明言禁商業用途。
