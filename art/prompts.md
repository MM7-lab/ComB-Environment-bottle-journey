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

