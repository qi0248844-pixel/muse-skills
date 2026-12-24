# Install note — muse-xkit + x_post_fetch (2026-12-24)

- Sources audited at: Jonnyhlkw/muse-xkit @ 72602c6dbecf3ae7927119e6e5e00788a8701705 (v3.0.1);
  nyanshiba/muse-tan @ 52619956593c0ad99b9024ac7f564bed973b4528
  (workspace/custom-skills/x_post_fetch + workspace/custom-connectors/custom.x_thread).
- The user was told the pulled code had not passed the system execution-risk check and
  explicitly agreed to continue on 2026-12-24. Static audit was done sandboxed, without
  running the code.
- Audit findings: no telemetry/analytics; no reading of user credentials, cookies or
  unrelated env secrets. Optional API keys (Exa/Tavily/Keenable/AI-ML) are read from
  XKIT_* env vars and sent only to their own API endpoints, via curl stdin header
  config (not argv). Search queries go to third-party public channels (FxEmbed,
  public Nitter instances, DuckDuckGo, Startpage, Tavily keyless, You.com, Exa,
  Keenable when enabled, trends24/tweets24/getdaytrends, newsnow) — treat queries as
  disclosed to those services. Local behaviors: Tor SOCKS autoprobe at 127.0.0.1:9050,
  optional SearXNG autostart script (disabled locally via XKIT_SEARXNG_AUTOSTART=0),
  Grok CLI fallback only if already signed in (not installed here; do not enable),
  trends/watch state file ~/.xkit_state.json, media download only on explicit flag.
- x_thread connector: talks to x.com / api.twitter.com with the public X web bearer
  plus a guest token (no account), honors the environment HTTPS proxy by default;
  --direct-network is opt-in only and must not be enabled on the agent's initiative.
- Installed: muse-xkit (SKILL.md, README.md, LICENSE, scripts/xkit.py, mcp/server.py),
  x_post_fetch (SKILL.md, skill.yaml), custom.x_thread connector (connector.yaml,
  CONNECTOR.md, README.md, bin/*). Upstream tests/.github not installed.
- Local config: XKIT_KEENABLE=1 (keyless), XKIT_SEARXNG_AUTOSTART=0; paid legs
  (AI/ML API, Weir, syndication, Grok) stay off; no keys registered or stored.
