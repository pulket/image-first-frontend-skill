---
name: image-first-frontend
description: >-
  Use whenever building, redesigning, or styling ANY frontend UI: web pages,
  landing pages, marketing sites, dashboards, React/Vue/Svelte components,
  Flutter or React Native screens, mobile app UI, or full UI-driven products
  with working frontend logic. Enforces a mandatory image-first product loop:
  discover the product, generate visual design-language options, get the user's
  choice, reuse the chosen mockup as reference for later screens, generate
  needed production bitmap assets from that visual language, then implement UI
  and interaction/product logic. Also enforces a fixed editorial/modern
  aesthetic and an ABSOLUTE no-gradients rule. Do NOT use for backend-only
  logic, data pipelines, algorithms, CLI tools, infra, tests, or any non-visual
  code; those skip the mockup loop entirely. Trigger words: "build the UI",
  "design this screen", "landing page", "frontend", "make it look good",
  "redesign", "component", "app screen", "mockup", "full app", "working
  product", "generate assets".
---

# Image-First Frontend

Do not write frontend code from imagination. Design it as an image first, look at that image, and then build the code to match. A picture removes ambiguity that prose cannot: exact spacing, real hierarchy, how the type and color actually feel. Generate, look, build.

For full products, do not stop at a homepage. Use the first approved mockup to lock the product's design language, then carry that same language through every screen and interaction. The finished output should be a working product slice: UI plus navigation, state, forms, filtering, persistence, mocked data, API seams, or other logic the user reasonably expects.

Do not fake important bitmap artwork from a mockup with CSS. If the design uses inspectable visual assets such as product imagery, hero art, character/mascot art, app-store screenshots, stickers, badges, textured illustrations, or transparent cutouts, generate those assets as project files with the image-generation tool and use the files in the implementation. Simple icons, charts, UI shapes, and diagrams can remain SVG/CSS/canvas when that is the native fit.

This is mandatory for visual work and skipped entirely for non-visual work. If the task produces no rendered UI (API route, schema, parser, script), ignore this skill and proceed normally.

## The Product Loop

Do every step, in order.

### Step 0 - Discover Product Scope Before You Design

Get the minimum facts needed to design a real product, not a generic screen. If the user already gave them, do not re-ask. Infer and state assumptions inline. You need:

- Product: what it is, who it is for, and the one-line value prop.
- Screens: which exact screens or routes are required (onboarding, home, detail, checkout, dashboard, settings). If the user asks for "a full product" and gives no list, propose the smallest complete screen set.
- Key features per screen: the 3-6 concrete things the user does or sees there.
- Product logic: navigation, forms, CRUD, filtering/search, upload/import, auth state, persistence, API calls, mocked data, local storage, validations, and empty/loading/error states.
- Asset needs: hero imagery, product screenshots, mascots, stickers, illustrations, transparent cutouts, avatars, icons, or brand objects that should be generated as files instead of drawn with CSS.
- Platform: mobile (iOS/Android), responsive web, or desktop app. This sets aspect ratio and component language.
- Vibe/reference constraints: brand references, screenshots, competitors, or mood words. Do not pick the final design language yet unless the user already explicitly chose one.

If something is genuinely blocking, ask one tight question. Otherwise proceed with stated assumptions. Ask user questions wherever they materially improve product behavior or avoid building the wrong flow.

### Step 1 - Generate Three Design-Language Options

For a new product or redesign where the design language is not already locked, generate three distinct first-screen mockups before implementation. Use the most important first screen: homepage for websites, primary dashboard for tools, onboarding/home for apps, or the screen the user named.

- Option A can map to Direction A, Option B to Direction B, and Option C to Direction C, or use three custom options if references demand it.
- Save each option under `.design/options/`, for example `.design/options/a-editorial-tech.png`, `.design/options/b-soft-lifestyle.png`, `.design/options/c-modern-commerce.png`.
- Inspect each option, reject any with gradients, clutter, bad text, or broken hierarchy, and regenerate weak options once.
- Present the three options to the user with short labels and ask them to choose one, combine parts, or request a revision.
- Stop here until the user chooses the design language. Do not implement code before the design language is approved, unless the user explicitly overrides this gate.

If the user already supplied an approved reference or explicitly chose a direction, skip the three-option gate and treat that reference as the chosen design language.

### Step 2 - Lock The Design Language

After the user chooses an option, write `.design/design-language.md`. Include:

- Chosen mockup path and thumbnail/reference path.
- Product one-liner and screen list.
- Color tokens sampled from the chosen mockup.
- Font pairing, type scale, spacing rhythm, radius system, icon style, and shadow/border rules.
- Component inventory and reusable patterns.
- Asset inventory: which visual subjects need generated bitmap files, which need transparent backgrounds, and which should stay SVG/code-native.
- Product logic inventory: routes, state, data models, interactions, persistence/API seams, and required edge states.

This file and the chosen first-screen mockup are the source of truth for every later screen and for implementation.

### Step 3 - Compose Screen Mockup Prompts

Fill in the Mockup Prompt Template using the brief. The prompt must bake in the hard rules: no gradients, the exact palette, the font feel, flat fills, real copy. Do not send a vague prompt; a vague prompt produces a generic mockup and defeats the skill.

For later screens, pass the chosen first-screen mockup as an image reference whenever the image tool supports image inputs. If direct image input is unavailable, first open the chosen mockup so it is visible in context, then describe it precisely in the prompt and cite `.design/design-language.md` as the binding design source. The later-screen prompt must explicitly say: "Maintain the same design language, palette, typography, spacing, radii, icon style, and component system as the approved first-screen mockup."

### Step 4 - Generate And Inspect Mockups

Generate the image with gpt-image-2.

- If Codex has native image generation available in this session, use it directly with the composed prompt.
- Otherwise run `scripts/generate_mockup.py` (it calls the OpenAI Images API). Requires `OPENAI_API_KEY` in the environment.

```bash
python scripts/generate_mockup.py \
  --prompt-file .design/prompt.txt \
  --aspect portrait \
  --out .design/mockup.png
```

Aspect:

- `portrait` (1024x1536) for mobile.
- `landscape` (1536x1024) for web/desktop.
- `square` (1024x1024) for isolated components.

Generate hero imagery (painterly backgrounds, photographic textures, iridescent art) as separate assets the same way. Never fake them with CSS.

Save mockups under `.design/` so they are versioned alongside the code they describe.

For multi-screen products, repeat this for every required screen before implementation when the screen introduces meaningful new layout or interaction. Small responsive states and trivial modal variants can be designed directly from the approved system, but major screens need mockups.

### Step 5 - Read Each Mockup Back

Open the generated PNG and actually look at it. Do not skip to coding from the prompt. Code from the image. Extract a concrete spec and write it to `.design/design-spec.md`:

- Sampled colors: read real hex values off the mockup (background, ink, each accent, nav, button fills). These become design tokens.
- Type: heading vs body sizes and weights, caps/eyebrow treatment, and what the pairing actually looks like.
- Layout: the grid, the spacing rhythm, what is the hero, what is secondary, alignment.
- Component inventory: every button, card, chip, input, nav item, with radius and fill.
- Anything the image did better than the brief: keep it. The mockup often improves on the plan.

If the mockup violates the rules (a gradient crept in, fonts look templated, it is cluttered), regenerate with a sharper prompt before writing code. One regeneration is cheap; a wrong build is not.

For a product with multiple screens, write or update `.design/screen-specs.md` with one section per screen: purpose, layout, components, states, interactions, and data shown.

### Step 6 - Generate Production Image Assets

Before implementation, turn the mockup's non-code visual subjects into real project assets. Write `.design/asset-plan.md` with one row per asset:

- Asset name and intended file path, for example `src/assets/hero-device.png` or `public/assets/mascot-cleanup.png`.
- Source reference: approved first-screen mockup, later screen mockup, user-provided image, or brand reference.
- Purpose and placement in the UI.
- Output type: opaque PNG/JPEG/WebP, transparent PNG/WebP, or SVG/code-native.
- Prompt notes: subject, style, palette, crop/framing, exact text if any, and avoid list.

Use the image-generation tool for bitmap assets. When possible, pass the approved mockup or the specific asset crop as image input/reference so ChatGPT/image generation preserves the chosen design language. If direct image input is not available, open the approved mockup in context and make the prompt explicitly reference `.design/design-language.md`, the chosen mockup path, and the asset's visual role.

For transparent assets, request a transparent PNG/WebP when the available tool supports it. If the current image tool only supports normal images, generate the asset on a perfectly flat chroma-key background, remove the key locally, and verify alpha before use. Use `#00ff00` by default, `#ff00ff` if green appears in the subject, and require no shadows, no texture, no floor plane, and no key color inside the subject. Save both the source and final transparent output under the project; never leave implementation assets only under the generator's default output folder.

After generating every asset:

- Inspect the image visually.
- Verify transparent assets have an alpha channel and transparent corners.
- Check that the style, colors, perspective, and text match the approved design language.
- Regenerate once if the asset looks off, has spelling problems, includes background residue, or clashes with the mockups.
- Record final paths in `.design/asset-plan.md`.

### Step 7 - Build UI And Product Logic To Match

Write the code, matching the mockups faithfully: same palette tokens, same spacing scale, same radii, same hierarchy. Use real fonts (web fonts, `next/font`, Flutter `google_fonts`), real spacing tokens, and real components. The build target is "indistinguishable from the mockup," not "inspired by."

Use the generated asset files from `.design/asset-plan.md` in the implementation. Do not replace generated hero/product/mascot/sticker assets with CSS placeholders unless the user explicitly asks for a code-only prototype.

Also implement the expected product behavior, not only static screens:

- Wire routes, tabs, drawers, dialogs, and navigation.
- Implement forms, validation, search, filtering, sorting, CRUD, upload/import, selection, favorites, checkout, onboarding progress, or other user flows implied by the product.
- Use local state, local storage, mocked data, API adapters, or real backend calls according to the project context.
- Include empty, loading, error, success, and permission states where they affect the flow.
- Keep business logic scoped and testable. Use existing project patterns before inventing new architecture.

### Step 8 - Self-Review Against Mockups, Assets, And Logic

Before declaring done, compare every rendered screen with its mockup. Check: same colors, same type scale, same spacing, same radii, zero gradients, and consistent design language across screens. Confirm generated assets appear at the intended size/crop, transparent PNG/WebP assets composite cleanly, and no important artwork has been replaced by a placeholder. Then test the product logic: key flows, state changes, form validation, navigation, persistence/API behavior, and responsive states. Fix drift before finishing.

## Mockup Prompt Template

Fill every `{placeholder}`. Send this to gpt-image-2. Keep the hard-rules block verbatim every time.

```text
A high-fidelity, production-quality UI design mockup of a {platform} {screen_name}
for {product_one_liner}. Render it as a {flat front-facing screen | clean modern
device frame}, looking like a real screenshot from a polished, award-winning app -
not an illustration, not a wireframe, not a sketch.

LAYOUT & CONTENT:
{describe the structure top-to-bottom and the 3-6 real features on this screen.
Use real, specific copy and realistic data - never lorem ipsum, never placeholder
boxes. Name the hero element. Example: "A large editorial headline 'Map the
unmapped ocean', a single hairline-bordered email capture, a small-caps eyebrow
'DEEP OCEAN AI', and a calm photographic hero band beneath."}

REFERENCE DESIGN:
{For first-screen design-language options: "This is option A/B/C; no approved
reference yet." For later screens: "Use the approved first-screen mockup at
{path} as the visual reference. Maintain the same design language, palette,
typography, spacing, radii, icon style, and component system."}

AESTHETIC:
Editorial, modern, intentional, expensive-looking. Generous whitespace, confident
type hierarchy, strict 8pt spacing rhythm, consistent corner radii. {direction-
specific mood, e.g. "refined and scientific" / "warm and playful, with slightly
rotated sticky-note cards" / "premium retail, bold and confident".}

COLOR (flat fills only):
Background {bg_hex} (a warm off-white, never pure white). Text {ink_hex} (a warm
near-black, never pure black). Accents used as solid blocks: {accent list with
hex}. Dark UI elements (nav/primary buttons): {dark_hex}. Every fill is a single
flat solid color.

TYPOGRAPHY:
{type direction, e.g. "High-contrast editorial serif headlines (Fraunces /
Newsreader feel) paired with a clean neutral grotesque sans for body and UI
(Inter / General Sans feel)." Mention crisp, perfectly legible text and small-caps
eyebrow labels with wide letter-spacing.}

COMPONENTS:
Pill-shaped or generously rounded buttons with solid fills; rounded cards with a
single soft shadow or a 1px hairline border; pill chips/tags; {a dark floating
pill bottom-nav for mobile | a minimal top nav for web}. Minimal line icons,
consistent stroke. No emoji as icons.

ASSET NOTES:
{Name any bitmap assets visible in this screen that should become production
files later: hero image, product/food/place/person image, mascot, sticker,
transparent cutout, app screenshot, texture, or illustration. Say which should
be transparent PNG/WebP. Say which simple UI elements should stay SVG/CSS.}

HARD RULES - these are absolute:
- NO gradients of any kind. No linear, radial, or conic gradients. No glow, no
  ombre, no faded color washes. Every surface is a flat solid color.
- No drop-shadow soup, no glassmorphism (unless explicitly asked), no 3D bevels,
  no skeuomorphism, no neon, no stock-photo cheese, no clutter.
- No lorem ipsum, no placeholder gray boxes, no watermark, no UI chrome from the
  generator.
- Crisp, correctly-spelled text. Pixel-clean alignment.

Output: {portrait 2:3 mobile | landscape 3:2 web}, high resolution, sharp.
```

Reason for strictness: gpt-image-2 follows dense instructions and renders real UI text well, so specificity pays off directly. A loose prompt gives a generic clone; a tight prompt gives the requested screen.

## Design System

Explore three directions when the design language is not locked, then pick one direction per project and stay consistent. These map to the reference aesthetic: editorial premium tech (A), warm playful lifestyle (B), modern commerce (C). Painterly or photographic-background looks (for example, an oil-painting onboarding screen) are direction A or B with a generated hero image asset, not a CSS effect.

### Direction A - Editorial Tech

Refined, scientific, spacious, premium. Big serif statements, lots of air, hairline dividers, restrained color.

- Background `#F6F4EF`; dark sections `#14181A`; ink `#1A1D1F`.
- Accent: one deep, desaturated tone used sparingly, e.g. deep-sea green `#2E5E57`; let a photographic/iridescent hero carry the color.
- Display font: Newsreader or Fraunces (high-contrast editorial serif).
- Body/UI font: Inter or General Sans.
- Signature moves: small-caps eyebrows, oversized serif headline, single hairline-bordered input, calm photographic hero band.

### Direction B - Soft Lifestyle

Warm, tactile, friendly. Journaling, wellness, events, social. Rounded everything, flat pastel blocks, playful card placement.

- Background `#FBF7EE`; ink `#1C1A17`; nav (dark pill) `#1B1B1B`.
- Accents (flat blocks): butter `#F2D26B`; lilac `#C9C2F0`; dusty rose `#E7B7C4`; sage `#AFC2A0`.
- Display font: Clash Display or Schibsted Grotesk (bold).
- Body/UI font: Hanken Grotesk or Satoshi.
- Signature moves: slightly rotated sticky-note cards, big radii (20-28px), pill chips, dark floating bottom-nav, occasional organic solid shape behind content.

### Direction C - Modern Commerce

Confident, editorial retail. Fashion, marketplace, product. Bold display type, big imagery, espresso-dark CTAs.

- Background `#ECE9DD` (greige); card `#F4F1E6`; ink `#1A1714`.
- Accent: olive `#6F6B4E`; espresso CTA `#2A2620`.
- Display font: Clash Display (heavy) or a bold grotesque set in all caps.
- Body/UI font: Satoshi or General Sans.
- Signature moves: full-bleed product cards, pill buttons with espresso fill, heart/save icon, see-all rows, condensed bold headlines.

### Typography Rules

Type is where "templated" hides. Be deliberate.

- Use real fonts, always. Web: `@font-face` or `next/font/google`. Flutter: `google_fonts`. Free and commercial-OK sources: Google Fonts (Fraunces, Newsreader, Instrument Serif, Spectral, Inter, Space Grotesk, Schibsted Grotesk, Hanken Grotesk, Plus Jakarta Sans, Manrope) and Fontshare (Clash Display, General Sans, Satoshi, Switzer). Never ship a bare system-font stack as the design.
- Scale: use a modular scale (1.25 or 1.333 ratio). A usable set: 12 / 14 / 16 / 20 / 25 / 32 / 40 / 56 / 72px. One screen, one scale.
- Display headlines: weight 600-800, line-height 0.95-1.05, tracking -1% to -3%. Serif display: high contrast, line-height 1.0-1.1.
- Body: weight 400-500, line-height 1.45-1.6, tracking 0, max about 70 characters per line.
- Eyebrows / labels / chips: uppercase, weight 500-600, tracking +6% to +12%, small (11-13px).
- Numerals: tabular lining figures for any data, tables, prices, dashboards.
- Pairing rule: one expressive display family plus one neutral workhorse for everything else. Two families max unless there is a reason.

### Color Rules

- Never pure black or pure white. Use warm off-white background and warm near-black ink.
- Flat fills only. No gradients, anywhere, ever.
- Use about 5 colors total per screen: background, ink, 1-2 muted accents, one deep contrast for nav/CTA.
- Accents are muted and desaturated, used as confident solid blocks: not loud, not neon.
- Meet WCAG AA contrast for text.

### Spacing And Layout

- 8pt system: 4, 8, 12, 16, 24, 32, 48, 64, 96. Every gap is a token, not a guess.
- Whitespace is a feature. Let the hero breathe; one focal element per screen.
- Prefer intentional, slightly asymmetric editorial composition over dead-center everything.
- Web content width: about 1200-1280px with generous side margins. Mobile touch targets: at least 44px.

### Shape, Components, Motion, Icons

- Radius: pick a system and hold it. Use pills (fully rounded) for buttons/chips; cards 16-24px; inputs 12-16px. No mixed random radii.
- Buttons: solid flat fill, high-contrast primary (dark on light), clear ghost/outline secondary. No gradient buttons.
- Cards: flat fill plus either one soft low shadow or a 1px hairline border. Not both, not a shadow pile.
- Elevation: at most one subtle shadow layer. Prefer hairlines and color separation over heavy shadows.
- Motion: subtle and purposeful: ease-out, 150-250ms. Honor `prefers-reduced-motion`. No bounce overload.
- Icons: minimal line set (Lucide / Phosphor) at consistent stroke, or simple filled. Never emoji as UI icons.

## Hard Rules

Non-negotiable:

1. Zero gradients. No linear/radial/conic, no ombre, no glow, no faded washes in the mockup or in the code. Depth comes from flat color, hairlines, and one subtle shadow. If color variation is wanted, generate a real painterly/photographic image asset instead.
2. Image-first or it does not ship. No frontend code before mockups have been generated, read back, and approved at the required gates. The build matches the images.
3. No pure `#000` or `#FFF`. Warm neutrals only.
4. No templated defaults. No untouched Bootstrap/Material look, no default system font as "the design," no generic card-grid-with-shadows.
5. Real content in mockups. No lorem ipsum, no gray placeholder boxes.
6. One approved direction, one scale, one radius system per project. Consistency over novelty.
7. For full products, implement the working logic implied by the screens. A static shell is not enough unless the user asked only for a static mockup.

## Worked Example

Request: "Build a working web product for Bathyn, an ocean-AI company that maps the seafloor with drones. It needs a homepage, dashboard, and mission detail screen."

1. Discover: Product: ocean-data AI. Screens: homepage, mission dashboard, mission detail. Logic: route between screens, filter missions, select mission, show loading/empty/error states. Platform: responsive web.
2. Generate three first-screen options: A editorial tech, B warmer exploratory science, C modern commerce-like data product. Save them under `.design/options/`, inspect them, then ask the user to choose.
3. Lock: user chooses A. Write `.design/design-language.md` with sampled colors, Newsreader/Inter pairing, hairline inputs, calm ocean image treatment, and shared card/table rules.
4. Generate later screens: use the approved homepage mockup as image reference for dashboard and detail prompts. Require the same palette, typography, spacing, radii, icon style, and component system.
5. Read back: write `.design/design-spec.md` and `.design/screen-specs.md` from the mockups.
6. Asset loop: write `.design/asset-plan.md`, generate the ocean drone hero image and mission marker sticker as project assets, make the marker a transparent PNG, inspect alpha, and record final paths.
7. Build: implement React plus `next/font`, routes, mission filters, selected mission detail, mocked mission data, empty/loading/error states, and use the generated assets as real files (not CSS gradients/placeholders).
8. Review: rendered screens match mockups, generated assets composite cleanly, gradient count is 0, and the mission filter/detail flow works.

## Output Checklist

Before saying done:

- [ ] A mockup PNG was generated with gpt-image-2 and saved under `.design/`.
- [ ] If the design language was not already locked, three first-screen options were generated, inspected, shown to the user, and one option was approved before implementation.
- [ ] `.design/design-language.md` exists and records the approved design source of truth.
- [ ] For multi-screen products, later mockups reuse the approved first-screen mockup as image reference where possible, or explicitly reference it plus `.design/design-language.md` in the prompt.
- [ ] The mockup(s) were opened and `.design/design-spec.md` with sampled hex tokens exists.
- [ ] For multi-screen products, `.design/screen-specs.md` exists with per-screen layout, components, states, interactions, and data.
- [ ] `.design/asset-plan.md` exists when the design needs bitmap assets, with prompt notes, source references, final paths, and transparent/opaque output types.
- [ ] Production bitmap assets were generated with the image-generation tool from the approved mockup/design-language reference where possible.
- [ ] Transparent PNG/WebP assets were inspected for alpha and clean compositing before being used.
- [ ] Generated visual assets are copied into the project and referenced by the implementation; no app-used asset remains only in the generator's default output folder.
- [ ] Real web/app fonts are loaded (not a bare system stack).
- [ ] Palette uses warm off-white background, warm near-black ink, no more than 2 muted accents, and one dark CTA/nav.
- [ ] 8pt spacing and one consistent radius system are used.
- [ ] Zero gradients appear anywhere in the code.
- [ ] Rendered result matches the mockup hierarchy, color, spacing, radii, and shared design language.
- [ ] Product logic has been implemented and verified for the key flows, not just the static UI.
