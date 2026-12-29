# HANDOFF：《樽仔的五日》插畫

呢份係 Tommy、Gemini（Antigravity）同 Claude 之間嘅工作交接紀錄。開工前先讀晒。

| 角色 | 負責 |
|---|---|
| Tommy | 揀風格、試玩、批准合併 |
| Gemini | 用 Nano Banana 出圖、行處理程式、更新最底嘅進度 |
| Claude | 遊戲 code、圖片處理程式、驗收、執錯 |

## 目標

將遊戲嘅平面圖案，換成有紙紋、有層次嘅**剪紙劇場**插畫。玩法、文字、版面全部唔變。

**遊戲 code 已經接好晒。** `art/` 入面有圖，遊戲就自動用；冇圖就用返原本畫法。所以你**唔使亦唔好改 `index.html`**。

## 規矩

- 只喺 `art-antigravity` branch 做，唔好掂 `main`，唔好自己合併。做完開 draft pull request。
- 你只需要加：`art/raw/*`、`art/*.webp`、`art/prompts.md`，同更新呢份嘅「進度」。
- 出唔到圖，或者撞到出圖限額，就停低話俾 Tommy 知。**唔好**用 code 畫嘅圖或者網上圖頂替。
- 圖入面唔好有文字、商標、真實品牌、真人、任何工人或者清潔人員。
- Repo 係公開嘅：唔好放密碼、API key 或者任何個人資料。

## 次序（慳出圖限額，最多 8 張）

1. **先出一張 `plate`，停低俾 Tommy 揀風格。** 未批准唔好出下一張。
2. 批准之後，用張 `plate` 做風格參考，出 `items` 同 `hero`。
3. 行處理程式，開遊戲試玩一次，commit、push，再停低俾 Tommy 睇。
4. Tommy 話 OK，先出五張結局圖。

## 圖片規格

每張都要將 `art/ref/` 對應嘅參考圖一齊俾 Nano Banana。原圖存做 PNG，用最高解像度。

| 原圖 | 參考圖 | 比例 | 內容 |
|---|---|---|---|
| `art/raw/plate.png` | `art/ref/plate.png` | 21:9 | 成個背景 |
| `art/raw/items.png` | `art/ref/items.png` | 2:1（4 欄 × 2 行） | 八件物品，洋紅底 |
| `art/raw/hero.png` | `art/ref/hero.png` | 3:2（左右兩格） | 樽仔：左開心、右擔心，洋紅底 |
| `art/raw/end-win.png`、`end-sea`、`end-land`、`end-air`、`end-fill` | 已批准嘅 `plate`、`hero` | 21:9 | 五個結局 |

如果出圖工具冇 2:1，用 16:9 都得，但一定要保持 4 × 2 平均分格。

### plate：最重要係位置唔可以郁

遊戲會將垃圾、水渠動畫、文字疊喺上面，所以以下位置要同參考圖一樣（容許誤差約 1%）：

- 山坡嘅斜線、街道路面嘅高度
- 雨水渠入口同 L 形渠管
- 堆填區嘅梯形坑，入面要**空**，深色
- 海面高度，同陸地與大海嘅交界

最頂 10% 只可以係淨色天空（`#8FCFDD`），因為會同畫面上方接駁。

### items：次序唔可以調亂

第一行：膠樽、膠袋、即棄餐具（叉同匙羹）、即棄飯盒。
第二行：爛雨傘、漏液舊電池、停車噴廢氣嘅貨車（車頭向右）、一堆燒緊嘅垃圾。
每件放喺格仔正中，四邊留最少 12% 空位，唔好掂到格仔邊。

## Prompts

共用風格（每個 prompt 最前面都加）：

```
Handmade layered paper-cut theatre illustration for primary school children.
Cut coloured paper with subtle paper grain, thin pale paper edges, soft
shadows between layers, light from the upper left. Warm, friendly, clean
shapes, easy to read from the back of a classroom. No text, no letters,
no logos, no brands, no people.
```

**plate**

```
Repaint the attached reference as a layered paper-cut diorama in cross-section.
Keep the composition EXACTLY: same camera, same position and size of the hill
slope, street level, storm drain and L-shaped pipe, empty dark landfill pit,
shoreline and sea level. Do not move, add or remove these structures.
Fictional Hong Kong style seaside city: hill with trees on the left, colourful
residential towers and a small factory in the middle, open sea on the right.
Add paper texture, layered paper soil strata, layered paper waves and depth.
Keep the street, hillside and sea surface uncluttered, because game pieces are
placed there. No litter, no animals, no smoke, no vehicles.
The top 10% is plain flat sky, colour #8FCFDD. Daytime. Aspect ratio 21:9.
```

**items**

```
Repaint the attached reference sheet as eight separate paper-cut game pieces.
Exact 4 columns x 2 rows grid, same order, one object centred in each cell.
Row 1: plastic water bottle lying tilted, pink plastic bag, disposable fork
and spoon crossed, disposable takeaway box.
Row 2: broken purple umbrella, old battery leaking green liquid, yellow
delivery truck facing right with grey exhaust behind it, small pile of
burning rubbish with grey smoke.
Bold silhouettes, dark navy #1C2F5E paper outline, bright colours that stand
out on green, grey and teal backgrounds. No faces.
Solid flat #FF00FF magenta background everywhere, no gradient, no grid lines,
no shadow on the background. Do not use magenta or purple-pink in the objects.
```

**hero**

```
Repaint the attached reference as the same paper-cut character twice, side by
side in two equal cells. A cute plastic water bottle character: pale blue
translucent paper body, orange cap, orange label with a simple face, thin
navy arms. Left cell: happy, smiling, arms raised. Right cell: worried,
frowning, arms lowered. Same size, same design, full body, centred.
Solid flat #FF00FF magenta background, no ground shadow.
```

**end-***（用已批准嘅 plate 同 hero 做參考；每張 21:9，主角放中間，四邊唔放重要嘢）

```
end-win:  The same city, clean and bright. The bottle character stands on the
          hillside, now reused as a small vase holding one flower. Clear sea, fish.
end-sea:  The same sea filled with floating bottles, bags and boxes. The bottle
          character floats among them, worried. A sea turtle swims nearby, unharmed.
end-land: The same hillside with stained soil and wilting plants around old
          batteries. The bottle character looks on, worried.
end-air:  The same city under thick grey layered paper smog, towers barely
          visible. The bottle character covers its mouth.
end-fill: The landfill pit in cross-section, overflowing with rubbish bags up
          to the street. The bottle character sits on top, worried.
```

結局圖要令小學生明白後果，但唔好恐怖：唔好有受傷或者死咗嘅動物。

### 單件替換：飯盒

`items` 入面嘅飯盒似信封，要單獨重出一張，存做 `art/raw/item-box.png`（1:1，洋紅底）。**唔好重出成張 `items`。**

```
One single paper-cut game piece in the same style as the attached item sheet:
an OPEN white foam clamshell takeaway lunch box, three-quarter view, hinged lid
standing up at the back, a little leftover rice and a used sauce stain inside.
It must clearly read as a used disposable food container, not an envelope.
Dark navy #1C2F5E paper outline, subtle paper grain, centred with 12% margin.
Solid flat #FF00FF magenta background, no shadow on the background, no text.
```

## 處理圖片

喺 repo 最外層行：

```
pip install pillow numpy
python3 tools/process_art.py
```

程式會自動裁圖、去洋紅底、縮細同轉做 WebP。見到「留意」就要睇返張圖。唔好自己改檔名。

## 試玩

```
python3 -m http.server 8000
```

開 `http://localhost:8000`，玩到結局。遊戲唔使連任何外面網站。

## 驗收

- [ ] 垃圾企喺山坡同路面，冇浮喺半空
- [ ] 雨水沖走垃圾時，沿住畫面嘅渠管流入海
- [ ] 堆填區嘅垃圾袋落喺坑入面
- [ ] 樽仔同八件物品邊緣冇粉紅色
- [ ] 物品喺山、街、海三種底色上面都睇得清
- [ ] 天空頂部冇明顯接駁線
- [ ] `art/*.webp` 合共唔超過 1.5 MB
- [ ] 1920×1080 同手機直向都試過，console 冇紅色錯誤（未有嘅圖出 404 係正常）

試唔到嘅項目就寫「未測試」，唔好剔。

## 進度

| 日期 | 邊個 | 做咗咩 | 未解決 |
|---|---|---|---|
| 2026-12-29 | Claude | 接好插畫位、寫好處理程式同規格；用參考圖當成品行過一次全套，遊戲正常。未有真插畫 | 等 Gemini 出 `plate` |
| 2026-12-29 | Gemini | 用 Nano Banana 出咗第 1 張 `art/raw/plate.png`（1344×756），行咗 `tools/process_art.py` 產出 `art/plate.webp`（2048×878，67 KB），並記錄 prompt | 等 Tommy 睇圖同批准風格，未出其他圖 |
| 2026-12-29 | Gemini | 用 `art/raw/plate.png` 做風格參考，出咗 `art/raw/items.png`（1344×756）同 `art/raw/hero.png`（1248×832），行 `tools/process_art.py` 產出 8 件 `art/item-*.webp`（各 4–6 KB）同 `art/hero-ok.webp`、`art/hero-sad.webp`（各 16 KB），全部無「留意」警告，已檢查 5 種底色邊緣無粉紅殘留；`art/*.webp` 目前合共約 142 KB | 等 Tommy 睇圖同批准，未出 5 張結局圖 |
| 2026-12-29 | Claude | 驗收 `plate`、`items`、`hero`：位置啱、去背乾淨、放入遊戲玩到贏冇出錯。貨車改泊街道右邊，唔再遮住垃圾；處理程式加咗單件替換 | 飯盒似信封，要單獨重出；五張結局圖未出 |
| 2026-12-29 | Gemini | 單獨重出打開嘅即棄飯盒 `art/raw/item-box.png`（1024×1024），並用 `plate` 同 `hero` 做參考出齊五張結局圖（`end-win`、`end-sea`、`end-land`、`end-air`、`end-fill`，各 1344×756）；行原版 `tools/process_art.py` 產出 `art/item-box.webp`（373×384，17 KB，無粉紅邊）同五張 `21:9` `art/end-*.webp`（各 1200×514，36–43 KB，檢查過樽仔同重點元素冇被裁走）。全套 16 張 `art/*.webp` 合共 361.5 KB（0.35 MB，遠低於 1.5 MB 上限） | 等 Tommy 同 Claude 驗收全套成品 |
| 2026-12-29 | Claude | 驗收第三步：飯盒同五張結局圖合格；五個結局實際玩過，冇錯誤。有結局圖時唔再重複顯示樽仔，大電視唔使捲動 | 等 Tommy 試玩同批准合併去 `main` |
