# TeachMeWrite

> **S2 (Day 128):** The governing specification is `docs/MASTER_SPEC.md`
> v3.0 (the R1 target); the vision is `docs/BLUEPRINT_v2.md` v2.0; the gap
> analysis is `docs/R1_GAP_ANALYSIS.md`. This README describes the prototype
> as built; the Specification describes what M1–M8 must build.

A Mastery-Based Learning Management System (LMS) for Pakistani students --
Matric through CSS/Competitive exams. Three-pillar architecture: Theory,
Practice, AI Feedback. Four tiers (Basic / Intermediate / Advanced /
Professional). Multi-tenant (Students / Teachers / Parents / Institute Admins).

Built by an educator with 25+ years of English teaching experience, as a
150-day engineering capstone: build a competitive AI product, document the
journey daily, prepare for an AI Engineering role.

---

- **Look and feel (partially done, page-by-page continues).** Day 122 swept 24
  buttons in 14 files from white-on-saturated to dark-on-light, removed the
  `antialiased` font-smoothing from `index.css` (restoring Windows ClearType),
  and scanned the non-button text layer (387 `text-*` occurrences, no
  pale-on-light bugs; soft-grey meta-text is the intended aesthetic). The login
  page and practice page are done; the dashboard was already "perfect" and was
  not touched. Other pages (essays, studio, certificates, profile, teacher
  dashboard, mastery report) had their buttons swept but their **layouts** were
  not reviewed -- Day 123+ page-by-page as the user directs. The "retrying" UX was probed -- the Day 121 retry is silent during the backoff, and the terminal message appears only after 3 attempts exhaust -- and deferred to Day 123+ as a polish item (a transient "retrying..." banner via a small event emitter in api.js + a shared listener, not 18 component edits). See
  `book/day_122.md` section 1.

- **Tier ladder content (open).** Only the BASIC tier has curriculum (5 units, 44 questions). Intermediate, Advanced, and Professional tiers are empty. Days 125-130 of the revised plan: lessons + 8+ questions per unit, same pattern as BASIC.

- **Tier ladder content (3 of 4; PROFESSIONAL is Day 128/129).** BASIC (44 questions),
  INTERMEDIATE (40 questions), and ADVANCED (40 questions) are seeded; PROFESSIONAL
  is the last rung (`seed_professional_data.py`). The per-tier seed files
  (`seed_learning_data.py`, `seed_intermediate_data.py`, `seed_advanced_data.py`,
  then `seed_professional_data.py`).
- **Curriculum robustness / inclusivity (open; Day 180+ review).** The curriculum has
  known depth and inclusivity gaps, recorded in `book/day_126.md` section 5.3:
  syntax-only tiers (no vocabulary, composition, reading, listening/speaking); no
  exam-format practice (Matric/FSc objective/summary/letter/application/translation);
  no Urdu-medium scaffolding; no inclusive/representative examples; no tier-calibrated
  difficulty; the tier ladder incomplete; no spaced-repetition countdown. A curriculum
  review is a Day 180+ item (after the four tiers, the personas, the infra, the user
  testing).
- **Personas, recommendation, tier-aware feedback, production infra, user testing (open, Days 131-155 of the revised plan).** TeacherDashboard and ParentDashboard built-not-wired; no recommendation engine; AI-service does not receive the tier; SQLite local, Secret Manager partial, no monitoring; no user testing started.

- **Spiral writing curriculum (open; Day 180+ review's core).** The Pakistani education system's writing curriculum is spiral: every tier teaches the whole writing arc (sentences -> paragraphs -> essays -> summaries/precis -> letters -> stories -> genre writing) at its own level, with a tier-specific/task-specific rubric grid. The current 15 grammar units are the sentence-level foundation. The Day 180+ review's core: the writing arc at every tier, the rubric grid, the new writing task types, rubric-based AI grading, rubric-dimension mastery tracking, writing teaching content, the feedback integration. Recorded in `book/day_127.md` section 2.

- **The "retrying" UX (open, deferred).** The Day 121 retry is silent during the 400ms/1200ms backoff; the terminal message appears only after 3 attempts exhaust. A transient "retrying..." banner is a polish item.

- **TRANSITION_PROMPT.md mojibake (open).** Two lines (the Live Cloud Run line and the Day 123 task line) contain `â€”` where an em-dash (`—`) should be -- a UTF-8 double-encoding artifact. A small Day 124 cleanup: find the `â€”` occurrences, replace with `—`, one commit.

## Status (as of Day 127, 2026-12-20)

**Question bank:** 44 active questions across 5 lesson units, per-unit 9 / 9 / 10 / 8 / 8 (Day 120 `f3dcf67`). Every lesson unit has 8 or more, so an 8-question test at the 80% threshold has a mastery margin: one wrong answer passes at 87.5, two wrong fail at 75.

**Adaptive E2E proven end-to-end (Day 121).** `Punctuation Basics` reached `status=COMPLETED` on a 100% test with `StudentProgress is_completed=True`; the next unit unlocked. The practice-to-test-to-review flow runs on a fresh VM, and the per-question review card shows correct/incorrect answers with explanations. The `handleApiError` no-response message now names the layer instead of asserting CORS (`cdc7c1b`).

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

**Day 121 fixes shipped:** the retry on network errors (`ec32e58`), the `_check_answer` terminal-punctuation/whitespace normalization for JUMBLE/COMPLETION (`e626cfd`), the `handleApiError` no-response message broadening (`cdc7c1b`, Task B), the per-question review card on the test result (`1041ec2`), the `COMPLETED` label alignment to "Completed" (`12620d9`, Task D), and the CSS `@import` fix (`70b2bd3`).

**Adaptive engine fixed + universal review (Day 123):** the engine now preserves and accumulates weak_concepts across a failed test, makes weak questions eligible in practice, and includes up to half from weak-tag questions in the test (`7b80553`, 19/19 tests green); the per-question review renders on the practice result card as well as the test result card (`239cbe4`, `1c9661c`).

**Per-concept mastery model (Day 124):** `StudentLessonProgress.concept_mastery` (JSONField, migration 0005) -- per tag `{correct, total, interval, last_seen}`; `_update_concept_mastery` updates it in `evaluate_practice`/`evaluate_test`; wrong -> `interval=0` (due), correct -> `min(max(interval*2,2),16)`; `get_practice_questions`/`get_test_questions` use the due tags (`interval==0`) as the priority; 22/22 tests green; `concept_mastery` exposed on `StudentLessonProgressSerializer`. The review-these-concepts display is Day 125.

**Review-these-concepts display (Day 125):** the `evaluate_practice` / `evaluate_test` responses carry `concept_mastery` (`55d25eb`), and the amber "Review these concepts" block renders on both result cards above the Question Review -- the due tags (`interval == 0`) as pills with `correct/total` (`3011500`). 24/24 tests green. The `--noreload` Django `runserver` must be restarted after a backend commit for the browser to see the change (the stale-server lesson).

**INTERMEDIATE tier seeded (Day 126):** `seed_intermediate_data.py` -- 5 lessons (Compound Sentences, Complex Sentences, Adjective Clauses, Adverb Clauses, Conditional Sentences), 5 lesson units, 40 questions (8 per unit). The DB now has **84 questions, 10 lesson units, 2 tiers** (BASIC 44 + INTERMEDIATE 40). The per-tier seed convention (`seed_learning_data.py` + `seed_intermediate_data.py`); the bootstrap 0.6b is a glob over `seed_*_data.py`.

**ADVANCED tier seeded (Day 127):** `seed_advanced_data.py` -- 5 lessons (Passive Voice, Reported Speech, Relative Clauses with Prepositions, Inversion, Advanced Punctuation), 5 lesson units, 40 questions (8 per unit). The DB now has **124 questions, 15 lesson units, 3 tiers** (BASIC 44 + INTERMEDIATE 40 + ADVANCED 40). Two ADVANCED lessons carry the variation notes in their teaching content; the one-defensible-answer rule added to `RULES.md` (convention 19); the spiral writing curriculum need recorded for the Day 180+ review.

**Re-evaluation (Day 123): Day 160 -> Day 180.** The outcome statement is unchanged; the date moves. Only the BASIC tier has curriculum; three tiers are empty; the teacher/parent personas are built-not-wired; the recommendation engine, tier-aware AI feedback, production infra, and user testing are not started. The revised sequence is in `TRANSITION_PROMPT.md`'s Roadmap section.

**Look-and-feel pass (Day 122):** 24 buttons in 14 files turned from white-on-saturated to dark-on-light (`0d42500`, `a36e1a3`, `778ed0a`, `8b3737e`, `068a4c4`); `antialiased` font-smoothing removed from `body`/`code` (`55cef87`); non-button text scanned and confirmed fine.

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

## Known issues (open as of Day 127)

- **Test-submit POST still drops at the QUIC layer intermittently, but the retry absorbs it.
  (open, mitigated).** `ec32e58` added a 3-attempt retry with 400ms/1200ms backoff around
  the `api.` calls and a 15s per-attempt timeout. The test flow now reaches `COMPLETED`
  on a passing score even when the first attempt drops; the underlying
  `ERR_QUIC_PROTOCOL_ERROR.QUIC_NETWORK_IDLE_TIMEOUT` between browser and edge is a
  browser/network property, not fixable in the repo. During the retry's backoff window
  the user still sees an error message before the retry succeeds -- the "retrying" UX
  is Day 122. See `book/day_121.md` section 4, Entry 3.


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
