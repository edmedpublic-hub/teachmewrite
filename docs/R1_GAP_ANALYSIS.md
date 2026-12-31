# R1 Gap Analysis — the Specification v3.0 against the existing system

**Status:** the document that maps the existing 127-day system (the prototype) against the
Specification's R1. It is the bridge between the record (`book/`) and the governing
specification (`docs/MASTER_SPEC.md`). Written at the Day 128 close, Session S1.

**Authority:** the Specification v3.0 (`docs/MASTER_SPEC.md`) governs; the Blueprint v2.0
(`docs/BLUEPRINT_v2.md`) is the vision; the `book/` is the record. Where the existing
system and the Specification disagree, the Specification wins — this document lists
the disagreements (the conflicts) and proposes the resolutions.

---

## 1. The three lenses

The plan is read through three lenses, as adopted at the Day 128 close:

1. **The developer-muscle lens.** Building this system must make the developer a
   confident AI-product developer within six months. Each milestone carries a named
   skill and a showable artifact (see section 7).
2. **The 6-month Pakistan lens.** The system must start teaching writing across
   Pakistan within six months — class-usable, exam-aligned (Class 9-10), and
   Urdu-explained. This is the R1.5 slice beyond the Specification's R1.
3. **The evolving-needs lens.** The system must allow for changing and evolving user
   needs — the destination as an editable plan, the domain package as the versioned
   curriculum, the evidence stores the version it was assessed against.

**The efficiency arbiter for every decision:** does this change make an unseen writing
task more likely to be performed correctly, unaided? (The Specification's success
definition, section 2.)

---

## 2. The existing system in one paragraph

The 127-day prototype is a working Writing-domain sentence-level quiz plus an AI
feedback pillar plus a deployment. **The adaptive engine** (`lessons/learning_engine.py`):
`evaluate_practice`/`evaluate_test`, `_check_answer`, the per-concept mastery
(`StudentLessonProgress.concept_mastery` — the per-tag dict `{correct, total, interval,
last_seen}`), the due-tag priority (`interval == 0`), the spaced-repetition interval. **The
AI feedback pillar**: `/studio` -> Cloud Run (FastAPI -> Claude Haiku) -> the callback
`/api/v1/writing/feedback-callback/` -> the `WritingFeedback` row -> `/essays`. **The
question bank**: 124 questions, 15 lesson units, 3 tiers (BASIC 44, INTERMEDIATE 40,
ADVANCED 40) — the SEN (sentence) strand at three depths. **The deployment**: Django 5.2
+ DRF, React 19 + Vite, the named cloudflared tunnel (`api.teachmewrite.com`, `app.`),
Cloud Run for the AI service, the golden-set gate in `deploy.yml`. **The record**:
`book/day_100.md` .. `book/day_127.md` (the chapters), `RULES.md` (the conventions,
19 rules), `TRANSITION_PROMPT.md`, `ARCHITECTURE.md`.

---

## 3. The R1 requirement inventory

The Specification's R1-tagged requirements, each with its current status against the
existing system: **BUILT** / **PARTIAL** / **NOT BUILT** / **CONFLICTS**. The "where"
column names the file/model for the existing pieces; the "milestone" column names the
Specification's §19.1 milestone that would close the gap.

| Requirement | What the Specification requires | Status | Where / milestone |
|---|---|---|---|
| **§4.2 R1 scope rules** | One active domain (Writing), domain-aware everywhere, no writing-specific logic outside the package | **NOT BUILT** | No domain registry/package; the tiers are hard-coded. M2 |
| **REQ-LRN-001** | A level change traceable to an evidence record; manual edits only by teacher/admin with a reason | **NOT BUILT** | No `Evidence` model, no level. M4 |
| **REQ-LRN-002** | Levels per domain; a level in one domain must not raise another | **NOT BUILT** | `concept_mastery` is per-tag, not per-domain-competency. M4 |
| **REQ-LRN-003** | Activate/deactivate domains and destinations without losing records | **NOT BUILT** | No `Destination` model. M4 |
| **REQ-LRN-004** | Records never deleted by learner activity; deletion request under §18 | **PARTIAL** | Records not deleted; no deletion request flow. M1/M4 |
| **REQ-LRN-005** (R2) | Level decrease only by re-assessment | — | R2 |
| **REQ-PED-001** | Practice is NOT mastery evidence; only stages 6 and 8 | **CONFLICTS** | The practice gate unlocks the test (score >= 70 or 5 attempts). §6 resolution |
| **REQ-PED-002** | Graded hints (nudge -> stronger -> worked example) | **NOT BUILT** | No hint ladder. M7 |
| **REQ-PED-003** | Feedback <= 3 improvement points + >= 1 strength | **PARTIAL** | The AI feedback returns `issues[]` + `rewrite_suggestion` (unbounded). M6 |
| **REQ-PED-004** | Feedback ends with one concrete next action | **PARTIAL** | The feedback message exists; not a structured next action. M6 |
| **REQ-PED-005** | Revise before offering a model answer | **NOT BUILT** | No revision flow. M7 |
| **REQ-PED-006** | Language level matches the learner's declared level (Class 6-8: <= 15-word sentences) | **PARTIAL** | The prompt has level 1-7; not the Specification's level rule. M6 |
| **REQ-PED-007** (R2) | Urdu support for grammar explanations | — | R2 (but the 6-month R1.5 slice pulls the minimal form forward) |
| **REQ-PED-008** | Never write the learner's submission; model only after the attempt | **NOT BUILT** | No enforcement; the prompt has no rule. M6 |
| **REQ-SPC-001** | Route by the active lesson/task domain, never free-text guessing | **NOT BUILT** | One prompt, no specialist routing. M6 |
| **REQ-SPC-004** | A specialist refuses out-of-domain tasks | **NOT BUILT** | The single prompt has no refusal rule. M6 |
| **REQ-KNW-001** | Retrieve from approved records first; no answering from model memory | **NOT BUILT** | No retrieval; the prompt is direct. M6 |
| **REQ-KNW-002** | Every retrieved item carries ID, version, source | **NOT BUILT** | No concepts/retrieval. M6 |
| **REQ-KNW-003** | No approved material -> say so, don't improvise | **NOT BUILT** | M6 |
| **REQ-KNW-005** | Re-embed on version change | **NOT BUILT** | No ChromaDB. M6 |
| **REQ-ASM-001** | AI scores are proposals; the rubric agreement gate (kappa >= 0.70, within-one-level >= 90%, golden set >= 30) | **NOT BUILT** | No rubric, no golden set. M5 |
| **REQ-ASM-002** | Unconfirmed until the gate; never changes a level | **NOT BUILT** | The current AI feedback is not a score at all. M5/M6 |
| **REQ-ASM-003** | Each AI score quotes evidence from the learner's text | **NOT BUILT** | M6 |
| **REQ-ASM-004** | Two runs at temperature 0; if they differ by > 1 level, flag | **NOT BUILT** | M6 |
| **REQ-ADP-001** | Recommendation shows its reason | **NOT BUILT** | No recommendation table. M7 |
| **REQ-ADP-002** | Never recommend a lesson with unmet prerequisites without a warning | **NOT BUILT** | M7 |
| **REQ-ADP-003** | Recommendations are suggestions; the learner/teacher can choose any lesson | **PARTIAL** | The current flow is linear; no suggestions. M7 |
| **REQ-ADP-004** | No demographic inputs | **NOT BUILT** | M7 |
| **REQ-ADP-006** | Log every recommendation + inputs | **NOT BUILT** | M7 |
| **REQ-DOM-001** | No domain code outside the loader | **NOT BUILT** | `seed_*_data.py` are Python; no package loader. M2 |
| **REQ-DOM-002** | Non-published domains visible only to admins/editors | **NOT BUILT** | M2 |
| **REQ-DOM-003** | Retiring keeps evidence | **NOT BUILT** | M2 |
| **REQ-ARC-001** | FastAPI stateless | **PARTIAL** | The service is stateless; no formal contract. M6 |
| **REQ-ARC-002** | Short-lived JWT service token; FastAPI not publicly reachable | **CONFLICTS** | The Cloud Run service is public. M1 (the service token) |
| **REQ-ARC-003** | Idempotency key + request ID | **PARTIAL** | `WritingFeedback.session_id` = the request's `X-Request-ID`; no idempotency key on the other calls. M6 |
| **REQ-ARC-004** | `tenant_id` on every table from the first migration | **CONFLICTS** | No tenant column anywhere. M1 |
| **REQ-ARC-005** | Domain behaviour from packages, never conditionals | **NOT BUILT** | M2 |
| **REQ-ARC-006** | Modular monolith + one AI service | **BUILT** | Django + FastAPI; the tunnel/Cloud Run. M1 verifies |
| **REQ-AI-001** | One provider interface (`generate_structured`, `embed`) | **NOT BUILT** | The Claude client is called directly in `main.py`. M6 |
| **REQ-AI-002** | Model ID / temperature / timeout as config, recorded | **PARTIAL** | The model id is in code; no record on the feedback. M6 |
| **REQ-AI-004** | Versioned prompt templates in the specialist bundle | **NOT BUILT** | The prompt is a string in `main.py`. M6 |
| **REQ-AI-005** | Learner text is data, not instructions; reject instruction-following | **NOT BUILT** | No prompt-injection guard. M6 |
| **REQ-AI-006** | JSON schema every response | **PARTIAL** | The response is parsed but not schema-validated. M6 |
| **REQ-AI-007** | A validator layer (<= 3 improvements, next action, quoted evidence, no full answer) | **NOT BUILT** | M6 |
| **REQ-CNT-005** | No copying from textbooks/past papers | **BUILT** | The 124 questions are authored. M3 confirms |
| **REQ-CNT-006** | Approved content withdrawable | **NOT BUILT** | No withdrawal flow. M3 |
| **REQ-GOV-001** | Reviewer != author | **NOT BUILT** | Content authored directly. M3 |
| **REQ-GOV-002** | A second qualified teacher recruited before M3 | **NOT BUILT** | OPEN-06 — the long pole |
| **REQ-GOV-003** | Admin publishes; editors/admins draft | **PARTIAL** | Django admin only. M1/M3 |
| **REQ-GOV-004** | Every approval/publication/retirement/override/domain change -> AuditLog | **NOT BUILT** | No AuditLog. M1 |
| **REQ-SEC-001** | Collect only what's needed | **PARTIAL** | The user model is minimal; no policy. M1 |
| **REQ-SEC-002** | Under-18 registration via school/teacher or recorded consent | **NOT BUILT** | M1 |
| **REQ-SEC-003** | No personal identifiers to the model; pseudonymous ref; no training on submissions | **NOT BUILT** | The ai-service receives the user's JWT (which contains the user id). M1/M6 |
| **REQ-SEC-004** | TLS + at-rest encryption; secrets in a secret manager | **PARTIAL** | TLS (the tunnel); secrets in Colab/Drive (not a manager). M1 |
| **REQ-SEC-005** | Export/deletion on request | **NOT BUILT** | M1 |
| **REQ-SEC-006** | Retention: account + 12 months | **NOT BUILT** | M1 |
| **REQ-SEC-007** (R2) | Teachers see only own classes | — | R2 |
| **REQ-SAF-001..005** | Safeguarding check; no counselling; flagged to the designated adult; inappropriate content refused | **NOT BUILT** | M6 |
| **§18.4 accessibility** | 360px, <= 300 KB initial script, WCAG AA, RTL Urdu | **NOT TESTED** | The frontend is ~374 KB JS (not 300); no 360px test; no RTL. M7 |

---

## 4. The mapping — the existing pieces to the Specification's terms

| The existing system | The Specification's term | The mapping |
|---|---|---|
| `StudentLessonProgress.concept_mastery` (per-tag `{correct, total, interval, last_seen}`) | the **concept-level** signal | The per-tag mastery is the proto-concept signal — the competencies aggregate from it. |
| `QuestionBank.tags` | the **concept** layer (§9.2) | The flat tag list is the primitive concept list; the `Concept` records (definition, relations, examples) are new. |
| the 124 questions (15 units, 3 tiers) | the **SEN strand's task bank** | The sentence-level content at three depths — the SEN strand, not the four strands. |
| `lessons/learning_engine.py` (`evaluate_practice`, `evaluate_test`, `_check_answer`, the due-tag priority) | the **evidence engine** (the task delivery + the objective-task grading) | Reused as the objective/constrained-revision task grader (§10.1); the evidence flows to the competency model. |
| the AI feedback pillar (`/studio` -> Cloud Run -> Claude -> callback -> `WritingFeedback`) | the **specialist's first version** | The single prompt is the Writing specialist's draft; the bundle (schemas, rubrics, test set) is new. |
| the golden-set gate (`deploy.yml`'s `run_gate.py`) | the **specialist's test set** (§17.2) | Reusable as the specialist's golden set (the R1 minimum: 30 scoring cases, 50 accuracy, 20 adversarial, 10 level calibration). |
| `Lesson` / `LessonUnit` (title, tier, content, order, is_published) | the **lesson record** (§7.4) | A seed of the lesson record; the objectives, prerequisites, stage content, examples, tasks, rubric, author, reviewer, version are new. |
| `StudentLessonProgress` (status, practice/test attempts + scores, `questions_answered`) | the **learner's progress** -> the `LearnerCompetency` (§6.1) | The prototype's progress is per lesson unit; the Specification's is per competency level 0-5. |
| the BASIC/INTERMEDIATE/ADVANCED tiers | the **SEN strand's depth** | Not the Specification's strands (LNG, SEN, PAR, CMP, GEN, ADV) — the tiers are the depth within SEN. |
| `seed_learning_data.py` / `seed_intermediate_data.py` / `seed_advanced_data.py` | the **domain package** (§12) | Python seed scripts; the package format (YAML/Markdown) + the loader are new. |
| the `deploy.yml` Cloud Run deploy | the **deployment** | The platform exists; the CI/pipeline is the prototype's. |

---

## 5. The gaps (the biggest, in order)

1. **The competency model** — `Competency` (ID `WRT-SEN-001`, the verb phrase, the 0-5 level descriptors, the prerequisites), `LearnerCompetencyLevel` (per learner per competency, 0-5, confidence, last evidence), `Evidence` (only evidence changes a level), the 0-5 scale. The largest gap; M4.
2. **The rubric** — `Rubric`, `RubricCriterion`, the criteria + level descriptors; the rubric-based assessment (the AI-proposed scores, the agreement gate, the quoted evidence); M5.
3. **The specialist bundle** — the versioned config (instructions, templates, schemas, rubrics, retrieval scope, misconceptions, banned behaviours, test set); the provider interface; the validator; M6.
4. **The eight-stage cycle** — Discover -> Objective -> Introduce -> Demonstrate -> Guide -> Apply -> Feedback -> Verify; the practice-not-evidence rule (REQ-PED-001); the hint ladder; the revision flow; M7.
5. **The concept/relation layer** — the `Concept` records (definition, relations, examples), the relation table (the closed list), the ChromaDB retrieval; M6.
6. **The PAR/CMP strands** — the paragraph and composition content, the tasks, the rubric; the existing 124 questions are the SEN strand; M3/M5.
7. **The admin/curriculum editor** — the draft -> review -> publish workflow, the author/reviewer roles, the `ContentApproval`, the `AuditLog`; M1/M3.
8. **The R1 tenancy** — the `tenant_id` on every table, the default manager; M1.
9. **PostgreSQL** — the Specification's §6 says Postgres; the current SQLite is dev-only; M1.

---

## 6. The conflicts — and the resolutions

**Each conflict is a decision; the resolutions are the recommendation adopted at the Day 128 close.**

| The conflict | The Specification's requirement | The resolution (recommended) |
|---|---|---|
| **The practice gate** — the engine unlocks the test on a practice pass (score >= 70 or 5 attempts) | **REQ-PED-001**: practice is NOT mastery evidence; only stages 6 and 8 | The practice becomes **formative** — it drills and selects (the due-tag priority is the "guide" stage) but does not gate; the **evidence** (the apply task + the verify task) is what raises the competency level. The practice gate is retired. |
| **The mastery model** — the 80% test pass -> `status=COMPLETED` | **§10.5**: the competency level rises on >= 2 confirmed evidence records, different tasks, 24h apart, one a Verify task | The `COMPLETED` status becomes a **derived** view (all competencies of the strand at level 3+), not a test-pass flag; the **competency level** is the new source of truth. The existing engine's score is the objective-task evidence, not the mastery signal. |
| **The tiers vs. the strands** — BASIC/INTERMEDIATE/ADVANCED/PROFESSIONAL | the Writing domain's **strands** (LNG, SEN, PAR, CMP, GEN, ADV) | The tiers are the **SEN strand's depth** (the sentence-level content); the strands are the domain's structure; the PAR/CMP strands are the new content. |
| **The exact-match vs. the rubric** — `_check_answer` exact match | **§10.1**: the objective tasks (answer key) + the open construction tasks (rubric) | The objective tasks (MCQ/JUMBLE/COMPLETION/IDENTIFY) keep `_check_answer`; the paragraph/composition tasks get the rubric. The two **coexist** — the task-type table lists both. |
| **SQLite vs. Postgres** | **§6, §13**: Postgres | The Postgres migration is **M1's work** (the data is small; a `dumpdata`/`loaddata` or a script). |
| **The public FastAPI** — the Cloud Run service is public | **REQ-ARC-002**: the short-lived JWT service token; not publicly reachable | The **service token** is M1's work; the Cloud Run's public reach is the interim state. |
| **The per-tag vs. per-competency** — `concept_mastery` per tag | the `LearnerCompetencyLevel` per competency | The `concept_mastery` becomes the **concept-level signal** the competencies aggregate from; the new model is the competency level. |

---

## 7. The sequence — the Specification's M1-M8 + the R1.5 Pakistan slice

**The Specification's R1 milestones (§19.1)** — each with its skill + artifact (the developer-muscle register) — against the existing system:

| # | Milestone | The skill it builds | The artifact | The existing substrate |
|---|---|---|---|---|
| **M1** | **Foundations** — the repo layout, CI, the `tenant_id` + default manager, the roles, the `AuditLog`, the service token, the secret manager | Security/governance basics — tenant isolation, audit, service-to-service auth, secrets, CI | A tested forbidden-access suite; an audit log; a CI gate | The Django/DRF app, the deploy, the golden-set gate |
| **M2** | **The domain engine** — the `Domain`/`Strand`/`Concept`/`ConceptRelation`/`Competency`/`Destination` schema; the package loader; versioning; draft/publish | Data modelling + a data-driven architecture | A domain package loader — YAML/Markdown -> validated, versioned DB records | The `seed_*_data.py` scripts; the `Lesson`/`LessonUnit`/`QuestionBank` models |
| **M3** | **The Writing package v0.1** — the competency set (the SEN/PAR strands), the concepts, the lessons, the rubric; the second reviewer (OPEN-06) | Curriculum/assessment design + content modelling | 6 published lessons with competencies, a reviewed rubric | The 124 questions (the SEN strand); the `teaching_content` |
| **M4** | **The learner model + evidence** — the `LearnerCompetency`, the `Evidence`, the §10.5 mastery rule, the diagnostic, the audit of level changes | The mastery rule as code | The mastery engine — a deterministic, tested rule system | The `concept_mastery`, the `StudentLessonProgress` |
| **M5** | **The assessment** — the objective + constrained-revision tasks (keys), the paragraph rubric, the golden set of 30 teacher-scored paragraphs | Rubric scoring + inter-rater statistics (the kappa) | A rubric + a golden set + the kappa computation | The engine's `_check_answer` for the objective tasks |
| **M6** | **The Writing specialist + the AI service** — the bundle, the templates, the schemas, the validator, the endpoints, the retrieval, the cost controls, the safeguarding, the regression runner | The AI-service architecture — the specialist bundle, the validator, the retrieval, the gates | The specialist bundle + the validator + the regression gate | The FastAPI service; the Claude prompt; the golden-set gate |
| **M7** | **The learner experience + the adaptive rules** — the 8-stage UI, the hint ladder, the feedback display, the revision flow, the recommendation engine (with reasons), the admin dashboards | The product-facing layer | The working learner loop — diagnostic -> ... -> recommendation — in one sitting | The existing `PracticeView`/`TestView`/`LessonTeachingView` |
| **M8** | **The expansion proof + the pilot** — a minimal second domain by package only; the pilot (10 learners, 3 weeks) | The architecture's proof — the new domain with zero code | The "new domain appears with no code change" demo | The domain package loader (M2) |

**The R1.5 Pakistan slice (post-M8, within the 6 months)** — the three hooks that make "across Pakistan" real:

- **The teacher class view** — the minimal teacher dashboard (the class roster, the class progress view, the read-only dashboards) — pulled forward from R2's teacher dashboard.
- **The Class 9-10 exam destination** — the minimal destination: the Class 9-10 writing competencies (the §15.3 competency alignment — not an exam-paper bank, REQ-CNT-005) — the learner's plan is "this is what you need for your Class 10 writing paper".
- **The Urdu explanations** — the minimal Urdu support: the grammar explanations in Urdu (labelled), the task/feedback targets in English (the R2 default in OPEN-04, pulled forward).

**The honest note:** R1 + the R1.5 slice is more than the Specification's R1 — the 6-month target is "a real writing tutor for Class 9-10, usable by a teacher with a class, the architecture proven to expand." The full R1-R6 is a multi-year program.

---

## 8. The decisions needed

| # | Decision | Options | Blocks |
|---|---|---|---|
| **1** | **The second qualified reviewer** (OPEN-06 / REQ-GOV-002) | A colleague teacher recruited before M3; a second for scoring agreement (M5) | M3, M5 — the content gate |
| **2** | **The R1.5 scope** — how much of the teacher view / the Class 9-10 destination / the Urdu is in the 6 months vs. the 7th | The minimal three hooks (recommended); more; less | The 6-month target |
| **3** | **The Postgres hosting** (OPEN-03) | The same cloud as the AI service (recommended); a separate host | M1 |
| **4** | **The monthly AI budget** (OPEN-02) | A fixed cap for the pilot; the per-learner target from the pilot data | M6 |
| **5** | **The legal review** (OPEN-08) | A qualified Pakistani lawyer before any use by minors outside the owner's supervised class | The pilot with minors |

---

## 9. The traceability table

| The milestone | The REQ-IDs it closes |
|---|---|
| **M1** | REQ-ARC-004 (tenant_id), REQ-ARC-002 (service token), REQ-GOV-004 (audit log), REQ-SEC-004 (secrets), REQ-SEC-005/006 (export/deletion/retention), the §18.2 application security |
| **M2** | REQ-DOM-001 (no domain code outside the loader), REQ-DOM-002/003, REQ-ARC-005 (domain behaviour from packages), the §9 concept/relation schema |
| **M3** | REQ-GOV-001 (reviewer != author), REQ-GOV-002 (the second reviewer), REQ-GOV-003, REQ-CNT-006 (withdrawal), REQ-PED-006 (the level-matched language) |
| **M4** | REQ-LRN-001..004, the §10.5 mastery rule, the §6.5 diagnostic |
| **M5** | REQ-ASM-001..004 (the rubric, the agreement gate, the quoted evidence, the two-run consistency), REQ-ASM-005 (R2) |
| **M6** | REQ-SPC-001/004, REQ-KNW-001..003/005, REQ-AI-001..007, REQ-ASM-003/004, the safeguarding REQ-SAF-001..005, REQ-PED-002..004/008 |
| **M7** | REQ-ADP-001..004/006, REQ-PED-005 (revise before model answer), REQ-PED-001 (the practice-not-evidence), the §18.4 accessibility |
| **M8** | the §12.4 activation checklist, the §19.1 M8 acceptance test (a second domain by package only) |

---

*End of the R1 Gap Analysis. Session S1, Day 128.*
