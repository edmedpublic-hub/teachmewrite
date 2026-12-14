# TeachMeWrite -- Session Transition Prompt

**Last updated:** Day 122 close (2026-12-14)
**Read this first.** Then open `ARCHITECTURE.md` for depth and the latest
`book/day_NNN.md` for narrative state. `README.md` is the front door.

---

## Identity

TeachMeWrite is a Mastery-Based Learning Management System for Pakistani
students (Matric through CSS/Competitive exams). Built by Muhammad Afzal,
AI/ML engineer with 25+ years of English teaching. Day 110 of a 160-day
engineering capstone: build a competitive AI product, document daily,
prepare for an AI Engineering role.

Three-pillar architecture: Theory, Practice, AI Feedback. Four tiers
(Basic/Intermediate/Advanced/Professional). Multi-tenant (Student/Teacher/
Parent/Institute Admin).

Three services:
- **Backend:** Django 5.2 + DRF, SQLite (local only), port 8000
- **Frontend:** React 19 + Vite + Tailwind, port 5173, base `/teach-me-write/`
- **AI-service:** FastAPI on GCP Cloud Run `asia-south1`, calls Claude Haiku

### Runtime topology

Two tunnels expose the local services for the day's work. One is named
and stable (Django); the other is still a quick tunnel (Vite).

- **Named** tunnel `teachmewrite-django` (UUID `4cdfe145-b46f-4a87-ba1a-
  52105e5d6fbc`) -> :8000 (Django backend). Stable hostname
  `api.teachmewrite.com` via proxied CNAME -> `4cdfe145-...cfargotunnel.com`.
  `DJANGO_API_URL` in `deploy.yml` points at `https://api.teachmewrite.com/
  api/v1/writing/feedback-callback/` (Day 111, commit `83e25e0`).
  Credentials on Drive at `.secrets/cloudflared/`. Does not rotate across
  sessions.
- **Quick** Vite tunnel -> :5173 (serves built frontend via vite preview).
  Browser entry. Still ephemeral; a new URL each session. Not yet named.


---

## Current state (Day 122 close)

- **Pillar 1 (Auth):** WORKING. Django JWT; Navbar shows actual unlocked tier.
- **Pillar 2 (AI Feedback):** WORKING. /studio -> Cloud Run -> Claude -> render.
- **Pillar 3 (Persistence):** WORKING END-TO-END IN PRODUCTION (Day 110).
  - Browser submit -> Cloud Run -> Claude -> BackgroundTask
  - -> public Django tunnel -> callback auth -> WritingFeedback row
  - -> row appears in /essays for the submitting user
  - Browser-verified 2026-11-17: score 42, tier PROFESSIONAL, visible
    - **Day 111: Django tunnel is named and stable.** `api.teachmewrite.com`.
    Per-session `deploy.yml` edit retired. Commit `83e25e0`.
- **"My Essays" UI:** SHIPPED Day 109. /essays route, Navbar link, paginated.
- **Question bank:** 44 active questions (Day 120 `f3dcf67`), per-unit 9 / 9 / 10 / 8 / 8; every lesson unit has 8 or more, so an 8-question test at an 80% threshold has a mastery margin (one wrong passes at 87.5, two wrong fails at 75).
- **Adaptive E2E proven end-to-end (Day 121).** `Punctuation Basics` reached `status=COMPLETED` on a 100% test with `StudentProgress is_completed=True`; unit 4 unlocked to `NOT_STARTED`. The test-submit POST drops at the QUIC layer intermittently; the retry in `api.js` (`ec32e58`, 3 attempts, 400/1200ms) absorbs the drop, and `_check_answer` (`e626cfd`) normalizes terminal punctuation/whitespace for JUMBLE/COMPLETION so human answers grade correctly.
- **Look-and-feel pass (Day 122).** 24 buttons in 14 files turned from white-on-saturated to dark-on-light (`0d42500`, `a36e1a3`, `778ed0a`, `8b3737e`, `068a4c4`); `antialiased` font-smoothing removed from `body`/`code` (`55cef87`) restoring Windows ClearType; non-button text scanned (387 `text-*` occurrences, no pale-on-light bugs; soft-grey meta-text is the intended aesthetic, user-confirmed). The "retrying" UX was probed and deferred (the retry is silent during backoff; a terminal message appears only after 3 attempts).
- **Day 122 commits on `origin/main`:** `0d42500`, `a36e1a3`, `55cef87`, `778ed0a`, `8b3737e`, `068a4c4`.
- **Day 121 commits on `origin/main`:** `ec32e58` (retry), `cdc7c1b` (Task B message), `e626cfd` (`_check_answer`), `1041ec2` (review card), `12620d9` (Task D label), `70b2bd3` (CSS `@import` fix).
- **Live Cloud Run:** `1d9a2e1` (Day 113) — revision `teachmewrite-ai-00103-ruz`
  at 100% traffic. Gate 20/20, run `45877905216`. `83e25e0` shipped Days
  111-113 after three independent fixes: Secret Manager key, GitHub Actions
  secret, and prompt rule-3 disambiguation for case `g13`.
- **GitHub main:** HEAD = Day 110 close commit (run `git log --oneline -1`)
- **Book chapters:** `book/day_100.md` .. `book/day_119.md` (latest; day_112.md is folded into day_113.md)

**Resume gotchas (Days 110-111 findings):**

1. Gitignored `backend/.env` does not arrive in a fresh clone. Before any
   cell tests a reachable callback, write `.env` from the Drive backup:

    /content/drive/MyDrive/teachmewrite-ai/.secrets/internal_api_key

and set `ALLOWED_HOSTS=localhost,127.0.0.1,.trycloudflare.com,
api.teachmewrite.com` + `INTERNAL_API_KEY=<value>`.

2. **Colab Secrets are not `os.environ`.** Use `google.colab.userdata.get`
   and export to `os.environ` in a shim cell before any subprocess that
   expects the variable. `book/day_111.md` section 4, Entry 1.

3. **Pre-push probe.** Before any push that triggers `deploy.yml`,
   `api.teachmewrite.com` must answer 401 on `/api/v1/users/me/` and 401
   on `/api/v1/writing/feedback-callback/` (no `X-Internal-Key`). The
   golden-set gate calls ai-service synchronously and fails closed when
   the origin is down. `book/day_111.md` section 4, Entry 3.

---

## Day 123 opening task

**Primary: whatever the user finds unrefined next — page by page.** The look-and-feel pass on Day 122 covered the login page, the practice page, and the app-wide button inventory. The dashboard was already "perfect" and was not touched. Other pages (essays, studio, certificates, profile, teacher dashboard, mastery report) had their buttons swept but their **layouts** were not reviewed. If the user finds them unrefined, the approach is one page per turn: observe, probe, fix.

1. **Bootstrap.** Cell 1, Cell 0.6, Cell 0.6b, Cell 0.7-full, `CELL S` (session snapshot before each browser turn).
2. **Page-by-page look-and-feel** as the user directs — start with whichever page they find unrefined. For each page: open it, observe, probe the component with `repr()` to see the exact class strings, fix, build, commit, push, serve-restart, re-observe.
3. **"Retrying" UX (polish, not a bug).** The Day 121 retry (`ec32e58`) is silent during the 400ms/1200ms backoff; the terminal message appears only after 3 attempts exhaust. If the ~2s processing window (button shows "Processing..." while retrying) is perceived as a hang after the current fix is in the bundle, the fix is a transient "retrying..." banner via a small event emitter in `api.js` + a shared listener — not 18 component edits. Day 123+ candidate, not urgent.
4. **Scanner improvement (Day 123+ candidate).** The non-button text scan's same-line `bg-*` heuristic produced 18 false positives (all white-on-gradient hero cards, where the bg is on the parent div). A future scan should walk ancestors for `bg-*` before flagging.
5. **`RULES.md` build-stderr rule (candidate).** The Day 121 CSS `@import` bug had produced build stderr warnings for a day that were ignored because the build exited 0. If the Day 122 close earns it: "a build that exits 0 with stderr warnings is checked, not ignored."

---
---
---
---

## Resume pattern (fresh Colab session)

Open today's notebook from Drive (`day_108.ipynb`), then run Cells 1-14
of Day 108's plan. Each cell is one concern.

| Cell | Purpose |
|------|---------|
| 1 | Environment sanity (Python 3.13, Node 22, GITHUB_TOKEN, ANTHROPIC_API_KEY) |
| 2 | Drive mount with stale-state cleanup |
| 3 | Clone repo, verify required commits in ancestry + content markers |
| 4 | pip install backend + ai-service |
| 5 | Django up on :8000 (`--noreload`) |
| 6 | migrate |
| 7a | seed learning data |
| 7b | create 4 demo users |
| 7c | apply tier policy |
| 8 | npm install frontend |
| 9 | npm build (dist/) |
| 10 | vite preview :5173 |
| 11 | cloudflared tunnel + DNS backoff |
| 12 | verify live Cloud Run allows this trycloudflare host |

**Note on the ai-service log (Day 107 defect, Day 116 closure):** when\nstarting uvicorn locally, open the log with `>>` (append), not `>`\n(truncate). The Day 107 defect was a `>` redirect in the startup cell, not\na `open(..., "w")` in `main.py` -- the repo has no such line, confirmed\nby grep on Day 116. If a future session writes a startup cell, use:\n`nohup uvicorn main:app --host 0.0.0.0 --port 8080 >> /tmp/fastapi.log 2>&1 &`\n

Credentials: `student_basic/intermediate/advanced/css`, password
`testpass123` for all four.

---

## Working conventions and prohibitions

All working conventions, the "What not to do" list, the session
bootstrap, and the pre-push probe requirements live in `RULES.md`.
Read `RULES.md` before the first cell of any session. This file does
not duplicate them.

## Roadmap to Day 160

**Outcome by Day 160:** TeachMeWrite ships as a Mastery-Based LMS where:

- A student writes, gets tier-calibrated feedback, sees their own
  progression over time, and receives a next-step recommendation --
  for any of the 4 tiers.
- A teacher sees their students' progression and can assign targeted
  practice.
- A parent sees a read-only view of their child's progress and recent
  submissions.
- The product runs on production infrastructure (Postgres, Secret Manager,
  named URL) with monitoring and incident response.

If we are not there by Day 160, the date moves; the outcome does not.

**Planning discipline:** 160 calendar days, approximately 15 percent
discovery buffer (Days 108 and 110 were each a full day lost to
infrastructure surprises; assume the rate continues). User testing is a
parallel track, not a phase task -- sourcing testers starts Day 111.

### Phase 2 (Days 111-124, 14 days) -- product feels whole for all personas

- 111: sustainable Django URL (named tunnel or Cloud Run)
- 112: progression visibility -- score trend over time on /essays
- 113: tier-aware /feedback -- tier in schema, prompt calibrates by tier
- 114: recommendation engine v1 -- areas to improve from aggregated issues
- 115: update_progress() auto-unlock + permanent resume .env cell
- 116-117: basic UX polish -- loading, error, empty states
- 118-119: parent view v1 + multi-tenant permissions
- 120-121: adaptive Learning E2E (practice to test to mastery)
- 122: multi-tenant isolation tests
- 123-124: real user testing round 1 (5 students) -- iterate on feedback

### Phase 3 (Days 125-138, 14 days) -- deepen, then widen

- 125-126: long-term memory (revive Day 93 student_notes.json)
- 127-128: RAG for curriculum -- feedback grounded in curriculum content
- 129: individual student model -- tracks struggles, pace, examples that click
- 130: prompt quality pass + eval loop for tier-aware feedback
- 131-132: Teacher Dashboard v1
- 133: Urdu STT (essay dictation)
- 134: GCP TTS (feedback read-aloud)
- 135-136: real user testing round 2 (students + teacher + parent)
- 137: iterate on test feedback
- 138: Phase 3 retrospective

### Phase 4 (Days 139-150, 12 days) -- eval at scale + fine-tune properly

- 139-140: synthetic data generation (4 tiers, 5 levels, error classes)
- 141-142: A/B testing framework for prompt variants
- 143-144: Redis caching (feedback dedupe, tier resolution)
- 145-147: QLoRA fine-tune properly (data prep, training, eval, deploy)
- 148: latency + cost analysis
- 149: load test + scale plan
- 150: Phase 4 retrospective

### Phase 5 (Days 151-160, 10 days) -- launch readiness

- 151: Postgres migration
- 152: Secret Manager complete
- 153: privacy policy + terms of service
- 154: support channel + monitoring dashboard
- 155: rollback plan + runbook
- 156-157: dry-run launch (10 users) -- iterate
- 158: book compilation (Days 100-160)
- 159: resume overhaul + mock interviews
- 160: LAUNCH

### Known risks at 160 days

- User testing rounds slip: 123-124 and 135-136 become iteration days.
- QLoRA underperforms on golden set: 145-147 consumed without shipping a model.
- Parent view requires data model changes: UserProfile.linked_students already
  exists, likely sufficient.
- Postgres migration surfaces latent SQLite assumptions: 151 slips into 152-153.
- Discovery days exceed 15 percent buffer: Phase 5 compresses.

### If 160 also slips -- what to cut, in order

1. Urdu STT/TTS (Days 133-134) -- accessibility, not core learning
2. QLoRA fine-tune (145-147) -- cost optimization, not capability
3. Dry-run launch (156-157) -- risky cut, survivable with careful monitoring

**Not cut:** user testing, parent view, individual student model, launch
readiness (privacy, support, rollback). Those four make the product real
versus built.

### How this changes day-level work

Each day is measured against the outcome statement, not against the day's
task. If a day is complete but does not move toward the outcome, that day
is re-scoped. Days 108 and 110 were infrastructure days -- honest, necessary,
but not outcome days. Expect approximately 20 percent of remaining days to
be infrastructure, not feature.

---

## Reference documents

| File | When to open |
|------|--------------|
| `README.md` | First time on the project; what it is, quick start |
| `ARCHITECTURE.md` | Deep system map: every module, endpoint, model, gap |
| `book/day_NNN.md` | Latest state with debugging context -- most current |
| `backend/API_ENDPOINTS.md` | API reference |
| `ai-service/docs/runbook.md` | Incident response |

**When in doubt, read the latest book chapter.** It is the source of
truth for what works, what is pending, and why.
