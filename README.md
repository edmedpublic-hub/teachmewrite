# TeachMeWrite

A Mastery-Based Learning Management System (LMS) for Pakistani students --
Matric through CSS/Competitive exams. Three-pillar architecture: Theory,
Practice, AI Feedback. Four tiers (Basic / Intermediate / Advanced /
Professional). Multi-tenant (Students / Teachers / Parents / Institute Admins).

Built by an educator with 25+ years of English teaching experience, as a
150-day engineering capstone: build a competitive AI product, document the
journey daily, prepare for an AI Engineering role.

---

## Status (as of Day 120, 2026-12-12)

**Question bank:** 44 active questions across 5 lesson units, per-unit 9 / 9 / 10 / 8 / 8 (Day 120 `f3dcf67`). Every lesson unit has 8 or more, so an 8-question test at the 80% threshold has a mastery margin: one wrong answer passes at 87.5, two wrong fail at 75.

**Phase 2 (Frontend & UI) -- Day 15 of 50.**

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
book/ Daily chapters, day_100.md .. day_119.md (day_112.md is folded into day_113.md)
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
   **Current scripted bootstrap (Day 120):** Cell 1 (clone + secrets), Cell 0.6 (env, pip, migrate, Django, cloudflared, two public 401s), Cell 0.6b (users + seed, 44 questions), Cell 0.7-full (npm build, serve, three public 200s). Run the read-only `CELL S` session snapshot before each browser testing session.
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

## Known issues (open as of Day 120)

- **Test-submit timeout on the adaptive test page (open).**
  `POST /api/v1/adaptive/test/<id>/submit/` times out in the browser with
  no server-side log entry, under both QUIC and HTTP/2 tunnel protocols.
  The route exists, the CORS preflight returns 200 with correct headers,
  the tunnel is stable, and the submit handler in `TestView.jsx` is
  correct; the failure is at the browser-to-edge connection layer. The
  next observation is the browser's Network-tab entry for the POST --
  whether it appears, its status, its type, its time, and whether an
  `OPTIONS` entry appears above it. See `book/day_120.md` section 4,
  Entries 5 and 6.

- **`handleApiError` no-response message says "CORS error" but the
  cause is often the network layer (CORS, QUIC, or connection refused).**
  Day 120 surfaced this: the CORS preflight returned 200 with correct
  headers while the request failed at the connection layer. Task B,
  deferred to Day 121: broaden the message to name the layer without
  asserting the cause.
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
