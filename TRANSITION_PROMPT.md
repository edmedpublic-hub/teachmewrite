# TeachMeWrite -- Session Transition Prompt

**Last updated:** Day 127 close (2026-12-20)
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

## Current state (Day 127 close)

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
- **Adaptive engine fixed (Day 123).** `7b80553`: weak_concepts preserved across a failed test (the failed test's wrong tags are added, not wiped), weak questions eligible in practice even after being answered, the test includes up to half from weak-tag questions; 19/19 tests green. Universal per-question review on the practice result card (`239cbe4`, `1c9661c`).
- **Per-concept mastery model (Day 124).** `StudentLessonProgress.concept_mastery` (JSONField, migration 0005): per tag `{correct, total, interval, last_seen}`. `_update_concept_mastery` updates it in `evaluate_practice`/`evaluate_test`; wrong -> `interval=0` (due), correct -> `min(max(interval*2,2),16)`; `get_practice_questions`/`get_test_questions` use the due tags (`interval==0`) as the priority. 22/22 tests green. `concept_mastery` exposed on `StudentLessonProgressSerializer`. The review-these-concepts display is Day 125 (needs `concept_mastery` in the `evaluate_*` responses first).
- **Review-these-concepts display (Day 125).** `55d25eb`: `evaluate_practice`/`evaluate_test` responses carry `concept_mastery`; `_update_concept_mastery` moved out of the `evaluate_test` else-branch (runs on pass too); 24/24 tests green. `3011500`: the amber "Review these concepts" block on both result cards above the Question Review -- due tags (`interval == 0`) as pills with `correct/total`. Stale-server lesson: the `--noreload` Django `runserver` must be restarted after a backend commit.
- **INTERMEDIATE tier seeded (Day 126).** `deae671`: `seed_intermediate_data.py` -- 5 lessons (Compound Sentences, Complex Sentences, Adjective Clauses, Adverb Clauses, Conditional Sentences), 5 lesson units, 40 questions (8 per unit). DB: **84 questions, 10 lesson units, 2 tiers** (BASIC 44 + INTERMEDIATE 40). The per-tier seed convention (`seed_learning_data.py` + `seed_intermediate_data.py`); the bootstrap 0.6b is a glob over `seed_*_data.py` (silent on success; the post-check is the distribution probe). **Curriculum gaps recorded** in `book/day_126.md` section 5.3 (A1-A8 depth/inclusivity, B9-B12 Intermediate-specific) -- the robustness review is a Day 180+ item.
- **ADVANCED tier seeded (Day 127).** `03c74ee`: `seed_advanced_data.py` -- 5 lessons (Passive Voice, Reported Speech, Relative Clauses with Prepositions, Inversion, Advanced Punctuation), 5 lesson units, 40 questions (8 per unit). DB: **124 questions, 15 lesson units, 3 tiers** (BASIC 44 + INTERMEDIATE 40 + ADVANCED 40). Two ADVANCED lessons carry the **variation notes** in their teaching content (the formal-vs-stranded relative clause; the semicolon-vs-comma before a coordinating conjunction). The **one-defensible-answer rule** added to `RULES.md` (convention 19). The **spiral writing curriculum need** recorded: every tier teaches the whole writing arc (sentences -> paragraphs -> essays -> summaries/precis -> letters -> stories -> genre writing) at its own level, with a tier-specific/task-specific rubric grid; the architecture (new writing task types, rubric-based AI grading, rubric-dimension mastery, the feedback integration) is the **Day 180+ review's core**.
- **Day 127 commits on `origin/main`:** `03c74ee`.
- **Day 126 commits on `origin/main`:** `deae671`.
- **Day 125 commits on `origin/main`:** `55d25eb`, `3011500`.
- **Day 124 commits on `origin/main`:** `75948ad`, `37c564b`, `edced92`.
- **Re-evaluation (Day 123): Day 160 -> Day 180.** The outcome statement is unchanged; the date moves. Only the BASIC tier has curriculum (5 units, 44 questions); three tiers are empty; teacher/parent dashboards built-not-wired; recommendation engine, tier-aware AI feedback, production infra, user testing not started. The revised sequence is in the Roadmap section below.
- **Day 123 commits on `origin/main`:** `7b80553`, `239cbe4`, `1c9661c`.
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

## Day 128 opening task

**Primary: the PROFESSIONAL (CSS) tier -- the last rung of the tier ladder (Days 128-129 per the Day 180 plan).** The BASIC, INTERMEDIATE, and ADVANCED tiers are seeded (44 + 40 + 40 = 124 questions); the PROFESSIONAL tier follows the same pattern: `seed_professional_data.py` -- 5 lessons + 40 questions (8 per unit), the `get_or_create` idempotent shape, the tier=`PROFESSIONAL`. The lesson topics: the CSS/competitive-exam grammar (the exam-level constructions -- e.g. advanced clause combinations, the subjunctive, formal register, error-correction, précis and comprehension grammar). Then the **spiral writing curriculum work** (the Day 180+ review's core -- the writing arc at every tier, the rubric grid). See `book/day_127.md` section 2 and `TRANSITION_PROMPT.md`'s Roadmap.

1. **Bootstrap.** Cell 1, Cell 0.6, Cell 0.6b (the glob over `seed_*_data.py` -- now three files; 124 questions), Cell 0.7-full, `CELL S`.
2. **The PROFESSIONAL tier seed** -- `seed_professional_data.py`: 5 lessons + 40 questions, the draft-then-write discipline (the one-defensible-answer standard -- `RULES.md` convention 19; the variation notes where grammar varies).
3. **The spiral writing curriculum** (Day 180+ review's core) -- the writing arc at every tier, the rubric grid, the new writing task types, the rubric-based AI grading, the rubric-dimension mastery, the feedback integration.
4. **The full spaced-repetition countdown**; **the retrying-UX polish**; **the `TRANSITION_PROMPT.md` mojibake cleanup** -- still open.

---
---
---
---
---
---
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

## Roadmap to Day 180

**Outcome by Day 180:** TeachMeWrite ships as a Mastery-Based LMS where:

- A student writes, gets tier-calibrated feedback, sees their own progression over time, and receives a next-step recommendation -- for any of the 4 tiers.
- A teacher sees their students' progression and can assign targeted practice.
- A parent sees a read-only view of their child's progress and recent submissions.
- The product runs on production infrastructure (Postgres, Secret Manager, named URL) with monitoring and incident response.

If we are not there by Day 180, the date moves; the outcome does not.

**Planning discipline:** 180 calendar days, approximately 15 percent discovery buffer (Days 108 and 110 were each a full day lost to infrastructure surprises; assume the rate continues). User testing is a parallel track, not a phase task.

**Revised at Day 123 close (was Day 160).** The Day 160 outcome was not met: only the BASIC tier had curriculum; three tiers were empty; the teacher/parent personas were built-not-wired; the recommendation engine, tier-aware feedback, production infra, and user testing were not started. The date moves to Day 180; the outcome is unchanged.

**Curriculum-robustness note (Day 126):** the tier ladder is being built tier-by-tier (BASIC + INTERMEDIATE done; ADVANCED Day 127, PROFESSIONAL Day 129). The curriculum has known depth/inclusivity gaps recorded in `book/day_126.md` section 5.3 (A1-A8: syntax-only tiers, no exam formats, no Urdu-medium scaffold, no inclusive examples, no tier-calibrated difficulty, incomplete ladder, no spaced-repetition countdown, the Day 180 remaining blocks). A **curriculum-robustness review** is a Day 180+ item (after the four tiers, the personas, the infra, the user testing) -- the A1-A8 checklist is the agenda.

**Spiral writing curriculum note (Day 127):** the Pakistani education system's writing curriculum is spiral -- every tier (Basic / Classes 9-10, Intermediate / 11-12, Advanced / Graduation, Professional / CSS) teaches the whole writing arc (sentence, paragraph, summary, letter, story, essay, precis, genre writing) at its own level, with a **tier-specific and task-specific rubric** (the same task type at every tier, graded against parameters that differ by tier). The current 15 grammar units are the sentence-level foundation; the writing curriculum is a **grid of task-types x tiers with a rubric per cell**, graded by the AI-feedback pillar (rubric-based, not exact-match), with the rubric dimensions as the adaptive engine's mastery tags. The architecture to accommodate it: new writing task types, rubric-based AI grading, rubric-dimension mastery tracking, writing teaching content (exemplars + models), the feedback integration. **This is the Day 180+ curriculum review's core** -- recorded explicitly in `book/day_127.md` section 2. Companion rule: `RULES.md` convention 19 (one defensible answer; variants taught not tested).

### Days 124-130 -- tier ladder + real-tool work

- 124: per-concept mastery model + spaced repetition; retrying-UX polish; Day 123 close-of-day write (done)
- 125-126: Intermediate tier content -- lessons + 8+ questions per unit
- 127-128: Advanced tier content -- lessons + 8+ questions per unit
- 129-130: Professional (CSS) tier content -- lessons + 8+ questions per unit

### Days 131-138 -- personas + recommendation + tier-aware feedback

- 131-132: TeacherDashboard wired to /api/v1/ -- teacher sees students' progression, can assign practice
- 133-134: ParentDashboard wired (read-only); UserProfile.linked_students; parent sees child's progress + recent submissions
- 135-136: Recommendation engine -- from weak concepts + essay feedback issues, generate "what to work on next"
- 137-138: Tier-aware AI feedback -- pass `tier` to the AI-service; prompt calibrates by tier

### Days 139-146 -- production infra

- 139-140: Postgres migration (settings.py DB switch, data migration script, CI tests against Postgres)
- 141-142: Secret Manager complete -- JWT_SECRET_KEY, TMW_API_KEYS, METRICS_PASS off deploy.yml plaintext
- 143-144: Monitoring -- error tracking, uptime check, basic dashboard
- 145-146: Rollback plan + runbook + incident response

### Days 147-155 -- real user testing

- 147-150: Real user testing round 1 (students across the 4 tiers; teacher; parent) -- sourcing testers starts now
- 151-155: Iterate on the feedback from testing; fix the real-user blockers

### Days 156-165 -- eval at scale + user-testing polish

- 156-160: Eval loop, prompt quality, the things user testing found
- 161-165: Buffer -- the ~15% discovery buffer the plan assumed

### Days 166-180 -- launch readiness + buffer

- 166-170: Privacy policy + ToS, support channel
- 171-175: Dry-run launch (10 users)
- 176-180: LAUNCH, with buffer

### Known risks at Day 180

- User testing rounds slip: 147-155 and 156-165 absorb the slip.
- QLoRA underperforms on golden set: not in the revised sequence at all (it was Phase 4 in the old plan; the revised plan prioritises the 4-tier product, the personas, and production infra over a fine-tune).
- Parent view requires data model changes: UserProfile.linked_students already exists, likely sufficient.
- Postgres migration surfaces latent SQLite assumptions: 139-140 may slip into 141-142.
- Discovery days exceed 15 percent buffer: 161-165 and 176-180 compress.

### If Day 180 also slips -- what to cut, in order

1. Dry-run launch (171-175) -- risky cut, survivable with careful monitoring.
2. The eval loop (156-160) -- run a lighter eval.

**Not cut:** the 4-tier curriculum, teacher and parent views, the recommendation engine, production infra, launch readiness (privacy, support, rollback). Those four make the product real versus built.

### How this changes day-level work

Each day is measured against the outcome statement, not against the day's task. If a day is complete but does not move toward the outcome, that day is re-scoped. Infrastructure days are honest and necessary; expect approximately 20 percent of remaining days to be infrastructure, not feature.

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
