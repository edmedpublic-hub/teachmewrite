# TeachMeWrite

A Mastery-Based Learning Management System (LMS) for Pakistani students --
Matric through CSS/Competitive exams. Three-pillar architecture: Theory,
Practice, AI Feedback. Four tiers (Basic / Intermediate / Advanced /
Professional). Multi-tenant (Students / Teachers / Parents / Institute Admins).

Built by an educator with 25+ years of English teaching experience, as a
150-day engineering capstone: build a competitive AI product, document the
journey daily, prepare for an AI Engineering role.

---

## Status (as of Day 117, 2026-12-06)

**Phase 2 (Frontend & UI) -- Day 13 of 50.**

- Pillar 1 (Auth): Django JWT, working. Navbar shows actual unlocked tier via `/me/`.
- Pillar 2 (AI Feedback): FastAPI on Cloud Run, working end-to-end via /studio.
- Pillar 3 (Persistence): **WORKING END-TO-END IN PRODUCTION** as of Day 110.
  - Browser /studio submission -> Cloud Run /feedback -> Claude
  - BackgroundTask POST -> public Django tunnel -> callback auth -> row
  - Row appears in /essays for the submitting user
  - Browser-verified 2026-11-17: score 42, tier PROFESSIONAL, visible in list
  - **Day 111: Django tunnel is now named and stable.** Named cloudflared
    tunnel at `api.teachmewrite.com` (UUID `4cdfe145-...`). DNS CNAME is
    proxied and persistent; credentials on Drive at `.secrets/cloudflared/`.
    The Day 110 per-session `deploy.yml` edit is retired.
  - **Deploy of `83e25e0` shipped on Day 113** (run `45877905216`, revision
    `teachmewrite-ai-00103-ruz`, gate 20/20, promoted to 100% traffic).
    The gate failures between Days 111 and 113 were three independent
    causes: a stale Anthropic key in Secret Manager, a second stale copy
    in GitHub Actions secrets, and a genuine prompt ambiguity for golden
    case `g13`. See `book/day_113.md`.
- Tier linkage: closed Day 106. `/me/` exposes `current_tier` + `tier_progress`.
- "My Essays" UI: shipped Day 109. `/essays` route, Navbar link, paginated
  list with per-card expand/collapse.

Day-by-day chapters in `book/day_NNN.md`. The latest chapter is the most
current picture of state.

---

## Repository layout
teachmewrite/
backend/ Django + DRF (auth, curriculum, progress)
frontend/ React (Vite) + Tailwind CSS
ai-service/ FastAPI (Cloud Run, calls Claude Haiku)
.github/workflows/ CI/CD (build, gate, deploy)
book/ Daily chapters, day_100.md .. day_117.md
notebooks/ Older Colab notebooks (Days 85-95)
ARCHITECTURE.md System map (current as of Day 117)
TRANSITION_PROMPT.md Bootstrap doc for a fresh chat session
README.md This file

Deployment targets:

- **Django backend**: runs on Colab :8000 during development, reached at
  `api.teachmewrite.com` through a named cloudflared tunnel. Not yet on
  Cloud Run (Phase 3).
- **React frontend**: built with Vite, served by `serve -s` from a
  serve-root matching the Vite `base`, reached at `app.teachmewrite.com`
  through the same named tunnel.
- **FastAPI ai-service**: deployed to Cloud Run `teachmewrite-ai` in
  `asia-south1`.

The tunnel is a named cloudflared tunnel (UUID `4cdfe145-...`), not a
per-session quick tunnel. Its hostnames do not rotate, and `deploy.yml`
points at `api.teachmewrite.com` permanently. See `RULES.md` Part 4 for
the pre-push probe and `book/day_111.md` for the setup.


---

## Quick start (fresh Colab session)

The resume pattern, one concern per cell. The authoritative version lives in
`TRANSITION_PROMPT.md`; this is the summary.

1. **Cell 0**: bootstrap -- mount Drive, read Colab Secrets into `os.environ`,
   set git identity, clone repo at `main`.
2. **Cell 0.6**: origin restart -- write `backend/.env` from the Drive key,
   pip install, migrate, runserver on `:8000`, load named-tunnel credentials
   from Drive, start `cloudflared` with both `api.` and `app.` ingress rules,
   verify two specific 401s at `api.teachmewrite.com`.
3. **Cell 0.6b**: seed the four demo users (`student_basic`,
   `student_intermediate`, `student_advanced`, `student_css`, all
   `testpass123`). Idempotent. Without it every login is a correct 401.
4. **Seed curriculum**: run `backend/seed_learning_data.py`. Required before
   any test run -- the Day 117 regression test skipped without it.
5. **Cell 0.7**: frontend up -- `npm install`, `npm run build`, then
   `serve -s` rooted at `/content/serve-root` with `dist/` copied to
   `serve-root/teach-me-write/` and `index.html` also copied to
   `serve-root/index.html`.
6. **Tests**: `python manage.py test lessons` from `backend/`.

All cells are idempotent. Re-running a cell is safe. A failed cell names the
specific step that broke.

---

## Deploying ai-service changes

Any commit under `ai-service/**` or `.github/workflows/**` triggers the
deploy pipeline:

1. Build Docker image, push to Artifact Registry
2. Deploy to Cloud Run staging tag (`--no-traffic`)
3. Wait for staging health (up to 150s)
4. Golden-set gate (3 runs, 2-of-3 rule, LLM judge, min-helpfulness 3)
5. Promote to 100% traffic (only if gate passed)

Secrets: `ANTHROPIC_API_KEY` and `INTERNAL_API_KEY` are read via
`--set-secrets` from Secret Manager. Each secret needs its own
`roles/secretmanager.secretAccessor` binding on the Cloud Run SA
(`195673983724-compute@developer.gserviceaccount.com`). New secret =>
new binding. This is not automatic (Day 108 finding).

Env vars: `deploy.yml` line 59 holds non-secret configuration.
Notable values today:
  - `JWT_SECRET_KEY=django-insecure-dev-only-change-in-production` -- MUST match Django's SECRET_KEY for JWT decode to work. Rotates to Secret Manager when Django deploys to Cloud Run (Phase 3).
  - `DJANGO_API_URL=https://api.teachmewrite.com/api/v1/writing/feedback-callback/` -- the named-tunnel callback target, set since Day 111.

---

## Deploying Django or Frontend changes

Neither is deployed yet. Both run locally via Colab. The pipeline paths
filter is `['ai-service/**', '.github/workflows/**']` -- backend and frontend
changes go to GitHub but do not deploy. Migrating Django to Cloud Run is
Phase 3 work (Days 125-138 in the current roadmap).

---

## Documents and their roles

| File | Purpose |
|---|---|
| `README.md` | This file. Front door. What the project is, how to resume. |
| `ARCHITECTURE.md` | Full system map: every module, every endpoint, every model. |
| `TRANSITION_PROMPT.md` | Bootstrap doc for opening a fresh chat session. |
| `book/day_NNN.md` | Daily engineering journal. Latest = most current state. |
| `backend/API_ENDPOINTS.md` | Backend endpoint reference (if maintained). |
| `ai-service/docs/runbook.md` | Incident response for the AI service. |
| `ai-service/docs/evaluation.md` | Day 90 golden-set evaluation report. |

**When in doubt about state, read the latest `book/day_NNN.md`.**
The daily chapter is the source of truth for what is working, what is
pending, and why.

---

## Known issues (open as of Day 117)

- **Login works end-to-end (Day 115).** The six-failure chain that started
  on Day 114 is fixed: relative axios base URL (now absolute with `/api`),
  Django CORS (`CORS_ALLOWED_ORIGINS`), CSRF (`CSRF_TRUSTED_ORIGINS`),
  ai-service CORS in `deploy.yml`, and the empty-runtime-DB seed. The
  persistence loop is proven on the stable named tunnel: browser submit
  -> Cloud Run -> Claude -> background callback -> `api.teachmewrite.com`
  -> `WritingFeedback` row (score 42, tier BASIC) -> `/essays` card.
  See `book/day_115.md`.
- **Login errors are visible and persist (Day 116).** `handleApiError` names
  the failure instead of "Network Error`; the display reads from
  `AuthContext` so it survives the `PublicRoute` re-mount; the axios
  interceptor computes `isLoginRequest` and skips the refresh-and-redirect
  branch for `/auth/token/` so a wrong password does not navigate away.
  The dashboard fallback no longer claims "completed all lessons" on a
  fresh account. See `book/day_116.md`.

- **Tier ladder works end-to-end (Day 117).** `TierProgress.update_progress`
  flips `is_unlocked` on the next tier when the current tier is completed,
  using `Tier.get_next_tier` (a helper defined and never called before).
  Closes Day 106 finding 1: a student who masters every BASIC lesson now
  graduates to INTERMEDIATE automatically. Regression test in
  `backend/lessons/tests.py` covers the all-mastered positive and the
  partial negative, both passing. Two pre-existing tests in the same
  module fail on `IntegrityError` in setUp and are Day 118 work.
  See `book/day_117.md`.

- **Django tunnel is stable and shipping (Days 111-113).** `api.teachmewrite.com` is a
  named cloudflared tunnel. `deploy.yml` line 59 points at it permanently.
- **Pre-push probe required.** Any commit that triggers `deploy.yml` must be
  pushed while `api.teachmewrite.com` answers 401 on `/api/v1/users/me/` and
  401 on the callback with no `X-Internal-Key`. The golden-set gate calls
  the ai-service synchronously and fails closed when the origin is down.
  See `book/day_111.md` section 4, Entry 3.
- **`urllib` probes need an explicit User-Agent.** Cloudflare Browser
  Integrity Check returns 403 / `error code: 1010` for the default
  `Python-urllib/...` UA. `requests` / `httpx` defaults pass. See
  `book/day_111.md` section 4, Entry 2.
- **Colab Secrets are not `os.environ`.** Use `google.colab.userdata.get()`,
  then export to `os.environ` in a shim cell. See `book/day_111.md` section
  4, Entry 1.
- **`essaysAPI` in api.js is appended after `export default api;`** -- ES module valid, stylistically unconventional. Refactor when api.js next changes.
- **Browser E2E screenshots not yet saved to Drive.** The Day 115 E2E proved the loop (callback 201, WritingFeedback row, `/essays` card) in the transcript. Saving a screenshot to `/content/drive/MyDrive/teachmewrite-ai/artifacts/` is a Day 118 task.
- **Test-harness discipline:** see Day 107 entries 1-5, Day 108 entries 5-6, Day 109 entries 1-5, Day 110 entries 1-3. Rules captured in Day 107 section 5.2, Day 109 section 5.6, Day 110 section 5.2.

---

## Working conventions

Working conventions, prohibitions, the session bootstrap, and the
pre-push probe requirements live in `RULES.md`. Read it before the
first cell of any session.

## License

Private project. Not yet open-sourced.

---

## Links

- GitHub: https://github.com/edmedpublic-hub/teachmewrite
- Cloud Run (ai-service): https://teachmewrite-ai-195673983724.asia-south1.run.app
- GCP project: `teachmewrite-prod` (region `asia-south1`)
