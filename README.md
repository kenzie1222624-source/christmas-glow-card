# 微光聖誕卡（LINE 分享式聖誕賀卡）

已上線：https://kenzie1222624-source.github.io/christmas-glow-card/

仿照「Cosmo 送你一張聖誕祝福卡」影片流程做的靜態網頁：深綠信封頁 → 打開賀卡 → 彩繪玻璃聖誕卡 → 分享到 LINE／收藏 → 自製賀卡給好友。所有圖像與音樂都是原創或程式產生，沒有使用原站素材。

## 直接使用

1. 用瀏覽器（手機或電腦）打開 `index.html`
2. 按「開啟聖誕音樂」播放音樂盒（程式合成，無外部音檔）
3. 按「打開祝福卡」看信封打開動畫與賀卡
4. 賀卡下方可「分享到 LINE」「收藏祝福卡」「我也要送卡片給好友」

## 自訂內容

方法一：在卡片頁按「我也要送卡片給好友」，填名字、對象、祝福內容、署名，會產生專屬網址。

方法二：直接改網址參數（適合複製給別人）：

```text
index.html?from=Kenzie&to=媽咪&msg=第一行%0A第二行%0A第三行&sign=Kenzie
```

| 參數 | 說明 | 預設 |
| --- | --- | --- |
| from | 你的名字（標題「○○ 送你一張卡」） | Cosmo |
| to | 給誰（前面不用加「給」） | 每一位溫暖的朋友 |
| msg | 祝福內容，`%0A` 換行，最多 8 行 | 影片的祝福詩 |
| sign | 署名，不填同 from | 同 from |

## 部署成手機可開的網址

1. 目前已部署在 GitHub Pages（原始碼：https://github.com/kenzie1222624-source/christmas-glow-card），`og:image` 已填好完整網址，分享到 LINE 會有預覽圖
2. 如果改放到別的網域，記得把 `index.html` 的 `og:url`、`og:image` 改成新網址
3. 手機打開網址就能用；「分享到 LINE」會複製連結並開啟 LINE 分享

## LINE 聊天室大卡片（選用）

影片中聊天室那張「打開祝福卡」卡片是 LINE 官方帳號的 Flex Message，需要你自己的 LINE 官方帳號與 Messaging API Token 才能發送，無法只靠網頁產生。

- 已附現成模板：`tools/line-flex.json`（已填好目前網址），可直接放進 LINE Messaging API 的 push / broadcast 訊息，聊天室就會出現圖文卡片
- 沒有官方帳號時，直接用「分享到 LINE」傳網址，LINE 會依 `og:image` 顯示預覽

## 檔案

| 路徑 | 說明 |
| --- | --- |
| index.html | 頁面 |
| styles.css | 樣式與動畫 |
| script.js | 互動、自製賀卡、Web Audio 音樂 |
| assets/card-art.svg | 原創彩繪玻璃賀卡圖（程式產生，內嵌 Great Vibes 字型） |
| assets/og-image.jpg | LINE 分享預覽圖（1200×630） |
| assets/GreatVibes-Regular.ttf | 英文書法字型（SIL OFL） |
| tools/make_art.py | 重新產生 card-art.svg |
| tools/og.html | 重新產生 og-image.jpg 的畫面 |
| tools/line-flex.json | LINE Flex Message 模板 |

重新產生圖片（需 Python + Playwright）：

```text
python tools/make_art.py
```

## 注意

1. 圖為原創 SVG，未使用原網站圖片；音樂為程式合成的原創音樂盒旋律
2. 在 `file://` 直接開啟時無法複製分享網址，需部署後才能分享到 LINE
