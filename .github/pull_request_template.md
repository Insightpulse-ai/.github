## Summary

<!-- 1-3 lines: what changed and why -->

## Changes

- <!-- path: one-line intent -->

## Evidence

<!-- Required for deploy, migration, schema change, or config change. -->
<!-- Omit this section if not applicable. -->

- command: `...`
  result: PASS|FAIL
  saved_to: `docs/evidence/<stamp>/<task>/...` (or N/A)

## Checklist

- [ ] Follows [CONTRIBUTING.md](https://github.com/Insightpulse-ai/.github/blob/main/CONTRIBUTING.md) (branch + commit convention)
- [ ] No secrets or credentials in the diff
- [ ] No deprecated stacks introduced (Supabase, n8n, Vercel, Cloudflare, DigitalOcean, Mailgun, Wix, Mattermost)
- [ ] No forks of upstream Microsoft, OCA, or Databricks baselines (pin + thin delta only)
- [ ] If this is a new content repo: bootstrap contract satisfied (README Quick Start, `Makefile bootstrap`, root `.env.example`, `CONTRIBUTING.md`, `CLAUDE.md` ≤ 200 lines)
- [ ] If this touches UI: screenshots attached
- [ ] If this adds a dependency: upstream source + license verified
