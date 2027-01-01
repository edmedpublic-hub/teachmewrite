> **S2 (Day 128) — Document status note**
>
> This `ARCHITECTURE.md` is the **prototype's system map** — the system as built
> through Day 127 (Django 5.2 + DRF, React 19/Vite, FastAPI on Cloud Run, SQLite
> local, the named tunnel `api.teachmewrite.com`). It is **not** the R1 target
> architecture. The R1 target is the Specification's (`docs/MASTER_SPEC.md` v3.0)
> tenant-isolated, domain-engine-driven, evidence-based mastery system described by
> milestones M1–M8. Where this file and the Specification disagree, **the
> Specification wins.** Use this file to understand what exists today; use the
> Specification to understand what M1–M8 must build.

# TeachMeWrite -- System Architecture Map

**Last updated:** Day 127 (2026-12-20)
**Scope:** Current state of the running system. What exists, how it connects,
what is wired vs. built-not-wired.

This file is the deep reference. For the front door, see `README.md`. For
session bootstrap, see `TRANSITION_PROMPT.md`. For narrative state with
debugging context, see `book/day_NNN.md`.

---

## 1. What Exists

### 1.1 Backend (Django 5.2 + DRF)

**Role:** Auth, curriculum, progress, user roles, tier state, certificate
issuance. Source of truth for anything that is not AI-generated.

**Apps:**

| App | Models | Purpose |
|-----|--------|---------|
| `lessons` | 18 models | Curriculum (Lesson, Unit, LessonUnit, QuestionBank), progress (StudentProgress, StudentLessonProgress, TierProgress), tier state, students, schools, assignments, certificates, WritingFeedback |
| `api` | (views only) | All REST endpoints; views organized by concern (9 modules) |
| `auth` (Django built-in) | User, Group | Foundation user model (username, email, password, is_active) |

**Key models** (in `backend/lessons/models.py`):

- `Profile` -- one-to-one with User. Learning preferences, XP, streak, average score, `target_tier` (aspirational).
- `UserProfile` -- one-to-one with User. Role (STUDENT/TEACHER/PARENT/INSTITUTE_ADMIN/SUPER_ADMIN), institute membership, teacher metadata, parent-student links.
- `TierProgress` -- one-to-one-per-user-per-tier. `is_unlocked` gatekeeper, `is_completed` graduation signal, `mastery_percentage` property. **The changeable-tier model** (Day 106 finding, closed).
- `Lesson` -- curriculum unit with tier, order, prerequisite, mastery requirements.
- `StudentProgress` -- per-lesson mastery for the legacy adaptive flow.
- `StudentLessonProgress` -- per-lesson-unit mastery for the newer adaptive flow.
- `WritingFeedback` (Day 107) -- persisted AI feedback from `/studio`. Unique on `session_id` (idempotency). Stores `tier_at_submission` (futuristic artifact).
- `Certificate`, `Announcement`, `Assignment`, `AssignmentSubmission`, `Institute`, `Class` -- multi-tenant features (partly wired, partly built-not-wired).

**URL structure:**

| Path | Purpose |
|------|---------|
| `/admin/` | Django admin (superuser only) |
| `/api/auth/token/` | JWT obtain (username + password) |
| `/api/auth/token/refresh/` | JWT refresh |
| `/api/v1/` | Main API (router registered viewsets + function views) |
| `/api/v1/users/me/` | Current user + `current_tier` + `tier_progress` (Day 106) |
| `/api/v1/writing/feedback-callback/` | FastAPI background-task target (Day 107) |
| `/api/v1/auth/register/`, `/auth/change-password/` | Account management |
| `/api/v1/adaptive/*` | Adaptive learning endpoints |
| `/api/v1/diagnose-tier/` | Tier recommendation from writing sample |
| `/api/v1/mastery-report/`, `/api/v1/export-report/` | Reporting |

**Settings essentials** (`backend/writing_mastery_project/settings.py`):

- DB: SQLite at `backend/db.sqlite3` (Postgres migration is Phase 3 work)
- Auth: `rest_framework_simplejwt` (access 60min, refresh 7d, rotate + blacklist)
- CORS: allow localhost:5173, 127.0.0.1:5173, localhost:3000
- Timezone: Asia/Karachi
- `SECRET_KEY`: defaults to `django-insecure-dev-only-change-in-production` (Secret Manager migration Phase 3)
- `GEMINI_API_KEY`: placeholder (unused today; AI feedback is Claude via FastAPI)

**Known backend quirks:**

- `db.sqlite3` is gitignored but a 0-byte placeholder was committed. Migrations must run on every fresh session (Cell 6 of resume).
- `seed_learning_data.py` had a `models` import bug until Day 105 (`090622c`).
- `updateProfile` frontend call is mocked; real `/users/profile/` exists but is not called (Day 106 finding).

---

### 1.2 Frontend (React 19 + Vite + Tailwind)

**Role:** All user-facing UI. SPA under `/teach-me-write/`.

**Components** (`frontend/src/components/`, 20 total):

- **Auth:** `Login`, `Register`
- **Learning:** `LandingPage`, `Dashboard`, `UnitBrowser`, `LessonList`, `LessonDetail`, `LessonTeachingView`, `PracticeView`, `TestView`, `WritingPad`
- **AI:** `WritingStudio` (the /studio page, Day 105), `MyEssays` (the /essays page, Day 109)
- **Progress:** `MasteryReport`, `ProgressCircle`, `Certificates`, `CertificateVerify`
- **Account:** `Profile`, `TeacherDashboard`
- **Shared:** `Navbar`

**Routes** (`frontend/src/App.jsx`):

| Path | Component | Auth required |
|------|-----------|---------------|
| `/` | LandingPage | No |
| `/login`, `/register` | Login, Register | No (redirect if logged in) |
| `/dashboard` | Dashboard | Yes |
| `/essays` | MyEssays | Yes (Day 109) |
| `/learn` | UnitBrowser | Yes |
| `/learn/lesson/:id` | LessonTeachingView | Yes |
| `/practice/:id` | PracticeView | Yes |
| `/test/:id` | TestView | Yes |
| `/studio` | WritingStudio | Yes (Day 105) |
| `/profile` | Profile | Yes |
| `/certificates` | Certificates | Yes |
| `/teacher` | TeacherDashboard | Yes (role check partial) |

**Services:**

- `frontend/src/services/api.js` -- axios, baseURL `/teach-me-write/api`. Attaches JWT from localStorage; 401 interceptor refreshes on expiry.
- `frontend/src/services/aiService.js` -- fetch to `https://teachmewrite-ai-195673983724.asia-south1.run.app`. Passes user's JWT as `Authorization: Bearer <jwt>`. Calls `POST /feedback`.

**State:**

- `AuthContext.jsx` -- user object, `login()`, `logout()`, `updateProfile()` (mocked). On mount: optimistic cache render from localStorage, then `_fetchCurrentUser()` (Day 106 fix). `isAuthenticated` reads localStorage token presence.

**Config** (`vite.config.js`):

- `base: "/teach-me-write/"` (all URLs must include this prefix)
- `server.proxy` and `preview.proxy`: forwards `/teach-me-write/api` -> `http://127.0.0.1:8000`, strips prefix
- `preview.allowedHosts: [".trycloudflare.com"]` (Day 105 fix `2df70b2`)

**Known frontend quirks:**

- `updateProfile` is a mock (Day 106 finding).
- `localStorage.getItem('user_tier')` was hardcoded to `'BASIC'` before Day 106 -- now fetched from `/me/`.
- Navbar reads `user?.tier` -- `AuthContext` now populates it from `current_tier`.

---

### 1.3 AI-service (FastAPI + Anthropic Claude)

**Role:** The AI feedback pillar. Stateless HTTP service on Cloud Run.
Calls Claude Haiku. Posts feedback back to Django via BackgroundTasks.

**Endpoints:**

| Method | Path | Auth | Purpose |
|--------|------|------|---------|
| POST | `/feedback` | JWT Bearer OR X-API-Key | Generate feedback; fire BackgroundTask |
| GET | `/health` | None | Liveness |
| GET | `/metrics` | Basic auth (METRICS_USER/METRICS_PASS) | Prometheus metrics |

**Middleware stack** (in order):

1. `CORSMiddleware` -- allow origins from `CORS_ALLOWED_ORIGINS` env (default localhost:5173) + `CORS_ORIGIN_REGEX` (default `https://[a-z0-9-]+\.(loca\.lt|trycloudflare\.com)`)
2. `request_context` -- attaches `X-Request-ID` (uuid4.hex), `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`. Rejects payloads > 20000 bytes with 413.

**Auth** (`authenticate_user`): tries JWT bearer first (verifies with `JWT_SECRET_KEY`, must match Django's `SECRET_KEY`), falls back to X-API-Key. Both must be present in env or the service refuses to start.

**Rate limiting:**

- `RATE_LIMIT_PER_MIN` (default 10; Cloud Run sets 200)
- `DAILY_CALL_CEILING` (default 500)
- `DAILY_TOKEN_CEILING` (default 400,000)

**Background task** (`save_progress_task`, Day 107 rewire):

- Sends `X-Internal-Key` header (from `INTERNAL_API_KEY` env)
- Posts `{user_id, session_id, student_text, level, feedback}` to `DJANGO_API_URL`
- **Fail-closed:** refuses to POST if `INTERNAL_API_KEY` unset
- Idempotent: Django uses `get_or_create(session_id=...)` where `session_id` = request's `X-Request-ID`

**Model:** `claude-haiku-4-5-20251001`, max_tokens 1024.

**Prompt** (in `get_feedback`): level-aware instructions (1-7), evidence-based issue detection, toxic-content + PII firewall post-processing, "praise correct writing" rule.

**Known AI-service quirks:**

- `BackgroundTasks` imported twice (cosmetic, line 29 of main.py).
- `fastapi.log` opened in write mode `"w"` in Cell 7 -- loses prior session's log across restarts.
- `DJANGO_API_URL` default is `http://127.0.0.1:1/disabled` (fail-closed by design); Cloud Run currently uses this default until Day 109.

---

### 1.4 CI/CD (GitHub Actions)

**Workflow:** `.github/workflows/deploy.yml`

**Trigger:** `on.push.branches: [main]` + `paths: ['ai-service/**', '.github/workflows/**']` (paths fix Day 108 `0c5305b`). Plus `workflow_dispatch` for manual runs.

**Pipeline:**

1. Checkout
2. Authenticate to GCP via WIF (keyless) -- SA `github-deployer@teachmewrite-prod.iam.gserviceaccount.com`
3. Login to Artifact Registry
4. Build Docker image, push to `asia-south1-docker.pkg.dev/teachmewrite-prod/teachmewrite-ai/teachmewrite-ai:<sha>`
5. Deploy to Cloud Run staging tag (`--no-traffic --tag staging`)
6. Wait for staging health (curl /health, up to 150s)
7. Golden-set gate: `run_gate.py` with 3 runs, 2-of-3 threshold, LLM judge, min-helpfulness 3
8. Promote staging to 100% traffic (only if gate passed)
9. Upload gate_result.json artifact

**Secrets on Cloud Run** (via `--set-secrets`):
- `ANTHROPIC_API_KEY` = `anthropic-api-key:latest`
- `INTERNAL_API_KEY` = `internal-api-key:latest` (committed `9a3a320`, **deploy FAILED -- secret does not exist in Secret Manager as of Day 108 close**)

**Env vars** (via `--set-env-vars`, line 59):
- `METRICS_USER`, `METRICS_PASS`, `TMW_API_KEYS`, `TMW_RATE_LIMIT_PER_MIN=200`
- `JWT_SECRET_KEY=django-insecure-dev-only-change-in-production` (must match Django's SECRET_KEY)
- `DJANGO_API_URL=http://127.0.0.1:1/disabled` (fail-closed; Day 109 changes to Django tunnel URL)

**Known CI/CD quirks:**

- Paths filter originally `['ai-service/**']` -- workflow could not validate its own definition changes. Fixed Day 108 `0c5305b`.
- Per-secret IAM binding required for each new secret (`roles/secretmanager.secretAccessor` on the SA `195673983724-compute@developer.gserviceaccount.com`). Not automatic -- Day 108 finding.
- Hardcoded `TMW_API_KEYS` and `METRICS_PASS` in plaintext `deploy.yml` line 59 -- flagged Day 105, still open (Phase 3 Secret Manager migration).
- Node.js 20 deprecation warning in GitHub Actions (upstream, not our code).

---

## 2. How It Connects

### 2.1 The Three-Pillar Flow (Student submits essay)

A real user action -- student at `/studio` types an essay and clicks
"Get Feedback" -- traverses every layer. This is the reference flow.
[Browser]
|
| 1. GET https://<trycloudflare>.trycloudflare.com/teach-me-write/studio
v
[cloudflared tunnel]
|
v
[vite preview :5173] -- static dist/ served, /api/* proxied
|
| 2. Request arrives at WritingStudio.jsx (already logged in)
| JWT from localStorage sent to FastAPI
v
[Cloud Run: teachmewrite-ai]
|
| 3. POST /feedback {student_text, level}
| Header: Authorization: Bearer <jwt>
| CORS preflight passes (regex matches *.trycloudflare.com)
v
[FastAPI main.py]
|
| 4. authenticate_user() decodes JWT with JWT_SECRET_KEY
| (must match Django's SECRET_KEY -- configured via deploy.yml line 59)
| Rate limit check (200/min on Cloud Run)
v
[Claude Haiku API]
|
| 5. Prompt includes level (1-7), student_text
| Response: JSON with overall_score, issues[], rewrite_suggestion,
| level_appropriate
v
[FastAPI main.py -- continues]
|
| 6. PII / toxicity filter applied to Claude's output
| 7. BackgroundTask queued: save_progress_task(user_id, session_id, ...)
| 8. HTTP 200 returned to browser with feedback JSON
| Response header: X-Request-ID = <32-hex>
v
[Browser]
|
| 9. WritingStudio renders feedback (score, issues, suggestion)

[BackgroundTask fires, concurrent with user viewing feedback]
|
| 10. save_progress_task POSTs to DJANGO_API_URL
| Header: X-Internal-Key: <secret>
| Body: {user_id, session_id, student_text, level, feedback}
v
[Django callback /api/v1/writing/feedback-callback/]
|
| 11. _check_internal_key() verifies X-Internal-Key matches INTERNAL_API_KEY
| If unset: 401 Service not configured (fail-closed)
| If mismatch: 401 Invalid internal key
| 12. Look up User by user_id; if not found: 404
| 13. TierProgress.current_tier_for(user).value -> tier_at_submission
| 14. WritingFeedback.get_or_create(session_id=..., defaults={...})
| If exists: return existing (idempotent, 200 created: false)
| If new: return 201 created: true
v
[DB: lessons_writingfeedback row]

text

**Current production reachability (Day 108 close):**

| Step | Status | Notes |
|------|--------|-------|
| 1-2. Landing + studio | WORKS | Day 105, Day 106 |
| 3. Browser -> Cloud Run | WORKS | CORS regex allows trycloudflare |
| 4. JWT decode on FastAPI | WORKS | `JWT_SECRET_KEY` synced with Django's SECRET_KEY |
| 5. Claude call | WORKS | Haiku; ~3-8s per request |
| 9. Render feedback | WORKS | Verified Day 105, Day 106, Day 107 |
| 10. Background POST to Django | **WORKS (Days 110-113)** | `DJANGO_API_URL` -> `api.teachmewrite.com` (named cloudflared tunnel); live on revision `teachmewrite-ai-00103-ruz` |
| FE. Browser -> Vite -> API | **WORKS end-to-end (Day 115)** | `app.teachmewrite.com` served by `serve -s` rooted at a directory whose structure matches the Vite `base`; API at `api.teachmewrite.com/api`; CORS + CSRF allow `app.teachmewrite.com`; ai-service CORS allowlist set in `deploy.yml`; browser submit -> Cloud Run -> Claude -> callback -> `WritingFeedback` row (Day 115 E2E: score 42, tier BASIC) |
| 10a. `X-Internal-Key` header | **WORKS (Day 109)** | `internal-api-key` in Secret Manager; deploy `ad575f3` green |
| 11-14. Django callback | **WORKS IN PRODUCTION (Day 110)** | 5/5 tests pass locally; reachable via tunnel; row appeared in /essays |

**Persistence status (Day 110 close): WORKING END-TO-END.**

The loop is closed. Browser submit -> Cloud Run -> Claude -> BackgroundTask
-> public Django tunnel -> callback auth -> WritingFeedback row -> visible
in /essays. Verified 2026-11-17 with a real essay (score 42, tier
PROFESSIONAL).

**Day 111: the Django tunnel URL is now stable.** `api.teachmewrite.com`
is a named cloudflared tunnel (UUID `4cdfe145-b46f-4a87-ba1a-52105e5d6fbc`).
DNS is a proxied CNAME to `4cdfe145-...cfargotunnel.com`. Credentials on
Drive at `.secrets/cloudflared/`. `deploy.yml` line 59 was edited once
(commit `83e25e0`) and will not be edited again for URL reasons. The
**origin** behind the tunnel (Colab runserver) is still ephemeral -- see
section 3.2.

### 2.2 Auth flow (independent of /studio)
[Login page] -> POST /teach-me-write/api/auth/token/
(Vite proxy forwards to Django :8000, strips /teach-me-write prefix)
-> simplejwt returns {access, refresh}
-> localStorage.setItem('access_token', ...)
-> AuthContext.login() -> _fetchCurrentUser() -> /api/v1/users/me/
-> /me/ computes current_tier via TierProgress.current_tier_for()
-> AuthContext._cacheUser() stores username + current_tier
-> Navbar reads user?.tier -> shows actual unlocked tier

text

### 2.3 Data flow vs. real-time

There is no WebSocket, no push, no streaming. All interaction is
request/response. The only "async" is the BackgroundTask from FastAPI
to Django, which fires within 1-2 seconds of the HTTP response to the
user. Even that is best-effort: if the POST fails, nothing retries.

**Phase 3 consideration:** if reliability matters, background task
should use a queue (Cloud Tasks or Pub/Sub), not in-process
BackgroundTasks. Not today's concern -- the current design fails closed,
which is honest.

---

## 3. What Is Not Wired

This section is the roadmap. Everything below is genuinely not yet
connected, not "mostly done."

### 3.1 Production persistence

- **Blocker:** `internal-api-key` not created in Secret Manager.
- **Fix (Day 109):** 3 Cloud Shell commands (create secret, add version
  from key, add IAM binding to SA `195673983724-compute@developer.gserviceaccount.com`).
- **Then:** rerun the failed deploy (`rerun-failed-jobs` on run
  `43727450414`).

### 3.2 Cloud Run -> Django reachability

- **Status:** WORKS (Day 110). URL stable (Day 111).
- **Tunnel:** named cloudflared tunnel `teachmewrite-django`, UUID
  `4cdfe145-b46f-4a87-ba1a-52105e5d6fbc`. Hostname `api.teachmewrite.com`
  via proxied CNAME. Credentials on Drive at `.secrets/cloudflared/`.
  Does not rotate across sessions.
- **Verification (2026-11-22):** two specific 401s at the stable hostname --
  `/api/v1/users/me/` unauth -> 401 (DRF message); callback with no
  `X-Internal-Key` -> 401 (`Missing X-Internal-Key header`).
- **Constraint:** the origin (Colab runserver + cloudflared) must be
  running when `deploy.yml` runs its golden-set gate. When the origin is
  down, Cloudflare returns 502 and the gate fails closed. Pre-push probe
  required (`book/day_111.md` section 4, Entry 3).
- **Django-side requirements** (not committed; gitignored `.env`):
  `ALLOWED_HOSTS` must include both `api.teachmewrite.com` (named tunnel)
  and `.trycloudflare.com` (Vite quick tunnel still forwards it);
  `INTERNAL_API_KEY` must match the Secret Manager value.

### 3.3 "My Essays" UI

- **Status:** SHIPPED Day 109 (commit pending Cell 24).
- **Backend:** `GET /api/v1/writing/essays/` (paginated, page_size capped
  at 100). Server-side tenant isolation via `filter(user=request.user)`.
  5 sub-tests PASS (owner sees rows, other user sees zero, anon 401,
  pagination works, page_size cap).
- **Frontend:** `/essays` route (`MyEssays.jsx`, 204 lines), Navbar link.
  Bundle-hash-as-proof: `Sq88cd-i` -> `B8X35t0d` (component) ->
  `Cwqx2DdT` (Navbar).
- **Browser E2E:** `student_css` sees 3 cards (91/82/75, newest first),
  expands one to show issues + rewrite.

### 3.5 Tier-aware AI feedback

- **Current:** `FeedbackRequest` has `student_text` + `level` (1-7). No
  `tier`. A CSS aspirant gets the same level-5 prompt as a Matric student.
- **Designed (Day 106):** add `tier` field; `WritingFeedback.tier_at_submission`
  already captures it.
- **Fix (Phase 3):** prompt reads `tier` to calibrate expectations.
  Requires a `/feedback` schema change + redeploy + quality re-test.

### 3.6 `updateProfile` frontend

- **Current:** `AuthContext.updateProfile()` is a mock, no backend call.
- **Backend ready:** `GET/PUT /api/v1/users/profile/` exists.
- **Fix (Phase 3):** wire the frontend call. Not urgent.

### 3.7 Postgres migration

- **Current:** SQLite at `backend/db.sqlite3`. Fine for local dev, wrong
  for production.
- **Fix (Phase 3, coupled to Django-on-Cloud-Run):** settings.py DB
  switch, data migration script, CI tests against Postgres.

### 3.8 Secret Manager migration (complete)

- **Current:** `JWT_SECRET_KEY`, `TMW_API_KEYS`, `METRICS_PASS` in
  plaintext `deploy.yml` line 59. Ethics rule #8 is not satisfied.
- **Flagged:** Day 105, Day 106, Day 107, Day 108.
- **Fix (Phase 3):** Secret Manager for all three; `deploy.yml` uses
  `--set-secrets` for all. ~30 minutes plus a deploy.
- **Note:** `INTERNAL_API_KEY` is already on `--set-secrets` (Day 108
  `9a3a320`); the three above are not.

### 3.9 Teacher Dashboard, Mastery Report, Certificates

- **Current:** built but not wired to the new API structure. Components
  exist; some call legacy endpoints.
- **Fix (Phase 2 remainder):** audit each dashboard, point at
  `/api/v1/*`, verify with sample data.

### 3.10 Adaptive Learning Flow (practice + test)

- **Current:** backend endpoints exist (`/adaptive/*`). `PracticeView`
  and `TestView` were read on Day 118 and gained explicit zero-questions
  branches. Day 119 ran the flow end-to-end in a browser: questions
  render, answers submit, results display. Completion logic is correct
  -- `AdaptiveLearningEngine.evaluate_test` sets `status = 'COMPLETED'`
  on a passing test and mirrors to `StudentProgress`.
- **Closed (Day 120):** `f3dcf67` expanded the bank from 11 to 44 active questions,
  per-unit 9 / 9 / 10 / 8 / 8, every lesson unit at 8 or more. Type mix:
  MCQ 20, IDENTIFY 13, JUMBLE 6, COMPLETION 5. On an 8-question test at an
  80% threshold, one wrong answer passes at 87.5 and two wrong fail at 75 --
  a mastery margin, which is what the expansion was for. The engine's grading
  and threshold were never the problem; the data was, and data is content work.

- **Closed (Day 121):** `ec32e58` added a 3-attempt retry (400ms/1200ms backoff, 15s
  per-attempt timeout) around the `api.` calls, and `e626cfd` normalized terminal
  punctuation/whitespace in `_check_answer` for JUMBLE/COMPLETION so human answers
  grade correctly. The practice-to-test-to-review flow now reaches `status=COMPLETED`
  on a 100% test with `StudentProgress is_completed=True` and the next unit unlocked.
  The first test POST drops at the QUIC layer intermittently; the retry absorbs the
  drop, and the second attempt reaches Django and evaluates. The underlying
  `ERR_QUIC_PROTOCOL_ERROR.QUIC_NETWORK_IDLE_TIMEOUT` between browser and edge is a
  browser/network property, not a repo fix. See `book/day_121.md` section 4, Entry 3.

- **Open (Day 121):** during the retry's backoff window the user sees `handleApiError`'s
  error message even though a retry is in flight and will likely succeed. A "retrying"
  state ("Connection dropped, retrying...") would be honest about what the client is
  doing. Day 122 fix; the message itself (`cdc7c1b`) already names the layer honestly.

- **Closed (Day 122, partially):** the look-and-feel pass over the login page and
  the practice page is done. 24 buttons across 14 files turned from white-on-saturated
  to dark-on-light (`0d42500`, `a36e1a3`, `778ed0a`, `8b3737e`, `068a4c4`);
  `antialiased` font-smoothing removed from `body`/`code` (`55cef87`) restoring
  Windows ClearType; non-button text layer scanned (387 `text-*` occurrences, no
  pale-on-light bugs; soft-grey meta-text is the intended aesthetic, user-confirmed).
  The dashboard was already "perfect" and was not touched. Page-by-page continues
  in Day 123+ for other pages (essays, studio, certificates, profile, teacher
  dashboard, mastery report) whose buttons were swept but whose **layouts** were
  not reviewed. See `book/day_122.md` section 1.

- **Closed (Day 123):** the adaptive engine now actually adapts (`7b80553`).
  `evaluate_practice` accumulates weak_concepts across passes and removes tags
  answered correctly in the pass; `evaluate_test`'s failed-test branch no longer
  wipes weak_concepts -- it adds the failed test's wrong-answer tags (the failed
  test is the review map); `get_practice_questions` makes weak questions eligible
  even after being answered; `get_test_questions` includes up to half from weak-tag
  questions. 19/19 tests green. Universal per-question review on the practice result
  card (`239cbe4`, `1c9661c`), same green/rose rows as `TestResultCard`.
  The Day 160 outcome statement was re-evaluated: not met (only the BASIC tier has
  curriculum; three tiers empty; teacher/parent personas built-not-wired;
  recommendation engine, tier-aware AI feedback, production infra, user testing not
  started). **Decision: extend to Day 180**, outcome unchanged. The revised
  sequence is in `TRANSITION_PROMPT.md`'s Roadmap section.

- **Closed (Day 124):** the per-concept mastery model (`75948ad`, `37c564b`, `edced92`).
  `StudentLessonProgress.concept_mastery` (JSONField, migration 0005): per tag
  `{correct, total, interval, last_seen}`. `_update_concept_mastery` updates it in
  `evaluate_practice`/`evaluate_test`; a wrong answer sets `interval=0` (due next
  pass), a correct answer sets `min(max(interval*2, 2), 16)`; `get_practice_questions`
  and `get_test_questions` use the due tags (`interval==0`) as the priority -- the
  Day 123 `weak_concepts` gate is replaced by the per-tag due signal. 22/22 tests
  green. `concept_mastery` exposed on `StudentLessonProgressSerializer`.

- **Closed (Day 125):** the per-concept mastery is now visible to the student (`55d25eb`,
  `3011500`). `evaluate_practice`/`evaluate_test` return dicts carry `concept_mastery`;
  `_update_concept_mastery` moved out of the `evaluate_test` else-branch so it runs on
  a passing test too (the Day 124 gap a Day 125 test caught); the amber "Review these
  concepts" block renders on both result cards above the Question Review -- the due
  tags (`interval == 0`) as pills with `correct/total`. 24/24 tests green. Stale-server
  lesson: the `--noreload` Django `runserver` must be restarted after a backend commit
  before the browser sees the change.

- **Closed (Day 126):** the INTERMEDIATE tier is seeded (`deae671`) -- 5 lessons
  (Compound Sentences, Complex Sentences, Adjective Clauses, Adverb Clauses,
  Conditional Sentences), 5 lesson units, 40 questions (8 per unit),
  `seed_intermediate_data.py`. The DB now has **84 questions, 10 lesson units, 2 tiers**
  (BASIC 44 + INTERMEDIATE 40). The per-tier seed convention: `seed_learning_data.py`
  (BASIC) + `seed_intermediate_data.py` (INTERMEDIATE); the bootstrap 0.6b is a glob
  over `seed_*_data.py` (silent on success; the post-check is the distribution probe).

- **Closed (Day 127):** the ADVANCED tier is seeded (`03c74ee`) -- 5 lessons (Passive
  Voice, Reported Speech, Relative Clauses with Prepositions, Inversion, Advanced
  Punctuation), 5 lesson units, 40 questions (8 per unit), `seed_advanced_data.py`.
  The DB now has **124 questions, 15 lesson units, 3 tiers** (BASIC 44 + INTERMEDIATE 40
  + ADVANCED 40). Two ADVANCED lessons carry the variation notes in their teaching
  content (the formal-vs-stranded relative clause; the semicolon-vs-comma before a
  coordinating conjunction). The one-defensible-answer rule added to `RULES.md`
  (convention 19: one defensible answer; variants taught not tested). The spiral
  writing curriculum need recorded -- every tier teaches the whole writing arc
  (sentences -> paragraphs -> essays -> summaries/precis -> letters -> stories ->
  genre writing) at its own level, with a tier-specific/task-specific rubric grid;
  the Day 180+ review's core (new writing task types, rubric-based AI grading,
  rubric-dimension mastery, writing teaching content, the feedback integration).

- **Open (Day 127):** the PROFESSIONAL (CSS) tier (Day 128/129) -- the last rung of
  the tier ladder. The spiral writing curriculum (Day 180+ review's core). The full
  spaced-repetition countdown; the retrying-UX polish; the `TRANSITION_PROMPT.md`
  mojibake cleanup.
- **Open (Day 126):** the ADVANCED tier (`seed_advanced_data.py`, Day 127) and the
  PROFESSIONAL tier (Day 129) -- the tier ladder's remaining two rungs. **Curriculum
  robustness / inclusivity** (Day 180+ review): the curriculum-depth gaps recorded in
  `book/day_126.md` section 5.3 -- syntax-only tiers, no exam-format practice, no
  Urdu-medium scaffolding, no inclusive/representative examples, no tier-calibrated
  difficulty, no spaced-repetition countdown, the Day 180 remaining blocks.
- **Open (Day 125):** the tier ladder content (Day 126 first) -- only BASIC has
  curriculum; Intermediate, Advanced, Professional empty. Days 126-130 of the Day 180
  plan. Also open: the full spaced-repetition countdown; the retrying-UX polish; the
  `TRANSITION_PROMPT.md` mojibake cleanup.
- **Open (Day 124):** the `evaluate_practice` / `evaluate_test` responses do not yet
  carry `concept_mastery` (the progress API does, via the serializer). Day 125: add
  `'concept_mastery'` to the two return dicts, then the review-these-concepts display
  on the result cards (per-tag mastery: e.g. "grammar (1/3), verb (0/2)").
- **Open (Day 123):** per-concept mastery model + spaced repetition (Day 124 --
  the natural next step of the engine work); the tier ladder content (Intermediate,
  Advanced, Professional -- Days 125-130); the retrying-UX polish; the
  `TRANSITION_PROMPT.md` mojibake cleanup (two lines with `\u00e2\u20ac\u201d`
  where an em-dash should be).
- **Closed (Day 121):** `cdc7c1b` broadened the no-response message to "The request did
  not reach the server -- check the devtools console for a network error (CORS, QUIC, or
  connection refused)." and appended " Retried 3 times." when the retry exhausted. Day
  120 had proven the old "CORS error" wording misleading: the CORS preflight returns 200
  with correct headers while the request dies at the connection layer.

## Verification state (day-by-day)

| Day | What proved | Where |
|-----|-------------|-------|
| 105 | E2E browser flow: Django login -> /studio -> Cloud Run -> feedback rendered | `book/day_105.md` section 1 |
| 106 | Tier linkage: /me/ returns current_tier; Navbar shows actual tier | `book/day_106.md` section 1 |
| 107 | Pillar 3 E2E local: /feedback -> BackgroundTask -> Django row | `book/day_107.md` section 1 |
| 108 | Deploy pipeline: built image, diagnosed IAM. Not yet completed. | `book/day_108.md` section 1 |
| 110 | Pillars 1+2+3 E2E in production via ephemeral trycloudflare tunnel | `book/day_110.md` section 1 |
| 111 | Stable URL: named tunnel `api.teachmewrite.com`, two 401s at the public host | `book/day_111.md` section 1 |
| 113 | Deploy `83e25e0` shipped green (gate 20/20, revision `00103-ruz`, run `45877905216`) after three independent fixes: Secret Manager key, GitHub Actions secret, prompt rule-3 disambiguation | `book/day_113.md` section 1 |
| 115 | Frontend on the named tunnel at `app.teachmewrite.com`; login fixed end-to-end (axios base, /api prefix, CORS, CSRF, seed users); persistence loop proven on the stable tunnel (callback 201, `WritingFeedback` row score 42 BASIC) | `book/day_115.md` section 1 |
| 116 | Login errors visible and persistent; axios interceptor skips refresh-and-redirect for /auth/token/; dashboard fallback copy no longer claims completion on a fresh account; append-mode rule recorded in resume pattern (was a Colab cell, not repo code) | `book/day_116.md` section 1 |
| 117 | Tier ladder closed end-to-end: `TierProgress.update_progress` flips `is_unlocked` on the next tier on completion (Day 106 finding 1). Committed regression test, both cases passing. Two pre-existing test failures in the same module recorded as Day 118 work | `book/day_117.md` section 1 |
| 118 | Two pre-existing IntegrityError test failures closed (signal-created rows); `manage.py test lessons` 16/16. PracticeView and TestView gained zero-questions branches; dashboard gained a start-first-lesson banner at completedLessons === 0 | `book/day_118.md` section 1 |
| 119 | Practice-to-mastery flow runs end-to-end in a browser: renders, accepts, submits; completion logic correct (engine sets COMPLETED on a passing test). Question bank 2-3 per lesson vs 80% threshold -- the gap is data, not code. Chrome network resets every api. request; Edge works | `book/day_119.md` section 1 |
| 120 | Question bank expanded 11 -> 44 (`f3dcf67`), per-unit 9 / 9 / 10 / 8 / 8;
  the practice-to-test flow proven on a fresh VM (practice write present: `status=TEST`,
  `practice_best_score=80`); the test-submit POST times out at the browser-to-edge
  connection layer with no server log entry, under both QUIC and HTTP/2, not fixed.
  `handleApiError`'s "CORS error" message confirmed misleading (the CORS preflight
  returns 200 with correct headers). | `book/day_120.md` section 1 |
| 121 | Adaptive E2E closed on evidence: `Punctuation Basics` `status=COMPLETED`, `test_last_score=100%`, `StudentProgress is_completed=True`, unit 4 `NOT_STARTED`. Retry (`ec32e58`) absorbs the QUIC drop on the test POST; `_check_answer` (`e626cfd`) normalizes JUMBLE/COMPLETION; review card (`1041ec2`) renders correct/incorrect with explanations; Task B (`cdc7c1b`) fixes the misleading message; Task D (`12620d9`) aligns COMPLETED to "Completed"; CSS `@import` bug fixed (`70b2bd3`) and build stderr now clean. | `book/day_121.md` section 1 |
| 122 | Look-and-feel pass: 24 buttons in 14 files white-on-saturated -> dark-on-light (`0d42500`, `a36e1a3`, `778ed0a`, `8b3737e`, `068a4c4`); `antialiased` font-smoothing removed from `body`/`code` (`55cef87`), Windows ClearType restored; non-button text scanned (387 text-* occurrences, no pale-on-light bugs; soft-grey meta-text is intended); the "retrying" UX probed and deferred (retry is silent during backoff; terminal message after 3 attempts). | `book/day_122.md` section 1 |
| 123 | Adaptive engine fixed (`7b80553`): weak_concepts preserved/accumulated across a failed test, weak questions eligible in practice, test includes up to half from weak tags; 19/19 tests green. Universal per-question review on the practice result card (`239cbe4`, `1c9661c`). Re-evaluation: Day 160 outcome not met, extend to Day 180 (outcome unchanged; revised sequence in TRANSITION_PROMPT Roadmap). | `book/day_123.md` section 1 |
| 124 | Per-concept mastery model (`75948ad`, `37c564b`, `edced92`): `concept_mastery` JSONField (per tag correct/total/interval/last_seen, migration 0005); `_update_concept_mastery` in the engine (wrong -> interval 0, correct -> min(max(interval*2,2),16)); due-tag priority in `get_practice_questions`/`get_test_questions`; 22/22 tests green; `concept_mastery` on `StudentLessonProgressSerializer`. The review-these-concepts display is Day 125. | `book/day_124.md` section 1 |
| 125 | Review-these-concepts display (`55d25eb`, `3011500`): `evaluate_practice`/`evaluate_test` responses carry `concept_mastery`; `_update_concept_mastery` runs on the test pass branch too; the amber block on both result cards shows the due tags (`interval == 0`) with `correct/total`; 24/24 tests green. Stale-server lesson: the `--noreload` `runserver` must be restarted after a backend commit. The tier ladder content is Day 126 first. | `book/day_125.md` section 1 |
| 126 | INTERMEDIATE tier seeded (`deae671`): `seed_intermediate_data.py` -- 5 lessons, 5 lesson units, 40 questions (8 per unit). DB: 84 questions, 10 lesson units, 2 tiers (BASIC 44 + INTERMEDIATE 40). Per-tier seed convention + 0.6b glob. Curriculum gaps recorded (`book/day_126.md` section 5.3, A1-A8 + B9-B12); curriculum-robustness review is a Day 180+ item. ADVANCED tier is Day 127. | `book/day_126.md` section 1 |
| 127 | ADVANCED tier seeded (`03c74ee`): `seed_advanced_data.py` -- 5 lessons, 5 lesson units, 40 questions (8 per unit). DB: 124 questions, 15 lesson units, 3 tiers (BASIC 44 + INTERMEDIATE 40 + ADVANCED 40). Two lessons carry the variation notes (relative clause; semicolon). One-defensible-answer rule added to `RULES.md` (convention 19). Spiral writing curriculum need recorded (Day 180+ review's core). PROFESSIONAL tier is Day 128/129. | `book/day_127.md` section 1 |

**The pattern:** each day proves one layer more than the last. Day 105's
"E2E" was Pillars 1+2. Day 107's "E2E" was Pillars 1+2+3, locally. Day
109's target: Pillars 1+2+3 in production.

---

*End of ARCHITECTURE.md*
