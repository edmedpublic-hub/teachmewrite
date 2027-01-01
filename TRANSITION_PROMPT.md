# TeachMeWrite -- Session Transition Prompt

**Last updated:** Day 128 (2026-12-31) — Day 128 Session S1 close
**Read this first.** Then open `ARCHITECTURE.md` for depth and the latest
`book/day_NNN.md` for narrative state. `README.md` is the front door.

**Governing documents (Day 128):** the Specification v3.0 (`docs/MASTER_SPEC.md`) is the single governing specification; the Blueprint v2.0 (`docs/BLUEPRINT_v2.md`) is the vision; the `book/` is the record; the R1 gap analysis (`docs/R1_GAP_ANALYSIS.md`) maps the existing system onto the Specification's R1. Where they disagree, the Specification wins. The plan is the Specification's §19.1 milestones M1–M8 plus the R1.5 Pakistan slice (the teacher class view, the Class 9–10 exam destination, the Urdu explanations).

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

## The next session — S2: the plan revision

**The session protocol (Day 128):** every session is a fresh Colab notebook — the five-cell bootstrap (Cell 1 clone, Cell 0.6 origin up, Cell 0.6b the glob seeds, Cell 0.7-full frontend, CELL S snapshot), one concern, one commit, the push-verify (with the token read fresh from Colab Secrets), the session's close (`book/day_NNN_session_<id>_<slug>.md`), and the TRANSITION_PROMPT next-session task. The notebook is disposable; the repo is the memory.

**S2's one concern: the plan revision.** The `TRANSITION_PROMPT.md`'s Roadmap becomes the Specification's §19.1 milestones M1–M8 + the R1.5 Pakistan slice; the `ARCHITECTURE.md` gets a header note (the existing `ARCHITECTURE.md` is the prototype's map; the Specification's `/docs/ARCHITECTURE.md` is the R1 target); the `RULES.md` gets the session protocol (convention 20). See `docs/R1_GAP_ANALYSIS.md` section 7 and `book/day_128_session_S1_gap_analysis.md`.

1. **Bootstrap** — the five cells.
2. **`TRANSITION_PROMPT.md`** — the roadmap → M1–M8 + R1.5 (the Specification's §19.1 milestones: M1 Foundations, M2 Domain engine, M3 Writing package v0.1, M4 Learner model + evidence, M5 Assessment, M6 Writing specialist + AI service, M7 Learner experience + adaptive rules, M8 Expansion proof + pilot; then the R1.5 slice). The skill + artifact per milestone (the developer-muscle register).
3. **`ARCHITECTURE.md`** — the header note (the prototype's map vs. the R1 target).
4. **`RULES.md`** — convention 20: the session protocol.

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

## Roadmap — the Specification's §19.1 milestones M1–M8 + the R1.5 Pakistan slice

> **S2 (Day 128):** This roadmap is the Specification's §19.1 milestones M1–M8
> plus the R1.5 Pakistan slice. The governing specification is `docs/MASTER_SPEC.md`
> v3.0; the vision is `docs/BLUEPRINT_v2.md` v2.0; the gap analysis is
> `docs/R1_GAP_ANALYSIS.md`. The prior Day 180 4-tier grammar-ladder roadmap is
> superseded.

**The governing specification:** `docs/MASTER_SPEC.md` (v3.0). The R1 milestones (§19.1):

| # | Milestone | The skill it builds (developer-muscle) | The artifact | Acceptance test (§19.1) |
|---|---|---|---|---|
| **M1** | **Foundations** — the repo layout, CI, the `tenant_id` + default manager, the roles, the `AuditLog`, the service token, the secret manager | Security/governance basics — tenant isolation, audit, service-to-service auth, secrets, CI | A tested forbidden-access suite; an audit log; a CI gate | A forbidden-access test suite passes; an unauthenticated AI-service call is rejected; `manage.py check` clean |
| **M2** | **The domain engine** — the `Domain`/`Strand`/`Concept`/`ConceptRelation`/`Competency`/`Destination` schema; the package loader; versioning; draft/publish | Data modelling + a data-driven architecture | A domain package loader (YAML/Markdown → validated, versioned DB records) | A sample package loads, validates, publishes; an invalid package is rejected; no domain code outside the loader (REQ-DOM-001) |
| **M3** | **The Writing package v0.1** — the competency set (the SEN/PAR strands), the concepts, the lessons, the rubric; the second reviewer (OPEN-06) | Curriculum/assessment design + content modelling | 6 published lessons with competencies, a reviewed rubric | 6 lessons published with reviewer ≠ author; every active competency has a task |
| **M4** | **The learner model + evidence** — the `LearnerCompetency`, the `Evidence`, the §10.5 mastery rule, the diagnostic, the audit of level changes | The mastery rule as code | The mastery engine — a deterministic, tested rule system | Scripted learner journeys produce the expected levels; a level cannot change without evidence; the diagnostic is capped at level 3 |
| **M5** | **The assessment** — the objective + constrained-revision tasks (keys), the paragraph rubric, the golden set of 30 teacher-scored paragraphs | Rubric scoring + inter-rater statistics (the kappa) | A rubric + a golden set + the kappa computation | Objective tasks create evidence automatically; the golden set scored by two teachers with recorded agreement; the rubric tooling computes kappa |
| **M6** | **The Writing specialist + the AI service** — the bundle, the templates, the schemas, the validator, the endpoints, the retrieval, the cost controls, the safeguarding, the regression runner | The AI-service architecture — the specialist bundle, the validator, the retrieval, the gates | The specialist bundle + the validator + the regression gate | Gates G1–G6 and G8 pass on the golden set; the budget kill switch demonstrated; the adversarial and safeguarding cases pass |
| **M7** | **The learner experience + the adaptive rules** — the 8-stage UI, the hint ladder, the feedback display, the revision flow, the recommendation engine (with reasons), the admin dashboards | The product-facing layer | The working learner loop — diagnostic → … → recommendation — in one sitting | A new tester completes the full loop in one sitting; the recommendations match the rule table on scripted cases |
| **M8** | **The expansion proof + the pilot** — a minimal second domain by package only; the pilot (10 learners, 3 weeks) | The architecture's proof — the new domain with zero code | The “new domain appears with no code change” demo | The second domain appears with zero code/migrations; gate G9 passes; the pilot report written |

**The R1.5 Pakistan slice (post-M8, within the 6 months)** — the three hooks: the teacher class view (the minimal class roster + progress), the Class 9–10 exam destination (the §15.3 competency alignment, not an exam bank), the Urdu explanations (the minimal Urdu support — grammar explanations in Urdu, task/feedback in English).

**The conflict resolutions** (the gap analysis §6): the practice gate → formative (REQ-PED-001); the mastery model → the competency level (§10.5), the `COMPLETED` status a derived view; the tiers → the SEN strand's depth; the exact-match + the rubric coexist; Postgres + the tenant column in M1; the service token in M1; the per-tag → the concept-level signal.

**The decisions needed** (the gap analysis §8): the second reviewer (OPEN-06), the R1.5 scope, the Postgres hosting (OPEN-03), the AI budget (OPEN-02), the legal review (OPEN-08).

**The prior Day 180 roadmap** — the 4-tier grammar ladder, the personas, the recommendation engine, the tier-aware feedback — is superseded by the Specification's release phasing (R1–R6) and the M1–M8 milestones.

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
