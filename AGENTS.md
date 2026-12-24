# GRIDGO Admin

Support invited staff and privileged operators at the pickup hub.

Infer the deliverable and observable acceptance criteria from the request. For implementation, choose reversible defaults and continue through verification without waiting for routine approval. Diagnose failures, correct them within scope and rerun checks. If a decision or missing access blocks one part, continue independent work. Preserve existing edits and respect review-only requests. Report the result, evidence and remaining gaps.

The newest request decides how a feature works. This file, the guides, comments and tests describe today's behaviour and are not a reason to keep it. Update them with the feature.

[Shared working defaults and example prompts](https://github.com/gridgoph/gridgo-api/blob/dev/WORKFLOWS.md)

## Project boundaries

- This is the Expo SDK 57 staff app. Clerk authenticates. `lib/access.ts` resolves `/auth/me` and `/staff/me`. Preserve access, pause and invitation gates in the root and tab layouts. Select the caller’s actual staff or privileged membership in `lib/api.ts`.
- The gridgo-api contract is `docs/HUB_HANDOVER_API.md`. Only HTTP 200 from `POST /staff/hub/claims` authorizes a handout. Keep QR and code in memory only in `store/scan.ts`. `lib/handover.ts` handles refusals and the returned escalation path.
- Keep camera and typed fallback available. Shared mobile tokens live in `global.css` and `constants/theme.ts`. Keep status labels legible in both themes.

## Acceptance criteria

- For changed claims or access, test both permitted and refused actions. Verify mismatch, lockout or transport failure cannot produce a successful handout.
- Exercise the changed path and a relevant failure or recovery. For UI changes inspect the affected states on a suitable target. Distinguish native behavior from Expo web.
- Run focused Jest tests during iteration. For app changes check `npx tsc --noEmit`, `npm run lint` and `npm test -- --maxWorkers=2` as appropriate to scope. Await React Native Testing Library 14 renders and events. Isolate interacting cases if subsequent renders go blank.

See [README](README.md) for setup and release. For version-specific changes consult the [Expo SDK 57 documentation](https://docs.expo.dev/versions/v57.0.0/). Web development uses `admin.localhost` on a free port outside 8081–8083. The API must allow that origin in both CORS and Clerk. A stale Metro bundle may need a restart with `--clear`.
