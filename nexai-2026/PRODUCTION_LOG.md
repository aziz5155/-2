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
| | Generation round 1 | (fill in: tool, model version, prompt ID, seed or job ID, kept/rejected) |
| | Red-team review and fixes | (fill in: inpainting/edits, with the prompt used for each edit) |
| | Upscale and final prep | `prepare_submission.sh` (ImageMagick: crop 5:7, sRGB, 300 dpi, JPG) |

## Shared negative list (for tools that accept a negative prompt or `--no`)

```
text, letters, signage, logo, watermark, signature, flying cars, drones, robots, neon, cyberpunk, holograms,
glass curtain-wall skyscrapers, random towers, spaceship architecture, floating unsupported structures,
bent or warped columns, melted geometry, duplicated people, cloned faces, extra fingers, deformed hands,
crowd, jungle, waterfalls, fountains, lakes, oversaturated colors, HDR halos, plastic CGI look,
video game render, real-estate advertisement, hanging carpet, printed rug pattern, Moroccan zellige,
Persian domes, wooden mashrabiya, lens flare, tilted horizon
```

Midjourney suffix for every prompt: `--ar 5:7 --style raw --stylize 100` (add the per-prompt `--no` list).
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
