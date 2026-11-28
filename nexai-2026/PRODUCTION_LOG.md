# NEXAI 2026 — Production Log

**Concept:** مدينة لا تخشى الظهيرة — The City That No Longer Fears Noon
**Theme:** السعودية ما بعد 2030 · Riyadh, 2050
**Deadline:** 30 Nov 2026, 00:00 KSA (= 29 Nov 2026, 21:00 UTC)
**Delivery:** one work only · JPG · at least 5 MB · 50×70 cm → 5:7 portrait, 5906×8268 px at 300 dpi

This is a speculative artistic vision. None of the structures or technologies below is claimed to exist or to perform as described.

## Stage log

| Date (UTC) | Stage | Notes |
|---|---|---|
| 2026-11-28 | Ideation: 15 concepts, scoring, top 3 | Golden pick "ليلة السطوح" rejected by creative direction (Directive 002) |
| 2026-11-28 | Directive 002: concept "ظل السدو" redeveloped as "مدينة لا تخشى الظهيرة" | Five treatments A–E and prompts below |
| 2026-11-28 | Directive 003: concept and Sadu warp-and-weft system approved; B not approved as final | Treatment F "The Woven Civilization" with prompts F1, F2, F3 (GPT Image and Midjourney versions) below |
| 2026-11-28 | Submission script reviewed | `prepare_submission.sh` replaced by `prepare_submission.py` (separate inspect / crop / export / note steps, original never modified, ICC-correct sRGB, no padding) |
| | Generation round 1: six images, one each from A, B, C, F1, F2, F3 | (fill in per image: tool, model version, prompt ID, settings, seed or job ID, file name, kept/rejected) |
| | Red-team review and fixes | (fill in: inpainting/edits, with the prompt used for each edit; record each with `prepare_submission.py note`) |
| | Upscale and final prep | `prepare_submission.py inspect` → approved `crop` → AI upscale (logged with `note`) → `export` → visual check at 100% |

## Round 1 record

| # | Prompt | Tool and version | Settings | Seed / job ID | File | Verdict |
|---|---|---|---|---|---|---|
| 1 | A | | | | | |
| 2 | B | | | | | |
| 3 | C | | | | | |
| 4 | F1 | | | | | |
| 5 | F2 | | | | | |
| 6 | F3 | | | | | |

Use one tool for all six so they compare fairly. Use the GPT Image version of F1–F3 in GPT Image and the Midjourney version in Midjourney.

## Shared negative list (for tools that accept a negative prompt or `--no`)

```
text, letters, signage, logo, watermark, signature, flying cars, drones, robots, neon, cyberpunk, holograms,
glass curtain-wall skyscrapers, random towers, spaceship architecture, floating unsupported structures,
bent or warped columns, melted geometry, duplicated people, cloned faces, extra fingers, deformed hands,
crowd, jungle, waterfalls, fountains, lakes, oversaturated colors, HDR halos, plastic CGI look,
video game render, real-estate advertisement, hanging carpet, printed rug pattern, Moroccan zellige,
Persian domes, wooden mashrabiya, lens flare, tilted horizon
```

Midjourney suffix for prompts A–E: `--ar 5:7 --style raw --stylize 100` (add the per-prompt `--no` list). F1–F3 carry their own Midjourney lines below.
GPT Image: generate 1024×1536 (2:3) and keep about 7% spare height for the 5:7 crop. Imagen: 3:4, keep spare width.

---

## A — THE DESERT CATHEDRAL

```
Large-format architectural photograph, portrait format, of a monumental shaded public avenue in Riyadh in the year 2050, seen in strict one-point perspective from the middle of the avenue at human eye height.

Composition: the avenue runs straight ahead to a single vanishing point slightly above the center of the frame, where it opens onto blazing white desert daylight. Two rows of colossal tapered columns line both sides, rhythmically spaced like the trunks of a date-palm grove, each about forty meters tall, with perfectly vertical, parallel edges. The upper third of the frame is the underside of a vast canopy.

Architecture: each column is stabilized rammed earth in horizontal ochre and rose strata, hollow, with tall narrow vertical vents, working as a wind tower. Near the top each column splits into several curved ribs, like a palm crown, which visibly carry the canopy. The canopy is a woven structure of long flat ribbons passing over and under each other in two directions, the warp-and-weft logic of Saudi Al-Sadu weaving translated into architecture, not a printed pattern. The ribbons are matte black photovoltaic ceramic, off-white ceramic and terracotta, with visible joints and steel connection nodes. Where they interlace, small diamond and triangle openings let sunlight through, denser over the center of the avenue and sparser toward the edges. Between the columns, earthen mid-rise buildings in a contemporary Najdi language: thick walls, small deep-set triangular openings, stepped triangular parapets, shaded courtyards behind deep entrances.

Saudi context and people: noon in midsummer. About twelve people at different depths, unhurried: a woman in a black abaya holding a small boy's hand walking away from the camera toward the light, two men in white thobes and red-and-white shemaghs talking, a teenage girl in a sand-colored abaya on a scooter, an elderly man resting on a long stone bench. The columns are about twenty-five times the height of a person. In the far middle distance a slim sand-white tram crosses the avenue at ground level, partly hidden by columns.

Light: the sun is almost directly overhead. Fine desert dust in the air shows faint thin shafts of light under the openings, and the paving is scattered with crisp diamond-shaped patches of sunlight that match the openings above. The shade is cool and luminous from light bounced off pale stone. The far end is overexposed white-gold desert glare.

Materials: rough rammed-earth texture, honed pale limestone paving, matte ceramic, fine dust.

Photographic character: 24mm tilt-shift lens, f/11, deep focus, natural color, restrained contrast, fine film grain, calm documentary mood.

Every structure is visibly supported. No text, no glass towers, no neon, no flying vehicles, no fountains or jungle planting, no duplicated people.

Portrait, aspect ratio 5:7, high resolution.
```
`--no` extra: `symmetrical clones, church, mosque interior, god rays, fog`

## B — THE BORDER OF HEAT

```
Fine-art documentary photograph, portrait format: the exact edge of a shaded city in Riyadh in 2050, at 1:30 pm in midsummer. Cool shaded urban life on one side, open desert under a hard sun on the other, separated by one line.

Composition: shade fills the left sixty percent of the frame, full sun the right forty percent. On the ground, one sharp shadow boundary runs from the bottom edge, just right of center, back toward the horizon at the right third. The boundary is serrated into a regular row of small triangles, because the canopy edge above ends in triangular teeth like the border of a Sadu textile and the stepped crenellations of Najdi parapets. The horizon sits about one third from the top.

Main subject: a girl of about seven, in a mustard cotton dress and sandals, stands with her toes exactly at the zigzag line, looking out at the desert, seen in three-quarter view from behind. One step behind her, in the shade, her father in a white thobe and white ghutra holds her small backpack and waits.

Shaded side: the underside and serrated edge of a woven canopy about fifty meters up, made of interlaced flat ribbons of matte black photovoltaic ceramic, off-white ceramic and terracotta. At the left edge, one massive tapered rammed-earth column with vertical vents and palm-crown ribs carries the canopy edge. Behind, at mid-depth, earthen Najdi-style buildings with small triangular openings recede in shade, and a few people sit on a long stone bench: two women in abayas talking, a young man reading.

Sun side: wind-rippled apricot-gold sand and gravel, heat shimmer close to the ground, and in the far distance the long flat-topped Tuwaiq escarpment, pale in haze. Pale bleached sky.

Light: the sun is high, about seventy degrees, from the upper right over the desert. Shadows are short and crisp, all consistent with that one sun. The shade is lit by warm light bounced from the sand, soft and blue-grey; the sun side is white-gold. Exposed for the shade, with the desert bright but still textured.

Materials: rammed earth, pale limestone paving in the shade meeting raw sand at the line, matte ceramic ribbons, cotton fabric.

Photographic character: 35mm lens at eye level, f/8, deep focus, natural muted color, fine grain, quiet and observational, nobody looking at the camera.

No text, no neon, no glass towers, no flying vehicles, no greenery beyond a few desert acacias, no duplicated people.

Portrait, aspect ratio 5:7, high resolution.
```
`--no` extra: `HDR, motion blur, oasis, palm jungle, lake`

## C — THE LIVING WEAVE

```
Aerial fine-art photograph looking straight down at solar noon over a district of Riyadh in 2050, portrait format, where the entire public realm is roofed by one continuous woven canopy. The image reads first as a vast textile, then as a city.

Composition: near-orthographic top-down view from about four hundred meters with a long telephoto lens, everything sharp. The canopy fills the upper four fifths of the frame. In the lower fifth it ends in a serrated edge of triangular teeth, and beyond it lies open desert: wind-rippled sand and a few acacia trees, each with a tiny round shadow directly beneath it.

Architecture: the canopy is a built structure with real thickness, not a rug: long flat ribbons a few meters wide pass over and under each other in two directions, casting small shadows on one another, with fine joints, steel nodes and narrow maintenance walkways. The ribbons are matte black photovoltaic ceramic, off-white ceramic, terracotta and natural camel-beige. Their interlacing produces Sadu-like motifs, diamonds, chevrons and comb-like bands, which change in density across the district: tighter over open plazas, opening into larger gaps above courtyards with trees. At regular intervals the star-shaped crowns of supporting columns are visible as nodes. Some flat earthen roofs rise up to meet the canopy and become part of it, with stepped triangular parapets around their edges.

Life below: through the gaps, glimpses of the street level: tiny people with short shadows, the tops of a few trees, a sand-white tram on its track, courtyard floors.

Light: hard overhead sun, very short shadows, a slight dust haze softening the contrast. The sand beyond the edge is brighter than the canopy.

Palette: the colors of Sadu wool, black, off-white, madder red and camel beige, slightly faded by the sun. Low saturation.

Photographic character: large-format aerial photography, long telephoto compression, f/8, high micro-contrast in the weave, natural color, no vignetting.

No text, no neon, no glass, no towers, no greenery beyond scattered trees, no printed rug look.

Portrait, aspect ratio 5:7, high resolution.
```
`--no` extra: `carpet, rug fringe, fabric folds, tilt-shift miniature, perspective distortion`

## D — A DAY IN 2050

```
Candid documentary street photograph, portrait format, Riyadh in 2050, 12:40 pm in July, in a narrow shaded neighborhood street under a high woven canopy.

Composition: the family occupies the right third of the frame in the foreground, framed from the waist up; the street recedes to the left toward a bright gap. Eye level, slightly off axis.

People: a Saudi mother in a navy abaya and loose dark hijab, face visible, smiling slightly, carries a paper bag of dates and holds the hand of her son, about six, in a white thobe, who looks up at the canopy. Just behind them, the grandfather in a white thobe, white ghutra and black agal walks with a wooden cane. Across their clothes and faces falls a soft pattern of small diamond and triangle-shaped patches of sunlight from the woven canopy far above; the light patches are soft-edged because the canopy is high.

Middle ground: the street is lined with four to seven-story buildings in a contemporary Najdi language: thick earthen walls in ochre and rose, small deep-set triangular openings, stepped triangular parapets, carved wooden doors. A small kiosk with a stone bench, a man pushing a stroller, two teenagers on bicycles. Narrow shaded water channel along one side of the paving, about a hand wide.

Background: at the end of the street the buildings open and show the scale of the system: colossal tapered rammed-earth columns with vents and palm-crown ribs, the underside of the woven canopy of black photovoltaic, white and terracotta ceramic ribbons about fifty meters up, and beyond it a sliver of blazing desert light.

Light: cool, diffuse shade with patterned sunlight, warm light bounced from earth walls, the far gap overexposed white-gold.

Photographic character: 35mm lens, f/2.8, focus on the mother's face, background softly out of focus but readable, natural skin tones, real fabric folds and creases, nobody posing or looking at the camera, fine grain.

No text, no logos on the bag or kiosk, no neon, no glass towers, no flying vehicles, no duplicated people.

Portrait, aspect ratio 5:7, high resolution.
```
`--no` extra: `posing, eye contact, studio light, stock photo, glamour retouching`

## E — THE NEW NAJD

```
Wide fine-art landscape photograph, portrait format, taken from the top of the restored mud-brick ramparts of At-Turaif in historic Diriyah, looking east across Wadi Hanifa toward Riyadh in 2050, early afternoon.

Composition: three bands. Bottom fifth: the top of an eighteenth-century Najdi mud-brick wall with triangular crenellations, sharp and warm ochre in the sun. On the wall at the right third stands a small figure, a young Saudi woman in a beige abaya seen from behind, looking at the city. Middle band: the restrained green line of Wadi Hanifa, palm groves along a mostly dry stone wadi bed. Upper middle: the new city.

Architecture: the new city rises in gentle terraces of earthen courtyard buildings, six to twelve stories, in the same ochre and rose as the old wall, with small triangular openings and stepped parapets. A continuous woven canopy of black, off-white and terracotta ribbons spreads across its streets and squares about fifty meters above the ground, rising and falling like a low textile terrain, carried by tall tapered earthen columns. One slender tram viaduct crosses the wadi. No skyscrapers. Beyond the city, the open desert at the horizon.

Light: high early-afternoon summer sun from the southwest, short shadows, fine dust haze increasing with distance so that the city softens in layers. Pale sky.

Materials: hand-plastered mud brick with straw in the foreground, rammed earth and ceramic in the distance.

Photographic character: 50mm lens, f/11, deep focus, natural muted color, gentle atmospheric perspective, fine grain.

No text, no glass towers, no neon, no flying vehicles, no lakes or lush parkland, no duplicated people.

Portrait, aspect ratio 5:7, high resolution.
```
`--no` extra: `master plan render, sunset, golden hour, aerial drone view, mosque domes`

---

# Treatment F — THE WOVEN CIVILIZATION (الحضارة المنسوجة)

Project title stays: مدينة لا تخشى الظهيرة — The City That No Longer Fears Noon.

## Physical basis used in the prompts (computed for Riyadh, 24.71° N, 46.68° E)

| Item | Value |
|---|---|
| Moment | 15 July, 13:30 KSA: sun elevation ≈ 69°, azimuth ≈ 266° (almost due west) |
| Camera | facing northwest (≈ 315°): sun is ahead-left, high, outside the frame |
| Shadow direction | toward the east: in the frame, to the right of each opening and toward the camera |
| High woven layer, 40–55 m | patch offset ≈ 16–21 m from its opening; edge softness ≈ 45–50 cm; openings 4–6 m |
| Low lattice, ≈ 10 m | patch offset ≈ 4 m; edge softness ≈ 10 cm (crisp); openings ≈ 0.8–1.5 m |
| Both layers | floor under the low lattice is lit only where both layers are open: large soft pools of light, each cut into small crisp shapes |
| Columns | ≈ 4 m at the base, ≈ 30 m apart, ≈ 25 × a person's height |
| Desert | west edge of the city on the Wadi Hanifa side; from a 10–20 m balcony distant land sits near the horizon, so the desert is placed on the left where the terraces step down to the wadi and the structure lowers to its edge |

Speculative artistic vision only: no claim that these structures exist or would perform as described.

## Shared negative list for F (tools with a negative prompt; Midjourney lines carry their own `--no`)

```
text, signage, logo, watermark, glass tower, neon, cyberpunk, flying car, robot, hologram, fountain, lush jungle,
floating unsupported structure, flat ceiling, hanging carpet, fabric canopy, random metal mesh, printed rug pattern,
light pattern without matching opening, theatrical light rays, duplicated people, deformed hands, crowd,
perfect symmetry, oversaturated color, plastic CGI, real-estate render, tourism advertisement, video game cover
```

## F1 — Monumental Civilization

### GPT Image (portrait 1024×1536, quality high)
```
Architectural photograph of a Saudi city that does not exist yet, photographed as if it were real. Riyadh, a public district on the western edge of the city above Wadi Hanifa, mid-July at 1:30 pm, the hottest hour of the day. Portrait orientation.

Viewpoint and composition: from a public balcony about twenty meters above the main plaza, looking northwest across a multi-level public space. 24mm shift lens held level, so all vertical lines stay vertical. The camera stands off the plaza's axis, so the composition is balanced but not symmetrical: a rhythm of giant columns recedes diagonally from the right foreground toward the left middle distance.

The shade system, the main subject: the district is roofed by a monumental woven structure in two layers. The upper layer is forty to fifty-five meters above the plaza, rising high over the center and right of the view and lowering toward the left. It is made of long flat structural ribbons, each about two and a half meters wide and half a meter thick, running in two directions and passing over and under one another like the warp and weft of Saudi Al-Sadu weaving. The ribbons are matte black photovoltaic ceramic, ivory ceramic and terracotta, joined at dark steel nodes. Where they cross they leave diamond and triangle openings four to six meters wide, denser in some zones and more open in others, with glimpses of pale sky. It rests on colossal tapered rammed-earth columns, about four meters thick at the base and thirty meters apart, whose tops branch into four to six ribs that visibly receive the ribbons. A lower lattice in the same language, about ten meters high, shades the terraces and walkways next to the buildings.

The city: five- to ten-story buildings in a new Najdi language: thick earthen walls in ochre and rose, small deep-set triangular windows in vertical rows, stepped crenellated parapets, shaded loggias. Bridges link them at several levels; terraces step down to a sunken plaza with a wide stone stair. A slim ivory two-car tram runs on a slender viaduct that passes through an arcade in one building. A few sidr and acacia trees.

The desert: on the left, near the horizon, where the terraces step down toward the wadi, the structure lowers and ends in a serrated edge of triangular teeth. Beyond and below it the open desert blazes: the layered limestone cliffs of Wadi Hanifa and the flat Tuwaiq plateau under hard white sun, softened by dust haze.

People: about forty small figures spread across the levels, never crowded: families, women in black, beige and navy abayas, men in white thobes and ghutras, children, an elderly man with a cane. At the balcony edge in the lower left, a father in a white thobe and his daughter of about seven look out over the plaza, small in the frame. A column is about twenty-five times a person's height.

Light and shadow: the sun is high, about seventy degrees, in the west, ahead and to the left of the camera, outside the frame. Every sunlit patch on the ground comes through a real opening above and lands offset to the right of it and toward the camera. Patches from the high layer are large with soft edges; where the low lattice is also overhead, that light is cut again into small crisp diamonds and triangles. The shade is luminous with light bounced from pale stone. No visible light beams.

Photographic character: medium-format architectural photography, f/11, deep focus, natural low-saturation color, fine grain, calm.

Keep the main subjects inside a central 5:7 portrait area, with a thin margin at top and bottom that can be cropped.

Avoid: text, signs, logos, watermarks, glass towers, neon, flying vehicles, robots, holograms, fountains, lush greenery, structures without visible supports, a flat ceiling, a hanging carpet or fabric, random metal mesh, duplicated people, perfect symmetry.
```

### Midjourney
```
architectural photograph of a future Saudi city, Riyadh above Wadi Hanifa, hottest hour of a July afternoon, seen from a high public balcony across a multi-level stone plaza, asymmetrical composition; a monumental two-layer woven shade structure of long flat ribbons interlaced over and under like Sadu warp and weft, matte black photovoltaic ceramic, ivory ceramic and terracotta, diamond and triangle openings, carried by colossal tapered rammed-earth columns branching like palm crowns at the top; new Najdi earthen buildings in ochre and rose with small triangular windows and stepped parapets, bridges between levels, slim ivory tram on a viaduct through an arcade; on the left the structure lowers to a serrated edge and the limestone desert of the Tuwaiq plateau glares in hard sun; small Saudi families in thobes and abayas, a father and daughter at the balcony edge; soft-edged sun patches on the stone, offset from the openings; medium format, shift lens, deep focus, muted natural color, fine grain --ar 5:7 --style raw --stylize 75 --no text, signage, logo, neon, glass skyscraper, flying car, robot, fountain, jungle, carpet, fabric, mesh
```
Extra negatives for F1: `aerial view, master plan, miniature, tilt-shift blur, sunset`

## F2 — Human Civilization

### GPT Image (portrait 1024×1536, quality high)
```
Fine-art architectural and documentary photograph of a Saudi city that does not exist yet, photographed as if it were real. Riyadh, a public district on the western edge of the city above Wadi Hanifa, mid-July at 1:30 pm, the hottest hour of the day. Portrait orientation.

Viewpoint and composition: from a shaded public balcony about ten meters above a sunken plaza, looking northwest. 35mm lens at eye height, held level. The composition is asymmetrical: the balcony parapet runs diagonally from the lower right toward the left middle distance, leading the eye into the city.

Human anchor, not a portrait: in the lower right third, a father and his daughter of about seven stand at the parapet, seen in three-quarter view from behind, together about a quarter of the frame height. She stands on the parapet's low stone step with both hands on its earthen top, watching a tram pass below; his hand rests lightly on her shoulder. He wears a white thobe, white ghutra and black agal; she wears a simple mustard cotton dress. Further along the balcony, an elderly woman in a black abaya sits on a stone bench.

The foreground floor: pale honed limestone carrying a woven pattern of sunlight: a few large soft-edged pools of light from the high structure, each cut into small crisp diamonds and triangles by a lattice about ten meters overhead. A few of these shapes fall on the parapet and on the father's thobe.

The city in the middle ground: five- to ten-story buildings in a new Najdi language: thick earthen walls in ochre and rose, small deep-set triangular windows, stepped crenellated parapets, shaded loggias, bridges between buildings at several levels, terraces stepping down to the plaza and a wide stone stair. A slim ivory two-car tram crosses on a slender viaduct that passes through an arcade in one building. About thirty small figures spread calmly across the levels: families, children, men in thobes, women in abayas. A few sidr trees.

The shade system above: a monumental woven structure forty to fifty-five meters up, rising over the plaza and lowering toward the left, made of long flat ribbons about two and a half meters wide that pass over and under one another like the warp and weft of Saudi Al-Sadu weaving, in matte black photovoltaic ceramic, ivory ceramic and terracotta, joined at dark steel nodes, with diamond and triangle openings. It rests on colossal tapered rammed-earth columns whose tops branch into ribs that receive the ribbons; the columns recede in a diagonal rhythm.

The desert: on the left, near the horizon, the structure ends in a serrated edge of triangular teeth, and beyond and below it the open desert of the Tuwaiq plateau and the limestone cliffs of Wadi Hanifa glare under hard white sun and dust haze.

Light and shadow: the sun is high, about seventy degrees, in the west, ahead and to the left, outside the frame. Every sunlit patch comes through real openings and lands offset to the right of them and toward the camera. Where a patch of sun falls on a person, it lights the side facing left. The shade is luminous from bounced light; no visible light beams.

Photographic character: f/8, focus on the father and daughter with the city still sharp enough to read, natural skin tones and real fabric folds, nobody looking at the camera, natural low-saturation color, fine grain.

Keep the main subjects inside a central 5:7 portrait area, with a thin margin at top and bottom that can be cropped.

Avoid: text, signs, logos, watermarks, glass towers, neon, flying vehicles, robots, holograms, fountains, lush greenery, structures without visible supports, a flat ceiling, a hanging carpet or fabric, posed smiles, eye contact with the camera, duplicated people, perfect symmetry.
```

### Midjourney
```
documentary architectural photograph, future Riyadh above Wadi Hanifa, July afternoon heat; from a shaded balcony, a Saudi father in white thobe and ghutra and his young daughter in a mustard dress stand at an earthen parapet, three-quarter view from behind, lower right; crisp diamond and triangle sunlight shapes inside soft pools of light on pale limestone and on his thobe; below, a multi-level plaza with calm families, new Najdi ochre buildings with small triangular windows and stepped parapets, bridges, slim ivory tram on a viaduct through an arcade; overhead a monumental woven shade structure of interlaced flat ribbons, Sadu warp and weft logic, black photovoltaic, ivory and terracotta ceramic, held by colossal tapered rammed-earth columns branching at the top; on the left the structure ends and the Tuwaiq plateau desert glares; 35mm, f/8, natural muted color, fine grain --ar 5:7 --style raw --stylize 75 --no text, signage, logo, neon, glass skyscraper, flying car, robot, fountain, jungle, carpet, posing, eye contact
```
Extra negatives for F2: `close-up portrait, studio light, stock photo, glamour retouching`

## F3 — Sculpted Sunlight

### GPT Image (portrait 1024×1536, quality high)
```
Fine-art photograph about sunlight, set in a Saudi city that does not exist yet and photographed as if it were real. Riyadh, a public terrace on the western edge of the city above Wadi Hanifa, mid-July at 1:30 pm, the hottest hour of the day. Portrait orientation.

Viewpoint and composition: camera one meter above a broad shaded stone terrace, looking northwest along it toward the edge where it overlooks the city. 35mm lens, level. The lower forty percent of the frame is the terrace floor and three wide, shallow stone steps; the upper sixty percent is the city and the woven structure above it. Balanced but asymmetrical.

The main subject, sculpted sunlight: across the pale honed limestone floor and the steps lies woven light. A few large, soft-edged pools of sunlight come through the high structure fifty meters up; inside each pool, a woven lattice about ten meters overhead cuts the light into small, crisp, interlocking diamonds and triangles. Two scales of the same geometry, one soft, one sharp. The lattice ribbons are visible at the top of the frame. The light lands to the right of the openings that cast it and toward the camera, because the sun is high in the west. On the step edges the pattern folds cleanly over the stone.

People: in the left middle of the frame, a girl of about seven in a mustard cotton dress walks across the light, small diamonds of sun on her dress and arm; a few steps behind her, her father in a white thobe and white ghutra. Together they are about a sixth of the frame height. A few small figures further away on the terrace.

The city beyond the terrace edge: new Najdi buildings with thick ochre and rose earthen walls, small deep-set triangular windows and stepped crenellated parapets, linked by bridges at several levels; a slim ivory tram on a viaduct through an arcade; colossal tapered rammed-earth columns whose tops branch into ribs that hold the high woven structure of long flat ribbons passing over and under one another like the warp and weft of Saudi Al-Sadu weaving, in matte black photovoltaic ceramic, ivory ceramic and terracotta.

The desert: on the left, near the horizon, the structure ends in a serrated edge, and the open desert of the Tuwaiq plateau glares beyond, white-gold in haze.

Light: the sun is high, about seventy degrees, in the west, ahead and to the left, outside the frame. Strong but natural contrast between the lit shapes and the cool luminous shade; no visible light beams, no haze in the foreground.

Photographic character: f/8, focus on the light on the floor in the near middle, deep enough that the city is legible, natural low-saturation color in ivory, ochre, terracotta and black, fine grain.

Keep the main subjects inside a central 5:7 portrait area, with a thin margin at top and bottom that can be cropped.

Avoid: text, signs, logos, watermarks, glass towers, neon, flying vehicles, robots, holograms, fountains, lush greenery, structures without visible supports, light patterns that match no opening, theatrical light rays, a printed rug pattern on the floor, duplicated people, perfect symmetry.
```

### Midjourney
```
fine-art photograph of sunlight in a future Saudi city, low camera on a broad shaded stone terrace in Riyadh above Wadi Hanifa, July afternoon; the lower part of the frame is pale limestone and shallow steps covered with woven sunlight: large soft-edged pools of light, each cut into small crisp interlocking diamonds and triangles by a woven lattice overhead; a young girl in a mustard dress walks through the light, her father in white thobe behind her, small in frame; beyond, new Najdi earthen buildings, bridges, slim ivory tram, colossal rammed-earth columns branching into a high structure of interlaced flat ribbons, Sadu warp and weft logic, black photovoltaic, ivory and terracotta ceramic; on the left the structure ends and the desert glares white-gold; 35mm, f/8, muted ivory ochre terracotta black palette, fine grain --ar 5:7 --style raw --stylize 100 --no text, signage, logo, neon, glass skyscraper, flying car, robot, light rays, rug, carpet, fountain, jungle
```
Extra negatives for F3: `stained glass, disco lights, colored light, lens flare`

## Tool notes

- GPT Image: no negative-prompt field, so each prompt ends with an "Avoid" sentence. Portrait output is 2:3 (1024×1536); the 5:7 crop removes about 6.6% of the height, which is why each prompt asks for a margin. Enlargement to 5906×8268 is then about ×5.8, so an AI upscaler is required.
- Midjourney: supports `--ar 5:7` directly. It ignores exact counts and distances, so those are left out of its version. `--style raw` and a low `--stylize` keep it closer to the text. After round 1, the chosen image can be used as a style reference (`--sref`) for variations.
