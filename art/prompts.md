# Prompts 紀錄

每張圖記低：檔名、實際用嘅 prompt、日期、出咗幾多次。

## `art/raw/plate.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/ref/plate.png`（因出圖工具只支援最高 16:9，將參考圖上下無縫補邊成 1600×900 16:9 送入出圖，確保 `tools/process_art.py` 由中間裁返 21:9 時所有結構位置對齊）
- 比例：`16:9`（1344×756）→ `process_art.py` 裁成 `2048×878` `art/plate.webp`
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

Repaint the attached reference as a layered paper-cut diorama in cross-section. Keep the composition EXACTLY matching the attached reference pixel-for-pixel: same camera, same position and size of the hill slope, trees, buildings, factory, street level, storm drain grate and L-shaped pipe, empty dark trapezoidal landfill pit, shoreline cliff, and sea level. Do not move, resize, add, or remove any of these structures. Fill the entire 16:9 frame edge to edge with no borders, frames, or letterboxing.
Fictional Hong Kong style seaside city: green grassy hill with trees on the left, colourful pastel residential towers and a small brown sawtooth-roof factory in the middle, open teal sea on the right with distant pale hills, two small white clouds, and a pale yellow sun in the exact same positions as the reference.
Add authentic craft paper texture, cut paper edges, layered paper soil strata underground, layered paper sea waves, and soft drop shadows between paper layers for diorama depth. Keep the landfill pit completely empty and dark brown inside with its dark navy outline.
Keep the street, hillside, and sea surface completely uncluttered, because game pieces are placed there. No litter, no animals, no fish, no boats, no smoke, no vehicles.
The top 22% is plain flat solid sky, exact colour #8FCFDD, completely uniform with no gradient or clouds. Daytime.
```

## `art/raw/items.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/ref/items.png`（上下補純 `#FF00FF` 洋紅邊成 1600×900 16:9，每行置中於 450px 格仔高度，保持 4×2 平均分格）＋ `art/raw/plate.png`（風格參考）
- 比例：`16:9`（1344×756）→ `process_art.py` 裁出 8 件 `art/item-*.webp`（無任何「留意」警告）
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

Repaint the FIRST attached reference sheet as eight separate layered paper-cut game pieces, matching the exact handmade craft paper grain, cut-paper layering, and warm friendly craft aesthetic of the SECOND attached style reference (use the second image ONLY for paper texture and craft style — do NOT include any sky, hills, buildings, or scenery).
Keep the EXACT 4 columns x 2 rows grid layout and positions from the first image, same order, one object centred in each invisible cell with generous empty space (at least 15% margin) on all four sides so no piece ever comes close to a cell boundary:
Row 1 (left to right):
1. Plastic water bottle lying tilted (pale ice-blue paper body, sky-blue paper band, orange cap, no face).
2. Plastic shopping bag in warm coral-salmon pink (orange-peach coral tone like #F69A8D, strictly NO magenta or purplish pink, folded crease line, no face).
3. White/cream disposable plastic fork and spoon crossed.
4. White/cream disposable takeaway food box with pale warm-tan paper lid.
Row 2 (left to right):
1. Broken umbrella with one side snapped, coloured in cool bluish periwinkle-indigo purple (blue-dominant like #6E7EC4, strictly NO reddish purple or magenta).
2. Tilted old dark-navy and orange battery with a small plus mark, leaking a bright lime-green liquid puddle underneath.
3. Yellow delivery truck with orange-red cab facing right, with three layered grey cut-paper exhaust smoke puffs behind it on the left.
4. Small pile of burning rubbish/wood sticks with bright orange-yellow layered paper flames and grey paper smoke puffs rising above it.

Bold, clean silhouettes with a crisp dark navy #1C2F5E cut-paper outer outline around every piece so they stand out clearly against green, grey, and teal backgrounds. No faces on any object.
Internal layered paper shadows ONLY inside each object. ZERO drop shadows, ZERO glow, ZERO soft edges cast onto the background.
Background MUST be 100% solid flat pure digital #FF00FF magenta everywhere — completely uniform flat #FF00FF with no paper grain on the background, no gradient, no grid lines, no vignette, no shadow on the background. Do not use magenta or purple-pink anywhere inside the objects.
```

## `art/raw/hero.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/ref/hero.png`（去走參考圖底面兩個橢圓地影，保持原本 1200×800 3:2）＋ `art/raw/plate.png`（風格參考）
- 比例：`3:2`（1248×832）→ `process_art.py` 裁出 `art/hero-ok.webp`（370×512，16 KB）同 `art/hero-sad.webp`（338×512，16 KB）（無任何「留意」警告）
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

Repaint the FIRST attached reference as the exact same layered paper-cut character twice, side by side in two equal invisible cells (left half and right half), matching the handmade craft paper grain, cut-paper layering, and warm friendly craft aesthetic of the SECOND attached style reference (use the second image ONLY for paper texture and craft style — do NOT include any sky, hills, buildings, or scenery).
A cute plastic water bottle character: pale ice-blue layered craft paper body with a crisp dark navy #1C2F5E cut-paper outer outline and a thin white cut-paper vertical highlight strip on the left side, bright orange cut-paper screw cap, bright orange cut-paper horizontal band label with a simple dark navy face (two round dot eyes and mouth), and thin curved dark navy paper arms.
- Left cell (centred in the left half): happy expression, smiling mouth curving upward, both thin dark navy arms raised cheerfully upward.
- Right cell (centred in the right half): worried expression, frowning mouth curving downward, both thin dark navy arms lowered and drooping downward.
Both bottles MUST be the EXACT same height, exact same width, exact same vertical alignment, exact same bottle proportions and design, full body, centred in their respective left and right halves with generous empty #FF00FF margin on all four sides (at least 15% margin, never touching the centre divider or image edges).
Internal cut-paper layer shadows ONLY inside the character. ZERO drop shadows, ZERO ground shadow, ZERO oval shadow underneath, ZERO halo cast onto the background.
Background MUST be 100% solid flat pure digital #FF00FF magenta everywhere — completely uniform flat #FF00FF with no paper grain on the background, no gradient, no grid lines, no vignette. Do not use magenta or purple-pink anywhere on the character.
```


