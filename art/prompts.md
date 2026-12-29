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

## `art/raw/item-box.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/raw/items.png`（風格參考，單件替換飯盒）
- 比例：`1:1`（1024×1024）→ `process_art.py` 單件替換產出 `art/item-box.webp`（373×384，17 KB，無「留意」警告）
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

One single paper-cut game piece in the exact same handmade craft paper style, paper grain, and dark navy #1C2F5E cut-paper outline thickness as the attached item sheet (draw ONLY this ONE single object — do NOT draw any other items from the reference sheet):
An OPEN white/cream foam clamshell takeaway lunch box in three-quarter view, with its hinged lid standing wide open at the back, revealing the hollow food compartment inside with a small clump of leftover white rice grains and a light warm-brown soy sauce stain inside. It must unmistakably read at a glance as an opened used disposable takeaway lunch box, NOT a closed envelope or letter.
Bold silhouette, crisp dark navy #1C2F5E cut-paper outer outline around the whole piece so it stands out clearly on green, grey, and teal backgrounds. No face, no cutlery, no chopsticks.
Centred in the 1:1 square with generous empty margin (at least 15% on all four sides).
Internal layered paper shadows ONLY inside the lunch box. ZERO drop shadows, ZERO glow, ZERO soft edges cast onto the background.
Background MUST be 100% solid flat pure digital #FF00FF magenta everywhere — completely uniform flat #FF00FF with no paper grain on the background, no gradient, no grid lines, no vignette. Do not use magenta or purple-pink anywhere in the object.
```

## `art/raw/end-win.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/raw/plate.png`＋`art/raw/hero.png`
- 比例：`16:9`（1344×756）→ `process_art.py` 中間裁成 `21:9` `art/end-win.webp`（1200×514，36 KB）
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

Create a joyful wide panoramic paper-cut diorama ending scene in the EXACT same handmade craft paper style, colour palette, and seaside city world as the FIRST attached image (the cross-section Hong Kong style seaside city), featuring the EXACT same plastic water bottle character design from the SECOND attached image (pale ice-blue paper body, dark navy #1C2F5E paper outline, vertical white highlight strip, bright orange horizontal label with simple dark navy dot eyes and smiling mouth, thin curved dark navy arms).
Scene: The same seaside city — sparkling clean, bright, and sunny. Green grassy hillside with cut-paper trees on the left, clean colourful pastel residential towers in the background, and sparkling clear layered teal-blue sea on the right with a few cheerful little cut-paper fish swimming happily underwater. Bright sunny sky with soft white cut-paper clouds and pale yellow sun. Zero litter anywhere.
Centre hero focus: Positioned right in the centre of the frame on the green hillside, the bottle character stands proudly and happily with its smiling face and raised cheerful navy arms — now creatively REUSED as a cute little vase! Its bright orange bottle cap is off (resting neatly on the grass beside its feet) and ONE cheerful bright yellow-and-white cut-paper flower with green leaves stands blooming out of its open bottle neck.
CRITICAL FRAMING FOR 21:9 CROP: This 16:9 image will be center-cropped horizontally to 21:9 (top 12% and bottom 12% will be trimmed off). Keep the ENTIRE bottle character, the top of the flower, the city skyline, and the fish comfortably inside the middle 65% vertical band of the image! Leave extra clean blue sky in the top 18% and extra deep layered paper soil/sea in the bottom 18%, with no important details near any of the four edges. Fill the entire 16:9 frame edge to edge with no borders.
```

## `art/raw/end-sea.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/raw/plate.png`＋`art/raw/hero.png`
- 比例：`16:9`（1344×756）→ `process_art.py` 中間裁成 `21:9` `art/end-sea.webp`（1200×514，43 KB）
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

Create a poignant but child-friendly (not scary) wide panoramic paper-cut diorama ending scene in the EXACT same handmade craft paper style and seaside world as the FIRST attached image, featuring the EXACT same plastic water bottle character design from the SECOND attached image (pale ice-blue paper body, dark navy #1C2F5E paper outline, vertical white highlight strip, bright orange cap on top, bright orange horizontal label with simple dark navy dot eyes and worried frowning mouth, thin dark navy arms lowered/drooping).
Scene: Close wide view of the same layered teal-blue cut-paper sea (with the distant colourful pastel seaside city skyline visible softly along the upper-left horizon). The sea surface and water layers are crowded with floating cut-paper rubbish: scattered tilted plastic bottles, floating coral-pink plastic bags, and open white takeaway lunch boxes bobbing among the layered paper waves.
Centre hero focus: Right in the centre of the frame, the worried bottle character (wearing its orange cap, frowning sadly with arms lowered, matching the right-side character of the second reference) floats tilted among the sea waves and rubbish. Nearby on the right side of the water, one gentle friendly layered cut-paper green sea turtle swims peacefully through the water, completely unharmed and healthy (NOT injured, NOT tangled, NOT trapped — simply swimming nearby amid the litter so primary school children understand ocean pollution without being frightened).
CRITICAL FRAMING FOR 21:9 CROP: This 16:9 image will be center-cropped horizontally to 21:9 (top 12% and bottom 12% will be trimmed off). Keep the ENTIRE bottle character, the sea turtle, the floating rubbish, and the waterline comfortably inside the middle 65% vertical band of the image! Leave extra sky in the top 18% and extra deep dark-teal paper ocean waves in the bottom 18%, with no important details near any of the four edges. Fill the entire 16:9 frame edge to edge with no borders.
```

## `art/raw/end-land.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/raw/plate.png`＋`art/raw/hero.png`
- 比例：`16:9`（1344×756）→ `process_art.py` 中間裁成 `21:9` `art/end-land.webp`（1200×514，38 KB）
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

Create a poignant but child-friendly (not scary) wide panoramic paper-cut diorama ending scene in the EXACT same handmade craft paper style and cross-section hillside world as the FIRST attached image, featuring the EXACT same plastic water bottle character design from the SECOND attached image (pale ice-blue paper body, dark navy #1C2F5E paper outline, vertical white highlight strip, bright orange cap on top, bright orange horizontal label with simple dark navy dot eyes and worried frowning mouth, thin dark navy arms lowered/drooping).
Scene: Cross-section view of the same hillside from the first reference (with the colourful pastel seaside city skyline visible in the distance on the right). On the hillside grass near the centre-right, several discarded old dark-navy and orange batteries lie tilted on the ground, leaking dull olive-green and dark brownish stain shapes that seep downward through the layered cut-paper soil strata underneath. Nearby cut-paper plants, grass tufts, and small hillside trees are drooping and wilting in faded yellowish-brown tones around the batteries.
Centre hero focus: Standing on the hillside near the centre of the frame (slightly left of the leaking batteries), the worried bottle character (exact design from the right side of the second reference: frowning mouth, lowered dark navy arms, orange cap) looks on sadly at the stained soil, leaking batteries, and wilting plants.
CRITICAL FRAMING FOR 21:9 CROP: This 16:9 image will be center-cropped horizontally to 21:9 (top 12% and bottom 12% will be trimmed off). Keep the ENTIRE bottle character, the wilting plants, the leaking batteries, and the stained underground soil layers comfortably inside the middle 65% vertical band of the image! Leave extra muted daytime sky in the top 18% and extra deep brown layered paper soil in the bottom 18%, with no important details near any of the four edges. Fill the entire 16:9 frame edge to edge with no borders.
```

## `art/raw/end-air.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/raw/plate.png`＋`art/raw/hero.png`
- 比例：`16:9`（1344×756）→ `process_art.py` 中間裁成 `21:9` `art/end-air.webp`（1200×514，43 KB）
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

Create a poignant but child-friendly (not scary) wide panoramic paper-cut diorama ending scene in the EXACT same handmade craft paper style and seaside city world as the FIRST attached image, featuring the EXACT same plastic water bottle character design from the SECOND attached image (pale ice-blue paper body, dark navy #1C2F5E paper outline, vertical white highlight strip, bright orange cap on top, bright orange horizontal label with simple dark navy dot eyes, thin dark navy arms).
Scene: The same colourful pastel seaside residential towers, brown sawtooth factory, and street from the first reference, now blanketed under thick, heavy, overlapping layers of billowing grey and charcoal-grey cut-paper smog clouds. The pastel city towers are dimly and barely visible peeking behind the dense layered grey paper haze, and the sky is muted hazy grey-beige instead of bright blue. No people, no cars.
Centre hero focus: Standing prominently right in the centre foreground on the street/hill edge, the worried bottle character (exact same pale ice-blue paper bottle body, dark navy outline, vertical white highlight, bright orange cap, bright orange horizontal label with worried round dark navy eyes) lifts both of its thin dark navy arms up in front of its orange label to cover its mouth against the thick grey smog.
CRITICAL FRAMING FOR 21:9 CROP: This 16:9 image will be center-cropped horizontally to 21:9 (top 12% and bottom 12% will be trimmed off). Keep the ENTIRE bottle character (from the top of its orange cap to its base) and the smog-covered city silhouettes comfortably inside the middle 65% vertical band of the image! Leave extra layered grey smoggy sky in the top 18% and extra street/layered brown soil in the bottom 18%, with no important details near any of the four edges. Fill the entire 16:9 frame edge to edge with no borders.
```

## `art/raw/end-fill.png`

- 日期：2026-12-29
- 次數：1 次
- 參考圖：`art/raw/plate.png`＋`art/raw/hero.png`
- 比例：`16:9`（1344×756）→ `process_art.py` 中間裁成 `21:9` `art/end-fill.webp`（1200×514，39 KB）
- Prompt：

```
Handmade layered paper-cut theatre illustration for primary school children. Cut coloured paper with subtle paper grain, thin pale paper edges, soft shadows between layers, light from the upper left. Warm, friendly, clean shapes, easy to read from the back of a classroom. No text, no letters, no logos, no brands, no people.

Create a poignant but child-friendly (not scary) wide panoramic paper-cut diorama ending scene in the EXACT same handmade craft paper style and cross-section city world as the FIRST attached image, featuring the EXACT same plastic water bottle character design from the SECOND attached image (pale ice-blue paper body, dark navy #1C2F5E paper outline, vertical white highlight strip, bright orange cap on top, bright orange horizontal label with simple dark navy dot eyes and worried frowning mouth, thin dark navy arms lowered/drooping).
Scene: Cross-section view of the same underground trapezoidal landfill pit beneath the grey city street from the first reference (with the colourful pastel residential towers and small factory visible in the background behind the street, green hill on left, teal sea on right). Instead of being empty, the dark navy-outlined trapezoidal landfill pit underground is completely stuffed and OVERFLOWING high above the street level with a big layered cut-paper mountain of tied rubbish bags (dark grey, muted blue, olive, and coral-pink paper bags plus a few crushed bottles and boxes). No vehicles, no workers, no people.
Centre hero focus: Sitting right on top of the overflowing mound of rubbish bags near the centre of the frame, the worried bottle character (exact design from the right side of the second reference: pale ice-blue body, dark navy outline, vertical white highlight, bright orange cap, orange label with worried frowning mouth, lowered dark navy arms) sits perched on top looking worried.
CRITICAL FRAMING FOR 21:9 CROP: This 16:9 image will be center-cropped horizontally to 21:9 (top 12% and bottom 12% will be trimmed off). Keep BOTH the ENTIRE bottle character sitting on top of the overflowing rubbish heap AND the entire packed cross-section landfill pit comfortably inside the middle 65% vertical band of the image! Leave extra daytime sky in the top 18% and extra deep brown layered paper soil beneath the pit in the bottom 18%, with no important details near any of the four edges. Fill the entire 16:9 frame edge to edge with no borders.
```



