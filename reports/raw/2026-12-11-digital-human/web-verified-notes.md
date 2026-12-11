# Web 驗證筆記（2026-12-11，browser.search）

## LiveTalking — github.com/lipku/LiveTalking
- 約 11,855 stars（2026-12-09/10），1,949 forks，30 日內 +1,513 stars
- 最後 push：2026-12-08；最新 release v2.0.5（2026-11-26），加咗 avatar 管理頁、WebRTC DataChannel 即時字幕
- Apache-2.0，Python，2023-12-19 建立
- 支援 lip-sync 模型：wav2lip、MuseTalk、ER-NeRF、Ultralight-Digital-Human（開源版）
- 定位：即時互動串流數字人引擎，LLM 對話 + TTS + WebRTC/RTMP/虛擬攝像頭輸出

## MuseTalk — github.com/TMElyralab/MuseTalk
- 騰訊音樂 Lyra Lab 出品；即時高質素唇形同步，256x256 面部區域，Tesla V100 上 30fps+
- 支援中文、英文、日文等多語言
- v1.5（2025-03-28），訓練 code 已開源（2025-04-05），推理 code、權重齊全
- 架構：latent space inpainting（非 diffusion），whisper-tiny 編碼音頻，SD1.4 UNet 架構
- 角色：唇形同步模型，唔係成套對話系統，要配合 LiveTalking 等框架用

## X 搜尋實測（Grok，2026-12-11）
- 2026-12-04 至 12-08 有一波 LiveTalking 中文推廣帖（近乎重複宣傳同一 repo）
- 有料嘅原創帖：老张1982（2026-12-07）本地全套測試：Qwen3-14B + ChatTTS/VoxCPM2 + SoulX-FlashHead，經 LiveTalking WebRTC 推出，約 639 likes、75k views
- 熊三金Cole（2026-12-08）開源直播短名單，LiveTalking 排第一，Apache-2.0，3060 + wav2lip 就跑得
