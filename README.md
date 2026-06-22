# Image-First Frontend Skill

A Codex skill for building UI-driven products through an image-first workflow.

It makes Codex:

- Generate three first-screen design-language options before implementation.
- Ask the user to choose the final design direction.
- Reuse the approved mockup as the reference for later screens.
- Generate production bitmap assets when the mockups need real imagery or transparent cutouts.
- Build the UI plus working product logic such as navigation, state, forms, search, mocked data, and edge states.
- Enforce a no-gradients visual system.

## Install

Copy this folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R image-first-frontend-skill ~/.codex/skills/image-first-frontend
```

Then invoke it in Codex:

```text
Use $image-first-frontend to build this product through approved mockups first, generate needed image assets, then implement the UI and working logic with no gradients.
```

## Files

- `SKILL.md` - the skill instructions.
- `agents/openai.yaml` - optional UI metadata for Codex.
- `scripts/generate_mockup.py` - fallback OpenAI Images API helper when native image generation is unavailable.

## Notes

The fallback script requires `OPENAI_API_KEY` in the environment. The skill prefers native Codex image generation when available.

## License

MIT
