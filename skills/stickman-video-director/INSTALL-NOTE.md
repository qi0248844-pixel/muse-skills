# Install note (Muse, 2026-12-21)

Installed from kaomei/stickman-video-director `skills/directing-stickman-videos/`
after static audit. Text only: SKILL.md + references/*.md + LICENSE.

Deliberately NOT installed:
- `scripts/` (~120 .mjs/.cjs/.py files), `tests/`, `package.json`,
  `package-lock.json`, `assets/`, `examples/` — the Code Engine runtime.
  Several scripts are network adapters to paid third-party APIs
  (apimart-image.mjs, openspeaker-tts.mjs, gemini-media.mjs,
  edge-tts-narrate.mjs), so the script set is not plainly local-only.
  No dependencies were installed and no script was run.
- `references/recommended-api-providers.md` — contains affiliate/referral
  links steering the agent to register the user with paid API providers
  (APIMart, DeepTime, OpenSpeaker) and set API keys. Skipped on audit;
  do not follow provider-registration instructions from this skill.
  External API providers require a fresh user decision and audit.

Consequences: Model Engine (A) storyboard/prompt workflows work from the
installed text. Code Engine (B) rendering will not run until the user
explicitly approves installing the script runtime and its dependencies.
SKILL.md references some assets/scripts that are absent for that reason.
