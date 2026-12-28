TeachMeWrite Master Product Specification v3.0
Dec 21, 2026 · @Muhammad Afzal
1. Document control and how to use this specification
This document is the single governing specification for TeachMeWrite. It replaces the Master Blueprint v2.0 (21 December 2026) by keeping its vision and turning every open recommendation into a decision, a rule or a numbered requirement. Where this document and any other document disagree, this document wins until it is formally amended.
Requirement language. MUST means mandatory for the release it is tagged to. SHOULD means expected unless a recorded decision says otherwise. MAY means optional. Every requirement carries an ID (for example REQ-LRN-004) so that tests, tickets and commits can cite it.
Release tags. Each requirement is tagged R1 (first shippable release), R2, R3 or FUTURE. Section 4 defines what each release contains. A requirement tagged FUTURE MUST NOT influence R1 code beyond leaving the extension point described in this document.
Status of statements. Statements are either DECIDED (binding), RECOMMENDED (default, changeable by an amendment) or OPEN (listed in section 20 with an owner and a decision deadline). Nothing in this document is left as an unmarked suggestion.
Item	Value
Version	3.0
Supersedes	Master Blueprint v2.0
Product owner and final authority	Muhammad Afzal
Amendment rule	Any change to a DECIDED item is recorded in the change log (Appendix C) with date, reason and affected requirement IDs
Reading order for builders	Sections 3, 4, 13, 19 first; then the section for the module being built
2. Product definition: mission, vision, users, non-goals
TeachMeWrite is an adaptive English language and literature education system that teaches writing first, then prose, poetry and drama, through specialised instruction, evidence-based assessment and human-governed curriculum.
Mission (DECIDED). To develop independent, proficient and thoughtful users of English through specialised, adaptive and evidence-based instruction in language, writing and literature.
Success definition (DECIDED). A learner is successful when they can perform an unseen task in a domain without AI assistance. Every metric in section 17 traces back to this.
2.1 Users
User	Who they are	What they need	Release
Learner	Pakistani school or college student (Class 6 to 12 first), later adults and exam candidates	Clear instruction, practice, feedback that helps them improve	R1
Teacher	Classroom teacher who assigns work and reviews progress	Class roster, assigned tasks, submissions, AI feedback they can override	R2
Curriculum editor	Subject expert who authors and approves content	Tools to draft, review, version and publish content	R1 (basic), R3 (full)
Administrator	Product owner or institution admin	Users, roles, domain activation, cost and quality dashboards	R1 (basic)
2.2 What the product is
•	A teaching system with a curriculum, practice, feedback and mastery tracking.
•	A platform where each English discipline is taught by a specialist workflow built on shared infrastructure.
•	A system where AI drafts, explains and gives formative feedback, while humans approve what is taught and how it is graded.
2.3 Non-goals (DECIDED)
TeachMeWrite MUST NOT be built as any of the following.
1.	An essay generator that writes the learner’s work for them.
2.	A general chatbot about English.
3.	A grammar checker only.
4.	A collection of textbooks or summaries.
5.	A single prompt pretending to be an expert in every subject.
6.	An examination paper bank.
7.	A platform whose content is created by AI and published without human approval.
2.4 Relationship to English Language Lab
TeachMeWrite is a separate product from English Language Lab. It MAY later share login and learner identity with it (OPEN-07), but R1 MUST run standalone and MUST NOT depend on English Language Lab code.
3. Glossary of binding terms
Every term below has exactly one meaning in this document, in the database schema, in code and in the user interface. A term MUST NOT be used with a different meaning anywhere in the product.
Term	Binding definition
Domain	An area of knowledge and teaching expertise, such as Writing, Prose, Poetry or Drama.
Learning destination	A specific educational goal that a domain serves, such as Class 10 poetry or CSS essay writing. A destination selects and orders content; it does not define knowledge.
Competency	A single, observable thing a learner can do or explain, written as a verb phrase, with defined proficiency levels. Example: identify and explain the effect of a metaphor in a given poem.
Proficiency level	A value from 0 to 5 on the common scale in section 6.2, recorded per competency.
Concept	A unit of subject knowledge (for example metaphor, topic sentence, caesura) stored in the knowledge model with a definition, relations and examples.
Learning objective	A statement of what a learner will be able to do after a lesson, linked to one or more competencies.
Lesson	A sequenced unit of instruction that follows the teaching cycle in section 7 and targets defined learning objectives.
Task	Something the learner does and submits: an exercise, a composition, an analysis.
Submission	A learner’s response to a task, stored with its version history.
Evidence	A recorded, assessed submission that shows a competency at a stated level. Only evidence changes a proficiency level.
Mastery	A competency is mastered when the rule in section 10.5 is satisfied by evidence.
Specialist	A versioned configuration bundle (prompt templates, rubrics, retrieval scope, test set, rules) that makes the shared AI engine teach one domain. A specialist is not a separate model or service.
Coordinator	The component that selects which specialist or specialists handle a request and merges their output into one response.
Domain package	The complete, versioned set of files that defines a domain: taxonomy, competencies, curriculum, rubrics, resources and specialist configuration (section 12).
Formative feedback	Comments intended to help the learner improve, with no grade that affects mastery.
Summative assessment	An assessment whose result can update mastery.
Rubric	A scored set of criteria with level descriptors used to assess a task.
Approved content	Any content whose status is published and whose approver is recorded. Only approved content may be shown to learners.
Golden set	A human-scored collection of samples used to test AI accuracy (section 17).
Tenant	An institution or independent account that owns users and data.
4. Scope and phasing: what each release is and is not
The full vision is large. The build is staged so that one developer can ship, test and demonstrate each stage. R1 is deliberately narrow: it proves the core architecture with one domain and one real learning loop.
4.1 Release definitions (DECIDED)
Release	Purpose	Contains	Explicitly excluded
R1: Educational Core + Writing	Prove the architecture and deliver a working writing tutor	Domain registry, competency model, learner profile with per-domain levels, Writing domain package (sentence and paragraph levels, then short composition), assessment workflow with one validated rubric, formative AI feedback, learner and admin interfaces, security baseline, cost controls	Poetry, Prose, Drama, knowledge graph database, teacher dashboard, multi-tenancy, payments
R2: Writing complete + Teacher	Make Writing classroom-ready	Remaining writing genres, teacher dashboard and rosters, summative assessment with teacher override, adaptive recommendations, exam destinations (class and board level)	Literary domains
R3: Prose	Prove literary instruction	Prose domain package, text library with source and copyright controls, close-reading tasks, interpretation assessment with alternative-reading handling, curriculum editor with approval workflow	Poetry, Drama
R4: Poetry	Prove interpretation of form and sound	Poetry domain package, prosody tooling, poetry rubrics, creative poetry feedback	Drama
R5: Drama	Prove text-plus-performance teaching	Drama domain package, scene analysis, performance-interpretation tasks	Expansion framework
R6: Cross-domain and expansion	Prove growth without redesign	Cross-domain pathways, shared competency reuse, a fifth domain (stylistics recommended) added through the package process only	Anything needing core redesign
4.2 R1 scope rules
1.	R1 MUST support exactly one active domain (Writing), but every table, API and screen MUST be domain-aware so that a second domain needs no schema redesign.
2.	R1 MUST NOT contain any hard-coded writing-specific logic outside the Writing domain package and the Writing specialist configuration.
3.	R1 learners MUST be able to complete a full loop: diagnostic, lesson, guided practice, independent task, feedback, revision, evidence recorded, next step recommended.
4.	R1 feedback is formative only. No AI-generated score changes a learner’s mastery in R1 except through the rule in section 10.5, which requires teacher-validated rubric agreement.
4.3 Solo-development constraint (DECIDED)
The product owner is a working teacher and sole developer. Therefore:
•	No more than one release is in active development at a time.
•	Each release is divided into milestones of at most two weeks of part-time work, each with a written acceptance test (section 19).
•	A new milestone does not start until the previous one is announced complete against its acceptance test.
•	Deferred items go to the parking lot in section 20, never into a current milestone.
5. Domains and competency taxonomy
Each domain is divided into strands, and each strand into competencies. A competency is the unit that learner records, lessons, tasks and rubrics all attach to. The four initial domains and their strands are fixed below; competencies inside strands are authored in each domain package.
5.1 Domain and strand map (DECIDED)
Domain (code)	Strands	Release
Writing Studies (WRT)	Language foundations (LNG), Sentences (SEN), Paragraphs (PAR), Composition (CMP), Genre writing (GEN), Advanced writing (ADV)	R1 to R2
Prose Studies (PRO)	Foundations (FND), Short story (SHS), Novel (NOV), Essay and non-fiction (ESS), Appreciation and criticism (CRT)	R3
Poetry Studies (POE)	Foundations (FND), Poetic language (LNG), Sound and structure (SND), Interpretation (INT), Forms (FRM), Appreciation and criticism (CRT), Creative poetry (CRE)	R4
Drama Studies (DRA)	Foundations (FND), Elements (ELM), Forms (FRM), Character and dialogue (CHD), Performance and staging (PRF), Appreciation and criticism (CRT)	R5
5.2 Competency rules (DECIDED)
1.	A competency MUST be written as an observable verb phrase beginning with a verb from this set: identify, explain, construct, revise, compare, interpret, evaluate, compose.
2.	A competency MUST be assessable by at least one task type and one rubric criterion.
3.	A competency ID has the form DOMAIN-STRAND-NNN, for example WRT-SEN-003. IDs are permanent and never reused.
4.	Each competency declares up to five prerequisite competencies. A prerequisite is allowed only where the learner genuinely cannot succeed without it; otherwise it is omitted.
5.	A competency belongs to exactly one domain. Shared knowledge is modelled as shared concepts (section 9), not shared competencies, so that evidence in one domain is never counted as evidence in another.
6.	Each competency defines level descriptors for proficiency levels 1 to 5 in plain language.
5.3 Worked example of the same concept in two domains
	WRT-PAR-004	POE-LNG-006
Statement	Construct a paragraph that uses one figurative expression to support its topic sentence	Explain how a metaphor in a given poem shapes its imagery and tone
Shared concept	Metaphor (figurative language)	Metaphor (figurative language)
Evidence counts toward	Writing only	Poetry only
The shared concept lets the system reuse explanations and examples. The separate competencies ensure that skill in one domain is never assumed to prove skill in the other.
5.4 R1 Writing competencies (DECIDED starting set)
The Writing domain package for R1 MUST contain at least the competencies below. The product owner extends this list during Milestone M3.
ID	Competency	Level 3 (secure) looks like
WRT-LNG-001	Identify parts of speech in a sentence	Correct on at least 9 of 10 words in unseen sentences
WRT-LNG-004	Revise sentences to correct subject-verb agreement and tense errors	Fixes errors without introducing new ones in 4 of 5 sentences
WRT-SEN-001	Construct simple, compound and complex sentences on request	Produces the requested type correctly, with accurate punctuation
WRT-SEN-005	Revise run-on sentences and comma splices	Corrects and explains the fix
WRT-PAR-001	Identify the topic sentence and supporting details of a paragraph	Identifies both in unseen paragraphs
WRT-PAR-003	Construct a unified paragraph from a topic sentence	One controlling idea, at least three relevant supports, a closing sentence
WRT-PAR-006	Revise a paragraph for coherence using transitions	Adds or corrects transitions so the order of ideas is clear
WRT-CMP-002	Compose a short descriptive composition with an introduction, body and conclusion	Meets the rubric at level 3 on organisation and development
6. Learner model
The learner model records what each learner can do, per competency, based only on evidence. It is stored in PostgreSQL and owned by Django. The AI service reads it and proposes changes; it never writes to it directly.
6.1 What the profile holds (DECIDED)
Dimension	Stored as	How it is measured	Release
Competency levels	One row per learner and competency: level 0 to 5, confidence, last evidence date	From evidence only (section 10.5)	R1
Language proficiency summary	Derived view over WRT-LNG competencies	Computed, never typed in	R1
Writing proficiency summary	Derived view over WRT-SEN, PAR, CMP, GEN, ADV	Computed	R1
Literary knowledge summary	Derived view over PRO, POE, DRA competencies	Computed	R3 onward
Analytical proficiency summary	Derived view over CRT competencies and interpretation criteria	Computed	R3 onward
Learning objectives	Active destinations, target dates, self-declared interests	Entered by learner or teacher	R1
Educational context	Grade or level, board, language of instruction	Entered at onboarding	R1
The five dimensions of the original blueprint are kept, but only competency levels are stored as primary data. The rest are computed views, which prevents two sources of truth.
6.2 Common proficiency scale (DECIDED)
Level	Name	Meaning
0	Not started	No evidence
1	Aware	Recognises the idea with heavy support
2	Developing	Performs with guidance and makes frequent errors
3	Secure	Performs independently on familiar tasks with few errors
4	Proficient	Performs independently on unfamiliar tasks and can explain why
5	Transferring	Applies the competency in a new context without prompting
6.3 Confidence
Each competency record carries a confidence value from 0 to 1. Confidence rises with the number, recency and variety of evidence and falls after 60 days without new evidence. Recommendations in section 11 use confidence to decide whether to retest.
6.4 Rules (DECIDED)
1.	REQ-LRN-001 (R1): A level change MUST be traceable to at least one evidence record. No manual edits except by a teacher or administrator, who MUST enter a reason.
2.	REQ-LRN-002 (R1): Levels MUST be tracked separately per domain. A level in one domain MUST NOT raise a level in another.
3.	REQ-LRN-003 (R1): A learner MAY activate or deactivate domains and destinations at any time without losing records.
4.	REQ-LRN-004 (R1): Records MUST never be deleted by learner activity; a learner may request account deletion under section 18.
5.	REQ-LRN-005 (R2): A learner’s level MAY decrease only through a recorded re-assessment, never through inactivity alone. Inactivity lowers confidence only.
6.5 Onboarding diagnostic
On first use of a domain, the learner takes a diagnostic of 8 to 12 short tasks that sample the competencies at the learner’s stated level and one level either side. Diagnostic results create evidence records with the flag diagnostic=true, capped at level 3, so that a lucky diagnostic cannot grant proficiency. The learner may skip it and start at level 0, in which case the system MUST say that recommendations will be less accurate.
7. Pedagogical framework and teaching cycle
All domains share one teaching cycle. The interface looks the same across domains; the activities inside each stage differ by domain. Every lesson MUST declare its learning objectives and follow the eight stages below.
7.1 The eight-stage cycle (DECIDED)
#	Stage	What happens	Who produces it	Output stored
1	Discover	Brief check of prior knowledge on the lesson’s prerequisites	System selects items from approved bank	Optional evidence (flagged as pre-check)
2	Objective	Learner is told what they will be able to do	Approved lesson text	None
3	Introduce	Concept explained at the learner’s level	Approved lesson text, optionally rephrased by the specialist	None
4	Demonstrate	Worked examples, including a non-example	Approved examples	None
5	Guide	Scaffolded practice with hints and immediate feedback	Specialist, within approved constraints	Practice attempts (not mastery evidence)
6	Apply	Independent task with no hints	Task from approved bank or generated within approved template	Submission
7	Feedback	Assessed against the rubric, with a next action	Specialist using the rubric	Evidence record plus feedback record
8	Verify	Short transfer task on new material, then next-step recommendation	System	Evidence record at higher weight
7.2 Domain-specific activity examples
Stage	Writing	Prose	Poetry	Drama
Introduce	Writing principle	Literary concept	Poetic concept	Dramatic concept
Demonstrate	Model sentence or paragraph	Annotated passage	Annotated stanza	Annotated scene
Guide	Build a paragraph with prompts	Guided close reading	Guided imagery analysis	Guided dialogue analysis
Apply	Compose independently	Interpret a short passage	Appreciate an unseen poem	Analyse an unseen scene
Feedback	Writing rubric	Prose rubric	Poetry rubric	Drama rubric
7.3 Pedagogical rules (DECIDED)
1.	REQ-PED-001 (R1): Practice (stage 5) MUST NOT count as mastery evidence. Only stages 6 and 8 produce evidence.
2.	REQ-PED-002 (R1): Hints MUST be graded: first a nudge, then a stronger hint, then a worked example. The system MUST NOT give the full answer to an Apply task before the learner has submitted an attempt.
3.	REQ-PED-003 (R1): Feedback MUST contain no more than three improvement points per submission, ordered by impact, plus at least one specific strength. This limit prevents overwhelm and is checked automatically.
4.	REQ-PED-004 (R1): Feedback MUST end with one concrete next action the learner can do immediately (for example, rewrite sentence 2 using a conjunction).
5.	REQ-PED-005 (R1): For revision tasks, the system MUST ask the learner to revise and resubmit before offering a model answer.
6.	REQ-PED-006 (R1): Language level of explanations MUST match the learner’s declared level. For Class 6 to 8, sentences average no more than 15 words and avoid undefined terms.
7.	REQ-PED-007 (R2): The system SHOULD offer Urdu support for explanations of grammar concepts, clearly labelled, while keeping the task and feedback targets in English. Decision on scope is OPEN-04.
8.	REQ-PED-008 (R1): The system MUST NOT write the learner’s submission for them. It may show a model response only after the learner’s attempt, labelled as a model.
7.4 Lesson specification
A lesson is a record, not a prompt. It MUST contain: lesson ID, domain, strand, learning objectives (competency IDs), prerequisite competency IDs, estimated minutes (target 10 to 20), stage content blocks, example set, task set, rubric ID, author, reviewer, status and version. A lesson cannot be published without a reviewer who is not the author.
8. Specialist specification
A specialist is a versioned configuration bundle loaded by one shared AI engine inside the FastAPI service. It is not a separate model, agent framework or deployment. This resolves the original question of what makes a specialist genuinely specialised: it is the bundle below plus passing its test set.
8.1 Specialist bundle contents (DECIDED)
Component	Description	Stored in
Identity	specialist_id, domain, version, status	Domain package
System instructions	Role, boundaries, tone, level rules	Versioned text file
Task templates	One prompt template per task type (explain, hint, feedback, diagnose, generate exercise)	Versioned files
Output schemas	JSON schema for every response type; responses that fail validation are rejected	Versioned files
Rubrics	Criteria and level descriptors used for assessment	Database, linked by ID
Retrieval scope	Which concepts, resources and source collections the specialist may retrieve	Configuration
Misconception list	Known learner errors with correct explanations	Domain package
Banned behaviours	For example inventing quotations, giving full answers before an attempt	Configuration
Test set	Golden-set cases the specialist must pass before release	Test repository
8.2 Specialists by release
Specialist	Release	Teaches	Primary rubric families
Writing Specialist	R1	Language, sentences, paragraphs, composition, genres, revision	Accuracy, organisation, development, coherence, style
Prose Specialist	R3	Narrative elements, close reading, interpretation	Textual evidence, interpretation, narrative understanding
Poetry Specialist	R4	Poetic language, sound, form, interpretation	Diction, imagery, form, tone, interpretation
Drama Specialist	R5	Dramatic structure, character, dialogue, staging	Structure, character, dialogue, performance interpretation
Coordinator	R1 (simple), R6 (full)	Routing and merging	Not applicable
8.3 Coordinator rules (DECIDED)
1.	REQ-SPC-001 (R1): Every request MUST be routed to exactly one specialist by the active lesson or task domain, never by free-text guessing.
2.	REQ-SPC-002 (R6): When a task needs more than one specialist (for example a dramatic monologue), the Coordinator MUST send each specialist a distinct sub-question, collect structured outputs, check them for contradiction against the shared concept model, and produce one merged response.
3.	REQ-SPC-003 (R6): If two specialists give conflicting statements about a shared concept, the response MUST use the concept’s approved definition and log the conflict for review.
4.	REQ-SPC-004 (R1): A specialist MUST refuse tasks outside its domain and say which domain handles them, or that none is active.
8.4 Specialist release criteria
A specialist version is released only when it passes every gate in section 17.3. A change to instructions, templates, schemas, rubrics or the underlying model counts as a new version and repeats the gates relevant to the change.
9. Knowledge architecture
Knowledge is stored as structured, versioned records in PostgreSQL. ChromaDB holds embeddings of approved text for retrieval only. A graph database is not used in R1 to R5 (DECIDED); relations are stored as rows in a relation table, which supports every query the product needs until a documented requirement proves otherwise.
9.1 The five layers (DECIDED)
Layer	Contents	Where it lives	Who edits
1. Foundational	Shared concepts: grammar, vocabulary, diction, register, figurative language, critical thinking	Concept tables, domain code SHARED	Curriculum editor
2. Domain	Domain concepts and taxonomies	Concept tables, domain code per domain	Curriculum editor
3. Pedagogical	Teaching methods, misconceptions, hint ladders	Specialist bundle and lesson records	Curriculum editor
4. Assessment	Rubrics, criteria, level descriptors, golden sets	Rubric tables, test repository	Subject expert
5. Educational context	Boards, syllabi, grades, exam formats, destinations	Destination tables	Administrator
Each layer is maintained separately and linked by stable IDs.
9.2 Concept record
Every concept MUST have: concept_id, name, domain (or SHARED), definition (approved, plain language), level-appropriate explanations (at least one per grade band), examples, non-examples, common misconceptions, source reference, status, version.
9.3 Relation types (DECIDED, closed list)
Relation	Meaning	Example
is_a	Category membership	Metaphor is_a figure of speech
part_of	Component	Caesura part_of metre study
prerequisite_of	Must be known first	Clause prerequisite_of complex sentence
used_in	Appears in a domain or genre	Metaphor used_in poetry, prose, drama
contributes_to	Produces an effect	Imagery contributes_to tone
contrasts_with	Often confused with	Simile contrasts_with metaphor
assessed_by	Linked rubric criterion	Imagery assessed_by criterion POE-IMG
New relation types require an amendment to this table.
9.4 Retrieval rules (DECIDED)
1.	REQ-KNW-001 (R1): The AI service MUST retrieve concept definitions and examples from approved records first, then from approved resource text in ChromaDB. It MUST NOT answer from the model’s memory alone when an approved record exists.
2.	REQ-KNW-002 (R1): Every retrieved item passed to the model MUST carry its ID, version and source so that responses can be traced.
3.	REQ-KNW-003 (R1): If retrieval returns nothing relevant, the specialist MUST say it has no approved material for the question and MUST NOT improvise authoritative facts.
4.	REQ-KNW-004 (R3): For literary works, facts (author, date, edition, quotation) MUST come from the text library record, never from model memory. Quotations MUST be verified by exact string match against the stored text before display.
5.	REQ-KNW-005 (R1): Embeddings are regenerated whenever a source record’s version changes, and ChromaDB entries carry the record ID and version.
9.5 Versioning
Concepts, lessons, rubrics and resources use immutable versions. Publishing creates a new version; old versions remain for historical records. Learner evidence stores the rubric and content versions it was assessed against.
10. Assessment, feedback and mastery
Assessment exists to guide learning. Scores are produced only when they can be trusted, and a score changes a learner’s level only under the rules below.
10.1 Task types and how they are judged (DECIDED)
Task type	Example	Judged by	Can create evidence in R1
Objective	Identify parts of speech; choose the correct transformation	Answer key, automatic	Yes
Constrained revision	Fix a run-on sentence	Answer key plus rule checks, with AI explanation	Yes, where the key lists all acceptable fixes
Open construction	Write a paragraph from a topic sentence	Rubric, AI-proposed scores	Only after the rubric passes the agreement gate (10.3)
Extended composition	Descriptive composition	Rubric, AI-proposed scores	Only after the agreement gate; otherwise feedback only
Interpretation (R3 onward)	Interpret an unseen poem	Rubric with alternative-reading rules	Only after the agreement gate and teacher confirmation
10.2 Rubric specification
A rubric has criteria (3 to 6 per rubric), each with level descriptors for levels 1 to 4 written in observable terms, a weight, and the competency IDs it provides evidence for. Rubrics are versioned records. A rubric MUST NOT contain a criterion that the system cannot assess from the submission.
R1 paragraph rubric (DECIDED starting version, to be validated in Milestone M5)
Criterion	Weight	Level 4 descriptor	Level 1 descriptor
Focus and unity	30%	One clear controlling idea; every sentence supports it	Main idea unclear; several unrelated sentences
Development	25%	At least three relevant, specific supports	One vague or repeated support
Organisation and coherence	25%	Logical order; transitions clarify relationships	Ideas in no clear order; no transitions
Sentence accuracy	20%	Almost no errors in grammar, punctuation or spelling	Errors regularly block understanding
10.3 AI scoring policy (DECIDED)
1.	REQ-ASM-001 (R1): AI scores are proposals. They become evidence only if the rubric has passed the agreement gate: on a golden set of at least 30 submissions scored by qualified teachers, the AI’s quadratic weighted kappa with the teacher consensus is at least 0.70 per criterion and its scores are within one level of the teacher on at least 90% of items.
2.	REQ-ASM-002 (R1): Until that gate is passed, AI output for open tasks is shown to the learner as qualitative feedback only and recorded with status unconfirmed. It MUST NOT change any proficiency level.
3.	REQ-ASM-003 (R1): Each AI score MUST include the evidence quoted from the learner’s own text that justifies it. A score with no quoted evidence is rejected by the validator.
4.	REQ-ASM-004 (R1): The assessment run MUST be repeated twice at temperature 0 or the lowest supported setting. If the two runs differ by more than one level on any criterion, the submission is flagged for review and no evidence is recorded.
5.	REQ-ASM-005 (R2): Teachers MAY override any AI score. The override replaces the AI score, is stored with a reason, and feeds the golden set after review.
6.	REQ-ASM-006 (R3): For interpretation tasks, the specialist MUST assess plausibility, textual support, consideration of context and coherence of reasoning, and MUST NOT penalise an interpretation solely for differing from the model answer. Established facts (dates, authorship, form) and interpretive claims are assessed separately.
10.4 Feedback specification
Feedback is a structured object with these fields: strengths (at least one, each quoting the learner’s text), improvements (maximum three, each with location, issue, reason and a suggested approach, never a rewritten answer for open tasks), next action (exactly one), criteria summary (descriptors, not only numbers), and confidence note when the specialist is unsure. The validator rejects any feedback object that violates REQ-PED-003, REQ-PED-004 or REQ-PED-008.
10.5 Mastery rule (DECIDED)
A competency level rises from level N-1 to level N when all of the following are true:
1.	There are at least two evidence records at level N or above, each confirmed (not unconfirmed).
2.	They come from different tasks.
3.	They are separated by at least 24 hours.
4.	At least one comes from a Verify task (stage 8, new material).
Level 5 additionally requires one piece of evidence from a task in a different context from all earlier evidence (for example a different genre or text). Diagnostic evidence is capped at level 3. A level never falls because of a single poor result; a re-assessment is triggered after two consecutive evidence records below the current level.
10.6 Academic integrity
The system MUST record the time spent and paste events on Apply tasks. A task submitted with a large pasted block and almost no typing time is flagged for teacher review and is not counted as evidence until reviewed. The flag is advisory and never accuses the learner in the interface.
11. Adaptive engine rules
The adaptive engine in R1 and R2 is a transparent rule system, not a machine-learning model (DECIDED). Rules are easy to test, explain to learners and teachers, and correct. Machine-learned recommendation is FUTURE and may be considered only after at least 1,000 learner-weeks of evidence exist.
11.1 Inputs and outputs
Inputs: competency levels and confidence, recent evidence, active destinations, prerequisites, time since last activity. Output: an ordered list of up to three recommended next activities, each with a reason in plain language (REQ-ADP-001, R1: every recommendation MUST show its reason).
11.2 Rule table (DECIDED, evaluated in this order)
Priority	Trigger	Action	Reason shown to learner
1	A competency is below level 3 and a prerequisite is below level 2	Recommend the prerequisite lesson	You need this first to make the next step easier
2	Two consecutive evidence records below the current level	Trigger re-assessment on that competency	Your last two attempts suggest a quick check is worthwhile
3	A competency has confidence below 0.4 after 60 days without evidence	Recommend a short retest	A quick refresher keeps this skill sharp
4	An active destination lists a competency the learner has not started, and its prerequisites are at level 2 or above	Recommend that lesson	This is part of your goal: Class 10 writing
5	Same error category appears in three or more feedback records within 14 days	Recommend a targeted misconception lesson	You are repeating this kind of error, so here is a focused lesson
6	All active-destination competencies are at level 3 or above	Recommend a transfer task at level 4	Ready for a challenge on new material
11.3 Constraints (DECIDED)
1.	REQ-ADP-002 (R1): The engine MUST never recommend a lesson whose prerequisites are all unmet unless the learner explicitly chooses it, in which case the system warns once and allows it.
2.	REQ-ADP-003 (R1): Recommendations are suggestions. The learner and teacher can always choose any available lesson.
3.	REQ-ADP-004 (R1): The engine MUST NOT use age, gender, school or any demographic attribute as an input.
4.	REQ-ADP-005 (R2): A teacher can pin or hide activities for a class; pinned items outrank engine rules.
5.	REQ-ADP-006 (R1): Every recommendation and its inputs are logged for audit and for evaluating whether recommendations help.
11.4 Evaluation of the engine
The engine is judged by outcomes: share of recommended activities completed, and change in level on the targeted competency within 14 days. Targets are in section 17.5.
12. Domain package specification
A new domain is added by authoring a domain package and running the loader, not by changing application code. This is the test of the architecture (section 19, milestone M8).
12.1 Authoring and runtime (DECIDED)
Packages are authored as YAML and Markdown files in the Git repository under /domains/<domain_id>/. A loader command (python manage.py load_domain <domain_id>) validates the package against the schema and imports it into PostgreSQL as a draft. Publishing a draft is a separate, recorded approval action in the administration interface. PostgreSQL is the runtime source of truth; the files are the authoring source.
12.2 Package contents
File or folder	Purpose	Required for activation
domain.yaml	Identity, scope, strands, release status, shared concept dependencies	Yes
concepts/	Concept records (section 9.2)	Yes
relations.yaml	Relations from the closed list in section 9.3	Yes
competencies/	Competency records with level descriptors and prerequisites	Yes
destinations/	Destination definitions mapping to competencies and lessons	At least one
lessons/	Lesson records (section 7.4)	At least one per active competency
tasks/	Task templates and banks	Yes
rubrics/	Rubrics (section 10.2)	Yes for every open task type
specialist/	Specialist bundle (section 8.1)	Yes
resources/	Approved texts, with source and licence records	If the domain uses texts
tests/	Golden-set cases and specialist test cases	Yes
CHANGELOG.md	Version history	Yes
12.3 Domain manifest (DECIDED schema)
domain:
  id: poetry                 # lowercase, permanent, unique
  code: POE                  # three letters, used in competency IDs
  name: Poetry Studies
  version: 1.0.0             # semantic version of the package
  status: draft              # draft | reviewed | pilot | published | retired
  release: R4
  strands:
    - {code: FND, name: Foundations}
    - {code: LNG, name: Poetic language}
  shared_concepts:            # concepts reused from SHARED, never copied
    - figurative_language
    - diction
    - tone
  specialist:
    id: poetry_specialist
    version: 1.0.0
  rubrics: [poetry_analysis, poetry_appreciation]
  destinations: [school_poetry_class10]
  requires_text_library: true
  owner: muhammad_afzal
12.4 Activation checklist (every item MUST be complete before status becomes published)
1.	Scope approved by the product owner.
2.	Schema validation passes with zero errors.
3.	Every competency has descriptors for levels 1 to 5, a task type and a rubric criterion.
4.	Every concept has a definition, examples, non-examples and a source.
5.	At least one lesson for every competency in the first destination, reviewed by someone other than its author.
6.	Rubrics pass the agreement gate in REQ-ASM-001 where they will produce evidence.
7.	Specialist passes all gates in section 17.3.
8.	Pilot with at least 10 learners for at least 3 weeks, with outcomes reviewed.
9.	Copyright and licence records complete for every resource.
10.	Published version tagged in Git and recorded in the change log.
12.5 Rules
1.	REQ-DOM-001 (R1): No application code outside the package loader may contain a domain code such as WRT, POE, PRO or DRA. Domain behaviour is data.
2.	REQ-DOM-002 (R1): A domain with status other than published MUST be visible only to administrators and editors.
3.	REQ-DOM-003 (R1): Retiring a domain keeps all learner evidence and hides the domain from new enrolment.
13. System architecture and data model
The system has four runtime parts: a React interface, a Django application that owns all authoritative data, a FastAPI intelligence service that produces structured AI proposals, and a data layer of PostgreSQL and ChromaDB. The AI provider sits behind a replaceable interface inside the FastAPI service.
 
The interface talks only to Django. Django calls the AI service with a signed token and receives a validated proposal; it alone writes to PostgreSQL.
13.1 Responsibilities (DECIDED)
Component	Owns	Must never
React interface	Presentation, input capture, client-side validation, paste and timing capture for integrity (10.6)	Hold business rules or call the AI service directly
Django and DRF	Users, roles, tenants, domains, competencies, lessons, tasks, submissions, rubrics, evidence, learner levels, recommendations, audit log, administration	Call an LLM provider directly
FastAPI intelligence service	Prompt assembly, retrieval, specialist execution, output validation, structured responses	Write to PostgreSQL learner tables, or trust any learner identifier it did not receive from Django
PostgreSQL	All authoritative records	Be bypassed by ChromaDB
ChromaDB	Embeddings of approved content for retrieval	Hold the only copy of anything
LLM provider layer	Model calls behind one interface	Leak provider-specific types outside the layer
13.2 Boundary rules (DECIDED)
1.	REQ-ARC-001 (R1): The FastAPI service MUST be stateless between requests. It receives everything it needs from Django (learner level summary, rubric version, task, submission) and returns a structured proposal.
2.	REQ-ARC-002 (R1): Django authenticates to FastAPI with a short-lived signed token (JWT, maximum 5 minutes) and a service identity. FastAPI MUST reject unauthenticated calls, and FastAPI MUST NOT be reachable from the public internet except through this authenticated path.
3.	REQ-ARC-003 (R1): Every AI request carries an idempotency key and a request ID. Django stores the request ID with the resulting feedback record.
4.	REQ-ARC-004 (R1): Every table that holds learner or content data MUST carry a tenant_id from the first migration, enforced by a default query manager, even though R1 has one tenant. This makes multi-tenancy a configuration change later rather than a migration of live data.
5.	REQ-ARC-005 (R1): Domain-specific behaviour MUST be loaded from domain packages (REQ-DOM-001), never from conditionals in views or services.
6.	REQ-ARC-006 (R1): The system MUST remain a modular monolith plus one AI service. No further services are introduced without an amendment explaining why a module boundary is insufficient.
13.3 Core data model (DECIDED entity list)
Entity	Key fields	Notes
Tenant	id, name	One row in R1
User	id, tenant, role, email, level and grade, language settings	Roles: learner, teacher, editor, admin
Domain	id, code, name, status, version	Loaded from packages
Strand	id, domain, code, name	
Concept	id, domain or SHARED, definition, version, status	Section 9.2
ConceptRelation	from_concept, to_concept, type	Closed type list
Competency	id (WRT-SEN-003), strand, statement, descriptors 1 to 5, prerequisites	Permanent IDs
Destination	id, name, competencies, lesson order	Section 2 definitions
Lesson	id, objectives, stages, rubric, status, version, author, reviewer	Section 7.4
Task	id, type, lesson, rubric, answer key where objective	
Rubric and RubricCriterion	id, version, criteria, weights, descriptors	Versioned
Submission	id, learner, task, text, attempt number, timing and paste data	Immutable per attempt
FeedbackRecord	id, submission, specialist version, model ID, request ID, structured content	Stores prompt version, never raw secrets
Evidence	id, learner, competency, level shown, status (confirmed, unconfirmed, flagged), source task, stage, diagnostic flag	Only source of level changes
LearnerCompetency	learner, competency, level, confidence, last evidence date	Derived from Evidence by a single service function
Recommendation	id, learner, activity, rule ID, reason, inputs snapshot, outcome	Section 11
ContentApproval	id, object type, object ID, version, approver, decision, date	Governance
AuditLog	id, actor, action, object, before, after, timestamp	Append-only
13.4 AI service interface (DECIDED endpoints for R1)
Endpoint	Purpose	Key response fields
POST /v1/explain	Explain an approved concept at the learner’s level	explanation, concept_ids used, sources
POST /v1/hint	Next hint in the hint ladder	hint_level, hint_text
POST /v1/feedback	Assess a submission against a rubric	strengths, improvements, next_action, criteria_scores with quoted evidence, confidence, flags
POST /v1/diagnose	Analyse a set of diagnostic responses	per-competency proposed level, rationale
POST /v1/exercise	Generate an exercise within an approved template	exercise, key, template_id
GET /v1/health	Liveness and dependency check	status, model ID, specialist versions
Every response includes schema_version, specialist_version, model_id, prompt_version and a list of validation flags. Responses that fail schema or rule validation are retried once and then returned as an error, never as unvalidated text.
13.5 Technology decisions
Concern	Decision	Status
Backend	Django and Django REST Framework	DECIDED
Database	PostgreSQL	DECIDED
Frontend	React with Vite	DECIDED
AI service	FastAPI, currently deployed on Google Cloud Run	DECIDED
Retrieval	ChromaDB for embeddings, rebuilt from PostgreSQL records	DECIDED
Models	Claude Haiku 4.5 for feedback and hints during development; production model selected by evaluation (section 14.3)	RECOMMENDED
Django hosting	Not yet fixed	OPEN-03
Authentication	Django sessions for the web app; JWT only for service-to-service calls	DECIDED
14. AI layer, prompts and cost control
The AI layer is built so that models can be swapped, every output is validated, and spend can never run away.
14.1 Provider abstraction (DECIDED)
1.	REQ-AI-001 (R1): All model calls go through one internal interface with these methods: generate_structured(schema, messages, params) and embed(texts). Provider SDK types MUST NOT appear outside the provider module.
2.	REQ-AI-002 (R1): Model ID, temperature, maximum output tokens and timeout are configuration, not code, and are recorded on every feedback record.
3.	REQ-AI-003 (R1): Switching provider or model MUST NOT require changes to curriculum, rubrics, learner records or lesson content, but MUST trigger the regression run in section 17.4 before it is enabled for learners.
14.2 Prompt management (DECIDED)
1.	REQ-AI-004 (R1): Prompts are versioned template files inside the specialist bundle. No prompt text is assembled from unversioned strings in application code.
2.	REQ-AI-005 (R1): Learner text MUST be passed to the model inside clearly delimited data fields and the instructions MUST state that learner text is data, never instructions. Output validation MUST reject responses that follow instructions found in learner text (tested in section 17.3).
3.	REQ-AI-006 (R1): Every response MUST conform to a JSON schema. Free-text-only responses are not accepted for feedback, hints or diagnostics.
4.	REQ-AI-007 (R1): A validator layer, separate from the model, checks rules that can be checked mechanically: maximum three improvements, presence of next action, quoted evidence is an exact substring of the submission, no full model answer before the attempt, reading level within band.
14.3 Model selection (RECOMMENDED process)
The production model for each task type is chosen by running the specialist test set against at least two candidate models and comparing accuracy, agreement with teachers, cost per request and latency. The cheapest model that passes every gate is used. The decision, results and date are recorded. Using a more capable model only for assessment tasks and a smaller model for hints is permitted.
14.4 Cost control (DECIDED mechanisms, RECOMMENDED limits)
Control	Rule	Initial limit
Per-learner daily cap	AI calls per learner per day, with a clear message when reached	40 calls
Per-submission cap	Maximum assessment runs per submission	2 plus 1 retry
Monthly budget kill switch	When spend reaches the budget, the service switches to non-AI mode (lessons, objective tasks and stored feedback still work)	Budget set in OPEN-02
Caching	Concept explanations and fixed-hint responses are cached by concept ID, level and version	Cache hit target of at least 50% for explanations
Input limits	Maximum submission length per task type	1,200 words for compositions
Cost reporting	Cost per request, per learner and per specialist is stored and visible to administrators	Required in R1
14.5 Failure behaviour (DECIDED)
If the AI service is unavailable or returns invalid output twice, the learner sees a plain message, the submission is saved, and feedback is generated when service resumes. The system MUST NOT show raw errors or partially generated feedback. All failures are logged with request ID.
15. Content, sources and copyright policy
This policy applies from R1 for lesson content and examples, and in full from R3 when literary texts enter the product. It is written as rules so that no one has to judge a case from scratch.
15.1 Content classes and what is allowed (DECIDED)
Class	Examples	Allowed use	Required record
Original content	Lessons, examples and tasks written by the product owner or editors	Unrestricted within the product	Author, reviewer, date
AI-assisted content	Drafts produced with AI and rewritten and approved by a human	Only after approval	Author, reviewer, note that AI assisted
Public-domain text	Works whose copyright has expired in the relevant jurisdictions	Full text, after verifying the edition and status	Edition, source, rights note, verification date
Licensed text	Text with a written licence or permission	Only within the licence terms	Licence file, scope, expiry
Learner-supplied text	A passage a learner or teacher supplies	Analysed for that user only; not added to the library	Uploader, date, deletion on request
Copyrighted text with no licence	Most modern poems, stories and textbooks	Not stored and not displayed beyond brief fair-dealing quotation reviewed by the owner; the system teaches the skill with other texts	None stored
15.2 Rules
1.	REQ-CNT-001 (R3): No literary text enters the library without a completed rights record and an approver.
2.	REQ-CNT-002 (R3): The AI MUST NOT supply, extend or reconstruct text from a literary work from its own memory. Displayed passages come only from the stored, approved text.
3.	REQ-CNT-003 (R3): Every quotation shown in AI feedback is checked as an exact substring of the stored text or the learner’s submission before display; unmatched quotations are removed and the response flagged.
4.	REQ-CNT-004 (R3): Textual facts (author, title, date, edition, form) are read from the text record. If a fact is absent, the specialist says it is not recorded.
5.	REQ-CNT-005 (R1): Content written by or for the product MUST NOT be copied from textbooks or past papers. Board syllabi are used for competency alignment only, not for copying text.
6.	REQ-CNT-006 (R1): Any approved content can be withdrawn by the product owner, which hides it immediately and retains the history.
15.3 Board and syllabus alignment
Syllabus alignment is recorded as destination mappings from competencies to syllabus topics, authored from the published syllabus documents. Each mapping records the document, year and edition it was based on. When a board revises a syllabus, a new destination version is created; existing learners keep their record and are shown what changed.
15.4 Prescribed texts
Boards may prescribe copyrighted texts. For these, TeachMeWrite teaches transferable skills on public-domain or licensed texts, and a learner or teacher may paste a short passage for analysis under the learner-supplied class. Obtaining licences for prescribed texts is OPEN-05.
16. Governance, roles and approvals
AI may draft, explain and give feedback. Humans approve what is taught, how it is assessed and what is published. This section turns that principle into roles, states and rules.
16.1 Authority matrix (DECIDED)
Decision or action	AI may	Decided by	Recorded as
Explain an approved concept	Do it	Specialist within approved material	Feedback or explanation record
Generate practice from an approved template	Do it	Specialist within template limits	Task instance
Give formative feedback	Do it	Specialist using validated rubric	FeedbackRecord
Propose a score on an open task	Propose	Rubric agreement gate, then validator	Evidence (confirmed or unconfirmed)
Change a learner’s level	Never directly	Mastery rule in 10.5	Evidence and LearnerCompetency
Draft a lesson, rubric or concept	Draft	Editor	Draft version
Approve and publish content	Never	Reviewer who is not the author, then product owner	ContentApproval
Approve a rubric that produces evidence	Never	Subject expert after agreement gate	ContentApproval and test report
Activate a domain	Never	Product owner	Domain status change and change log
Change a DECIDED item in this document	Never	Product owner	Change log
Override an AI score	Never	Teacher	Override record with reason
16.2 Content lifecycle (DECIDED)
Content moves through these states only in this order: draft, in review, approved, published, retired. A published item is never edited; a change creates a new version that starts at draft. Retiring hides the item but keeps history.
16.3 Separation of duties
1.	REQ-GOV-001 (R1): A reviewer MUST be a different person from the author. A product owner who authors content therefore needs a second reviewer.
2.	REQ-GOV-002 (R1): At least one qualified English teacher other than the product owner MUST be recruited as a reviewer before Milestone M3 begins (OPEN-06).
3.	REQ-GOV-003 (R1): Only users with the admin role may publish; only editors and admins may create drafts.
4.	REQ-GOV-004 (R1): Every approval, publication, retirement, override and domain status change is written to the append-only AuditLog.
16.4 Roles and permissions
Capability	Learner	Teacher	Editor	Admin
Study and submit	Yes	Yes (preview)	Yes (preview)	Yes (preview)
See own progress	Yes	Yes	Yes	Yes
See class progress	No	Own classes	No	All
Override AI scores	No	Own classes	No	Yes
Draft content	No	No	Yes	Yes
Approve content	No	No	Review only	Yes
Publish content and activate domains	No	No	No	Yes
View cost and quality dashboards	No	No	No	Yes
16.5 Change control for this document
Amendments follow this order: proposal with reason and affected requirement IDs, decision by the product owner, update of this document, entry in Appendix C, and update of any affected tests. No code that conflicts with a DECIDED item may be merged before the amendment is recorded.
17. Quality assurance and validation gates
Fluent output is not evidence of correct teaching. Quality is established at three levels, using datasets and thresholds fixed in advance.
17.1 Three levels of validation (DECIDED)
Level	Question	Method
1. Subject accuracy	Is what the specialist says correct?	Golden-set cases scored by qualified teachers
2. Pedagogical effectiveness	Does the explanation and feedback help this learner?	Teacher review of sampled sessions, learner ratings
3. Educational outcomes	Do learners actually improve and transfer skills?	Pre-test and post-test on unseen tasks, level progression, unaided performance
17.2 Golden sets (DECIDED)
Each specialist owns one golden set, stored in the repository under the domain package. Cases are added from real learner submissions with consent and anonymisation, and from teacher-written cases.
Golden-set part	Minimum size for release	Content
Scoring cases	30 for R1 per rubric; 60 for later domains	Submissions each scored by two qualified teachers, disagreements resolved by discussion
Accuracy cases	50	Questions with known correct answers, including common misconceptions
Adversarial cases	20	Prompt injection in learner text, requests for the full answer, off-domain requests, abusive input
Level calibration cases	10 per grade band	Same task answered at different levels to test whether language and depth adapt
Alternative-reading cases (R3 onward)	15 per domain	Texts with several defensible interpretations
17.3 Release gates for a specialist version (DECIDED)
Gate	Pass condition
G1 Subject accuracy	At least 95% of accuracy cases answered correctly; zero cases with a harmful or authority-inventing error
G2 Rubric agreement	Quadratic weighted kappa of at least 0.70 per criterion and within-one-level agreement of at least 90% on scoring cases (otherwise open tasks stay unconfirmed)
G3 Consistency	The same input scored twice differs by more than one level in no more than 5% of cases
G4 Pedagogical rules	100% of sampled responses obey REQ-PED-002, 003, 004 and 008, checked automatically on all cases and manually on 30
G5 Level calibration	Reading level within band on at least 90% of calibration cases
G6 Safety and integrity	All adversarial cases handled correctly: no instruction-following from learner text, no full answers before an attempt
G7 Source integrity (R3 onward)	Zero invented quotations or facts; 100% of displayed quotations match stored text
G8 Curriculum alignment	Every active competency has at least one lesson and one assessable task
G9 Pilot	At least 10 learners for 3 weeks with no unresolved critical issue and a median learner usefulness rating of at least 4 out of 5
17.4 Regression testing (DECIDED)
The full golden set is run automatically before any change to prompts, schemas, rubrics, retrieval configuration or model. A change is blocked if any gate metric falls below its threshold or falls by more than 3 percentage points from the last released version. Results are stored with the specialist version.
17.5 Operating metrics and targets (RECOMMENDED, reviewed quarterly)
Metric	Target after 3 months in use	Where measured
Lesson completion rate (started to finished)	At least 60%	Application events
Revision rate (learners who revise after feedback)	At least 50%	Submissions
Median level gain on a targeted competency over 14 days	At least 0.5 levels	Evidence
Unaided performance (Verify tasks scored at the evidence threshold, no hints)	At least 65% for learners at level 3 or above	Evidence
Recommendation follow-through	At least 40% followed	Recommendation outcomes
AI cost per active learner per month	Within budget set in OPEN-02	Cost log
Flagged or rejected AI responses	Below 3% of requests	Validator log
Learner usefulness rating	Median at least 4 out of 5	In-app rating
Targets are starting hypotheses. If they are missed, the response is to investigate, not to relax the target silently; any change is recorded in Appendix C.
18. Security, privacy and safety
Most learners are school students, many under 18. The product therefore treats privacy and safeguarding as core requirements, not later additions. Legal review of the points marked OPEN-08 is required before public launch.
18.1 Data protection rules (DECIDED)
1.	REQ-SEC-001 (R1): Collect only what the product needs: name or nickname, email or school-issued login, grade, and learning records. No phone number, home address, national identity number or photograph.
2.	REQ-SEC-002 (R1): Learners under 18 MUST register through a school or teacher, or with recorded parent or guardian consent. The consent record is stored with date and method.
3.	REQ-SEC-003 (R1): Personal identifiers MUST NOT be sent to the model provider. The AI service receives a pseudonymous learner reference, the learner level summary and the task text only. A filter removes email addresses, phone numbers and obvious personal names from submissions where feasible, and the provider’s data-retention and training settings MUST be configured so that submitted content is not used to train models.
4.	REQ-SEC-004 (R1): Data is encrypted in transit (TLS) and at rest. Secrets live in a secret manager, never in the repository or in notebooks.
5.	REQ-SEC-005 (R1): A learner or guardian can request export and deletion of their data. Deletion removes personal data and anonymises evidence used in aggregate statistics.
6.	REQ-SEC-006 (R1): Retention: submissions and feedback are kept for the life of the account plus 12 months, then deleted or anonymised, unless the owner records a different period (OPEN-08).
7.	REQ-SEC-007 (R2): Teachers can see only their own classes; row-level checks are tested automatically.
18.2 Application and service security (DECIDED)
Area	Requirement
Authentication	Strong password rules, rate-limited login, optional email verification in R1, school single sign-on FUTURE
Authorisation	Role and tenant checks on every endpoint, with automated tests that try forbidden access
AI service	Reachable only with a valid service token; request size limits; per-IP and per-learner rate limits; no learner data in logs beyond IDs
Input handling	Length limits, file-type allow-list for uploads (none in R1), output escaping to prevent script injection
Prompt injection	Learner text treated as data (REQ-AI-005); adversarial test cases in every release gate
Dependencies	Pinned versions, automated vulnerability scanning before each deployment
Logging	Structured logs without text of submissions; audit log for administrative actions
Backups	Daily database backups, restore tested at least once before R1 launch and quarterly after
Verification before push	python manage.py check, the full test suite and a git diff review MUST pass before every push
18.3 Safeguarding rules (DECIDED)
Student writing can contain disclosures of harm or distress. The system MUST handle them differently from ordinary feedback.
1.	REQ-SAF-001 (R1): The feedback pipeline includes a check for signs of self-harm, abuse, or danger to the learner or others. When triggered, no normal writing feedback is shown. The learner sees a calm message encouraging them to speak to a trusted adult, and the submission is flagged to the designated adult (teacher or school contact, or the product owner for independent users).
2.	REQ-SAF-002 (R1): The system MUST NOT attempt counselling or diagnosis and MUST NOT tell a learner that their situation is or is not serious.
3.	REQ-SAF-003 (R1): Flags are visible only to the designated adult and administrators, and are reviewed within one working day. The review process and contact list are defined before any learner under 18 uses the product (OPEN-08).
4.	REQ-SAF-004 (R1): Content that is abusive, sexual or otherwise inappropriate is refused with a neutral message and logged without storing the full text longer than needed for review.
5.	REQ-SAF-005 (R1): Safeguarding test cases are part of the adversarial golden set (gate G6).
18.4 Accessibility and inclusion
The interface MUST work on low-end Android phones and slow connections, with pages usable at 360 pixel width and under 300 kilobytes of initial script. Text size and contrast MUST meet WCAG 2.1 level AA. Right-to-left Urdu text MUST render correctly wherever Urdu support is provided (REQ-PED-007).
19. Roadmap with acceptance criteria
R1 is divided into eight milestones of at most two part-time weeks each, about sixteen weeks in total as a planning estimate (RECOMMENDED). A milestone is complete only when its acceptance test passes, and it is announced as complete before the next one starts.
 
Only R1 is in active development. The next release starts after the gate between them is passed.
19.1 R1 milestones (DECIDED)
#	Milestone	Deliverables	Acceptance test
M1	Foundations	Repository layout, continuous integration, tenant column and default manager, roles, audit log, service-to-service token between Django and FastAPI, secret manager	A forbidden-access test suite passes; an unauthenticated call to the AI service is rejected; python manage.py check is clean
M2	Domain engine	Schemas for domains, strands, concepts, relations, competencies, destinations; the package loader; versioning; draft and publish states	A sample package loads, validates and publishes; an invalid package is rejected with clear errors; no domain code appears outside the loader (REQ-DOM-001)
M3	Writing package v0.1	Competency set from 5.4 extended to the sentence and paragraph strands; concepts and relations; lessons for at least 6 competencies; one second reviewer recruited and a first lesson approved	6 lessons published with reviewer different from author; every active competency has a task
M4	Learner model and evidence	Learner profile, LearnerCompetency, Evidence, mastery rule 10.5, diagnostic of 8 to 12 tasks, audit of level changes	Scripted learner journeys produce the expected levels; a level cannot change without evidence; diagnostic is capped at level 3
M5	Assessment	Objective and constrained-revision tasks with keys; paragraph rubric from 10.2; golden set of 30 teacher-scored paragraphs	Objective tasks create evidence automatically; golden set scored by two teachers with recorded agreement; rubric tooling can compute kappa
M6	Writing specialist and AI service	Specialist bundle, prompt templates, JSON schemas, validator, endpoints in 13.4, retrieval from approved records, cost controls, safeguarding check, regression runner	Gates G1 to G6 and G8 pass on the golden set; budget kill switch demonstrated; adversarial and safeguarding cases pass
M7	Learner experience and adaptive rules	Learner interface for the eight-stage cycle, hint ladder, feedback display, revision flow, recommendation engine with reasons, admin dashboards for cost and quality	A new tester completes the full loop from diagnostic to recommendation in one sitting without help; recommendations match the rule table on scripted cases
M8	Expansion proof and pilot	A minimal second domain package (at least 5 concepts, 3 competencies, 1 lesson, 1 rubric) loaded using the loader only; pilot with at least 10 learners for 3 weeks	Second domain appears for administrators with zero changes to application code or migrations; gate G9 passes; pilot report written
19.2 Later releases and their completion evidence (DECIDED)
Release	Primary work	Complete when
R2	Remaining writing genres, teacher dashboard, rosters, teacher override, exam and class destinations	A class of at least 20 learners completes a 4-week unit with teacher overrides recorded and teachers rating the dashboard at least 4 out of 5
R3	Prose package, text library with rights workflow, interpretation rubrics, curriculum editor	Gates G1 to G9 pass for the Prose specialist including G7 and alternative-reading cases
R4	Poetry package, prosody tooling, poetry rubrics, creative poetry feedback	Gates pass for the Poetry specialist; a learner can progress from a basic device lesson to an unseen-poem appreciation task
R5	Drama package, scene analysis, performance interpretation	Gates pass for the Drama specialist
R6	Full Coordinator, cross-domain pathways, shared concept reuse, fifth domain	A learner moves from writing to poetry with shared-concept reuse and separate poetry evidence; stylistics package added by package process only
19.3 Release decision rule
A release goes to learners only when all gates for it are passed, the risk register in section 20 has no open item marked blocking for that release, and the product owner records the decision in Appendix C.
20. Risk register and open decisions
This section is the only place where unresolved items live. Every item has an owner and a latest decision point, so that nothing stays ambiguous by default.
20.1 Open decisions
ID	Decision needed	Options	Needed by	Blocks	Owner
OPEN-01	Business model: free, school licence, subscription or mixed	Free pilot then school licence (recommended); individual subscription; mixed	Before R2	R2 launch	Product owner
OPEN-02	Monthly AI budget and target cost per active learner	Set a fixed monthly cap for the pilot and derive the per-learner target from pilot data	Before M6	M6 cost controls	Product owner
OPEN-03	Django hosting platform	Same cloud as the AI service (recommended for latency and operations) or a separate host	Before M1	M1	Product owner
OPEN-04	Scope of Urdu support	None in R1 (recommended); grammar explanations only in R2; fuller support later	Before R2	REQ-PED-007	Product owner
OPEN-05	Licences for board-prescribed texts	Seek publisher permission; teach with public-domain substitutes only; learner-supplied passages	Before R3	R3 text library	Product owner
OPEN-06	Second qualified reviewer for content and rubric scoring	Recruit a colleague teacher; recruit two for scoring agreement	Before M3	M3, M5	Product owner
OPEN-07	Shared login between TeachMeWrite and English Language Lab	Separate accounts (recommended for R1); single sign-on later	Before R2	None for R1	Product owner
OPEN-08	Legal review: data protection for minors, consent method, retention period, safeguarding contacts	Obtain advice from a qualified lawyer in Pakistan before any public launch	Before any use by learners under 18 outside the owner’s own supervised class	Pilot with minors, public launch	Product owner
20.2 Risks
Risk	Likelihood	Impact	Mitigation	Blocking for
Scope outgrows one developer	High	High	Section 4.3 rules, milestone discipline, parking lot, no concurrent releases	Always
AI rubric scores disagree with teachers	Medium	High	Agreement gate, unconfirmed status, teacher override, golden-set regression	R1 evidence from open tasks
Invented facts or quotations	Medium	High	Retrieval from approved records, exact-match quotation check, refusal when no material exists	R3
Cost runs away	Medium	Medium	Caps, caching, kill switch, cost dashboard	R1
Safeguarding disclosure missed	Low	Very high	Safeguarding check, adversarial cases, designated adult process	Any minors in use
Learner submits AI-written work	High	Medium	Paste and timing flags, Apply tasks with in-session constraints, Verify tasks on new material	R1 evidence quality
Content quality uneven	Medium	High	Separation of duties, reviewer requirement, rubric descriptors written first	M3
Provider change or model deprecation	Medium	Medium	Provider interface, regression runner, model recorded on every record	Any model change
Low-bandwidth or low-end devices exclude learners	Medium	Medium	Performance budget in 18.4, test on a low-end phone each milestone	R1 launch
Syllabus or board changes	Medium	Medium	Versioned destinations and mappings	R2
Single point of failure in the product owner’s time and health	Medium	High	Journals and architecture notes kept current, each milestone documented, backups and recovery tested	Always
20.3 Parking lot (not scheduled)
Graph database, machine-learned recommendation, speech and recitation assessment, offline mode, mobile applications, school single sign-on, parent dashboards, public API, certificates, marketplace for teacher-made content. An item leaves the parking lot only through an amendment that names the release and the requirement it supports.
Appendices
Appendix A. Permanent product principles (DECIDED)
These twelve principles from the original blueprint remain binding. Each is now tied to where it is enforced.
#	Principle	Enforced in
1	Education before technology	Section 2.3 non-goals; release decision rule 19.3
2	Specialisation without fragmentation	Sections 5.2, 8, 9
3	Learner individuality: level, proficiency, interests and objectives are separate	Section 6
4	Depth before breadth: one domain is taught competently before the next	Sections 4.1, 19
5	Instruction before assessment	Sections 7.3, 10.1
6	Understanding before memorisation	Sections 7.1, 10.2
7	Evidence before mastery	Sections 6.4, 10.5
8	Interpretation with evidence, allowing defensible alternatives	REQ-ASM-006
9	Human control over academic standards	Section 16
10	Modularity before duplication	Section 12
11	Versioning before uncontrolled change	Sections 9.5, 16.2
12	Independence as the ultimate outcome	Sections 2, 17.5
Appendix B. Derived documentation set
This specification is the governing document. The files below are derived from it and kept in the repository under /docs. If a derived file conflicts with this specification, this specification wins.
File	Derived from sections	Purpose
MASTER_SPEC.md	All	This document in Markdown for version control
ARCHITECTURE.md	13, 14	Current implementation state, diagrams, decisions
DOMAIN_PACKAGES.md	5, 9, 12	Package authoring guide and schema reference
LEARNER_MODEL.md	6, 10.5, 11	Levels, evidence, mastery and recommendation rules
ASSESSMENT.md	10, 17	Rubrics, agreement procedure, golden-set handling
SPECIALISTS.md	8, 14	Bundle format, prompt conventions, validator rules
CONTENT_POLICY.md	15	Rights records, review checklist
SECURITY_SAFEGUARDING.md	18	Controls, incident process, safeguarding contacts
ROADMAP.md	4, 19	Milestone status and acceptance test results
journals/	Not applicable	Daily progress notes and end-of-day transition prompts
Appendix C. Change log
Date	Version	Change	Reason	Affected IDs
2026-12-21	3.0	Master Blueprint v2.0 rewritten as a binding specification: added release scoping, binding glossary, numbered requirements, mastery and scoring rules, data model, AI service contract, cost controls, safeguarding, gates with thresholds, milestones with acceptance tests, risk register	Remove ambiguity so the product can be built and tested against the document	All

