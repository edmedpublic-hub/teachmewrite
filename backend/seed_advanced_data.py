#!/usr/bin/env python
"""Seed data for TeachMeWrite Learning System - ADVANCED tier."""
import os
import django
from django.db import models

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'writing_mastery_project.settings')
django.setup()

from lessons.models import Unit, Lesson, LessonUnit, QuestionBank

print('🌱 Seeding ADVANCED tier curriculum...')
print('=' * 50)

# ============================================
# GET OR CREATE UNIT
# ============================================

unit, created = Unit.objects.get_or_create(
    title="Advanced Sentence Structure",
    defaults={
        'tier': 'ADVANCED',
        'description': """Master the passive voice, reported speech, relative clauses with prepositions, inversion, and advanced punctuation. This unit builds on the INTERMEDIATE tier's clauses and conditionals.""",
        'order': 1,
        'is_active': True
    }
)
if created:
    print(f"✅ Created Unit: {unit.title}")
else:
    print(f"📚 Unit exists: {unit.title}")

# ============================================
# LESSONS (5, tier ADVANCED, order 1-5)
# ============================================

lessons_data = [
    {
        'title': "Passive Voice",
        'order': 1,
        'description': "Learn the passive construction (be + past participle) and when to use it.",
        'teaching_content': """
<h2>Understanding the Passive Voice</h2>
<p>The <strong>passive voice</strong> makes the object of the action the subject of the sentence. It is formed with <strong>be + past participle</strong>: <em>The meal was cooked by the chef.</em></p>
<h3>Key Points:</h3>
<ul>
    <li>Active: The chef cooked the meal. &rarr; Passive: The meal was cooked by the chef.</li>
    <li>The passive is <strong>be</strong> (am/is/are/was/were/been) + the <strong>past participle</strong> (cooked, written, sung).</li>
    <li>The <strong>agent</strong> (the doer) is introduced by <strong>by</strong> and can be omitted when it is unknown or unimportant.</li>
    <li>Use the passive when the action matters more than the doer, or when the doer is unknown.</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li>The bridge <strong>was built</strong> in 1990.</li>
    <li>The letter <strong>was written</strong> by Ali.</li>
    <li>The window <strong>was broken</strong> by the storm.</li>
</ul>
""",
    },
    {
        'title': "Reported Speech",
        'order': 2,
        'description': "Learn indirect speech, tense backshift, and reporting verbs.",
        'teaching_content': """
<h2>Understanding Reported Speech</h2>
<p><strong>Reported speech</strong> (indirect speech) reports what someone said without quoting their exact words. The tense usually <strong>backshifts</strong> one step into the past.</p>
<h3>Key Points:</h3>
<ul>
    <li>Present &rarr; past: "I am tired" &rarr; He said that he <strong>was</strong> tired.</li>
    <li>Will &rarr; would: "I will call" &rarr; He said he <strong>would</strong> call.</li>
    <li>Can &rarr; could; have/has &rarr; had; past simple &rarr; past perfect.</li>
    <li>Reporting verbs: <strong>said</strong> (no object: said that...), <strong>told</strong> (takes a person: told me that...), <strong>asked</strong> (for requests/questions).</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li>"I am tired." &rarr; She said that she <strong>was</strong> tired.</li>
    <li>"I will call you tomorrow." &rarr; He said he <strong>would</strong> call me the next day.</li>
    <li>The teacher <strong>asked</strong> us to be quiet.</li>
</ul>
""",
    },
    {
        'title': "Relative Clauses with Prepositions",
        'order': 3,
        'description': "Learn relative clauses with a preposition before the relative pronoun.",
        'teaching_content': """
<h2>Relative Clauses with Prepositions</h2>
<p>In a <strong>relative clause</strong>, a preposition can come before the relative pronoun (<strong>preposition + which/whom</strong>): <em>The book about which I told you.</em></p>
<h3>Key Points:</h3>
<ul>
    <li>Formal: preposition + relative pronoun &mdash; <strong>about which</strong>, <strong>to whom</strong>, <strong>in which</strong>.</li>
    <li><strong>to whom</strong> / <strong>with whom</strong> &mdash; for people; <strong>about which</strong> / <strong>in which</strong> &mdash; for things.</li>
    <li><strong>Variation note:</strong> both the formal form (preposition before the pronoun: <em>The city in which I live</em>) and the less formal form (preposition at the end: <em>The city which I live in</em>) are acceptable English. The <strong>formal form</strong> is the standard for formal writing and examinations.</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li>The book <strong>about which</strong> I told you is interesting.</li>
    <li>The person <strong>to whom</strong> I spoke was kind.</li>
    <li>The house <strong>in which</strong> we live is old.</li>
</ul>
""",
    },
    {
        'title': "Inversion",
        'order': 4,
        'description': "Learn inverted word order for emphasis after negative adverbs.",
        'teaching_content': """
<h2>Understanding Inversion</h2>
<p><strong>Inversion</strong> reverses the normal subject&ndash;verb order for emphasis. After a negative adverb at the start of the sentence (<strong>never, hardly, rarely, seldom, not only, no sooner</strong>), the auxiliary comes before the subject.</p>
<h3>Key Points:</h3>
<ul>
    <li>Negative adverb + auxiliary + subject + verb: <strong>Never have I</strong> seen such a sight.</li>
    <li><strong>Not only did he win</strong>, but he also broke the record.</li>
    <li><strong>Hardly had she left</strong> when the phone rang.</li>
    <li>The auxiliary (have, had, did, is, was) moves before the subject.</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li><strong>Never have I</strong> seen such a sight.</li>
    <li><strong>Not only did he win</strong>, but he also broke the record.</li>
    <li><strong>Hardly had she left</strong> when the phone rang.</li>
</ul>
""",
    },
    {
        'title': "Advanced Punctuation",
        'order': 5,
        'description': "Learn the semicolon, colon, dash, and their standard uses.",
        'teaching_content': """
<h2>Advanced Punctuation</h2>
<p>Beyond the period, comma, and question mark: the <strong>semicolon</strong>, the <strong>colon</strong>, and the <strong>dash</strong>.</p>
<h3>Key Points:</h3>
<ul>
    <li><strong>Semicolon (;)</strong> joins two independent clauses without a conjunction: <em>I was tired; I went to bed.</em></li>
    <li><strong>Colon (:)</strong> introduces a list or an explanation: <em>She brought three things: bread, milk, and eggs.</em></li>
    <li><strong>Dash (&mdash;)</strong> sets off an explanation or an aside: <em>She was late &mdash; the traffic was terrible.</em></li>
    <li><strong>Variation note:</strong> when a coordinating conjunction (<em>and, but, so</em>...) joins two independent clauses, the <strong>standard is a comma before the conjunction</strong> (<em>I was tired, so I went to bed</em>). A semicolon before a conjunction is a rare, stylistically marked choice; the comma is the standard.</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li><strong>I was tired; I went to bed.</strong></li>
    <li>She brought three things<strong>:</strong> bread, milk, and eggs.</li>
    <li>She was late <strong>&mdash;</strong> the traffic was terrible.</li>
</ul>
""",
    },
]

lesson_objects = []
for ld in lessons_data:
    lesson, created = Lesson.objects.get_or_create(
        title=ld['title'],
        defaults={
            'tier': 'ADVANCED',
            'description': ld['description'],
            'content': ld['teaching_content'],
            'order': ld['order'],
            'is_published': True,
            'xp_reward': 10,
            'estimated_duration_minutes': 15,
            'required_mastery_score': 100,
        }
    )
    if created:
        print(f"✅ Created Lesson: {lesson.title}")
    else:
        print(f"📚 Lesson exists: {lesson.title}")
    lesson_objects.append(lesson)

# ============================================
# LESSON UNITS
# ============================================

for i, lesson in enumerate(lesson_objects, 1):
    lu, created = LessonUnit.objects.get_or_create(
        unit=unit,
        lesson=lesson,
        defaults={
            'order': i,
            'teaching_content': lesson.content,
            'examples': '["Example sentence 1", "Example sentence 2"]',
            'practice_pass_threshold': 70,
            'test_pass_threshold': 80,
            'max_practice_attempts': 5,
        }
    )
    if created:
        print(f"  ✅ Created LessonUnit: {lesson.title}")
    else:
        print(f"  📚 LessonUnit exists: {lesson.title}")

# ============================================
# QUESTIONS (40, 8 per unit, v3 -- one-defensible-answer standard)
# ============================================

questions_by_lesson = {
    "Passive Voice": [
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence is in the passive voice?", "options": ["The chef cooked the meal.", "The meal was cooked by the chef.", "The chef is cooking the meal.", "The chef has cooked the meal."], "correct": "The meal was cooked by the chef.", "tags": ["passive", "voice"], "explanation": 'The passive voice uses "be + past participle" (was cooked) and makes the object the subject.'},
        {"type": "MCQ", "difficulty": 3, "question": 'What is the passive form of: "They built the bridge in 1990"?', "options": ["The bridge built in 1990.", "The bridge was built in 1990.", "The bridge is built in 1990.", "The bridge has built in 1990."], "correct": "The bridge was built in 1990.", "tags": ["passive", "transformation"], "explanation": "The passive of a past-tense active sentence: was/were + past participle (was built)."},
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence correctly uses the passive voice?", "options": ["The letter was wrote by Ali.", "The letter was written by Ali.", "The letter was write by Ali.", "The letter was writing by Ali."], "correct": "The letter was written by Ali.", "tags": ["passive", "participle"], "explanation": 'The past participle of "write" is "written" -- was written.'},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the passive voice verb in: "The song was sung by the choir."', "options": None, "correct": "was sung", "tags": ["passive", "identification"], "explanation": '"was sung" is the passive construction -- be (was) + past participle (sung).'},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the agent (the doer) in: "The window was broken by the storm."', "options": None, "correct": "the storm", "tags": ["passive", "agent"], "explanation": 'The agent is introduced by "by" -- "the storm" did the breaking.'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a passive sentence: "was / the / painted / house / by / my father". End your answer with a period.', "options": None, "correct": "The house was painted by my father.", "tags": ["passive", "jumble"], "explanation": "Passive: subject (The house) + be (was) + past participle (painted) + by-agent (my father)."},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a passive sentence: "were / the / invited / students / to the ceremony". End your answer with a period.', "options": None, "correct": "The students were invited to the ceremony.", "tags": ["passive", "jumble"], "explanation": "Passive: subject (The students) + were + past participle (invited)."},
        {"type": "COMPLETION", "difficulty": 3, "question": 'Complete the passive sentence with the correct participle: "The essay was ___ by the teacher."', "options": None, "correct": "checked", "tags": ["passive", "participle"], "explanation": '"checked" is the past participle -- "was checked" is the passive.'},
    ],
    "Reported Speech": [
        {"type": "MCQ", "difficulty": 3, "question": 'She said, "I am tired." Which is the correct reported speech?', "options": ["She said that she is tired.", "She said that she was tired.", "She said that she will be tired.", "She said that she were tired."], "correct": "She said that she was tired.", "tags": ["reported-speech", "backshift"], "explanation": 'The present tense "am" backshifts to the past tense "was" in reported speech.'},
        {"type": "MCQ", "difficulty": 3, "question": 'He said, "I will call you tomorrow." Which is the correct reported speech?', "options": ["He said that he will call me tomorrow.", "He said that he would call me the next day.", "He said that he calls me the next day.", "He said that he would called me the next day."], "correct": "He said that he would call me the next day.", "tags": ["reported-speech", "backshift"], "explanation": '"will" backshifts to "would", and "tomorrow" becomes "the next day".'},
        {"type": "MCQ", "difficulty": 3, "question": 'Which reporting verb is correct: "She ___ me that the bus was late"?', "options": ["said", "told", "spoke", "says"], "correct": "told", "tags": ["reported-speech", "reporting-verb"], "explanation": '"told" takes a person object ("told me"); "said" would need "to me".'},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the reporting verb in: "The teacher asked us to be quiet."', "options": None, "correct": "asked", "tags": ["reported-speech", "reporting-verb"], "explanation": '"asked" is the reporting verb that introduces the reported request.'},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the backshifted verb in: "He said that he had finished the work."', "options": None, "correct": "had finished", "tags": ["reported-speech", "backshift"], "explanation": '"had finished" is the past perfect -- the backshift of "finished" or "have finished".'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a reported-speech sentence: "said / she / she / that / could / swim". End your answer with a period.', "options": None, "correct": "She said that she could swim.", "tags": ["reported-speech", "jumble"], "explanation": '"could" is the backshift of "can" in the reported statement.'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a reported-speech sentence: "told / he / he / was / that / busy / me". End your answer with a period.', "options": None, "correct": "He told me that he was busy.", "tags": ["reported-speech", "jumble"], "explanation": '"told me" + "that he was busy" -- the past "was" is the backshift of "am/is".'},
        {"type": "COMPLETION", "difficulty": 3, "question": 'Complete the reported speech with the correct backshifted verb: "She said that she ___ a doctor."', "options": None, "correct": "was", "tags": ["reported-speech", "backshift"], "explanation": '"was" is the backshift of "is" in reported speech.'},
    ],
    "Relative Clauses with Prepositions": [
        {"type": "MCQ", "difficulty": 4, "question": "Which sentence correctly uses a preposition with a relative pronoun?", "options": ["The book which I told you about.", "The book about which I told you.", "The book which about I told you.", "The book I told you about which."], "correct": "The book about which I told you.", "tags": ["relative-clause", "preposition"], "explanation": 'Formal relative clause: preposition + relative pronoun ("about which").'},
        {"type": "MCQ", "difficulty": 4, "question": 'Which relative pronoun completes: "The person ___ I spoke is my teacher"?', "options": ["to whom", "to who", "whom to", "which to"], "correct": "to whom", "tags": ["relative-clause", "preposition"], "explanation": '"to whom" -- the preposition "to" + the relative pronoun "whom" (for a person).'},
        {"type": "MCQ", "difficulty": 4, "question": 'Which relative pronoun correctly completes: "The city ___ I live is beautiful"?', "options": ["in which", "which", "in that", "that"], "correct": "in which", "tags": ["relative-clause", "preposition"], "explanation": '"in which" -- the preposition "in" + the relative pronoun "which". The formal form places the preposition before the pronoun.'},
        {"type": "IDENTIFY", "difficulty": 4, "question": 'Identify the preposition + relative pronoun in: "The friend with whom I travelled is a doctor."', "options": None, "correct": "with whom", "tags": ["relative-clause", "preposition"], "explanation": '"with whom" -- the preposition "with" + the relative pronoun "whom".'},
        {"type": "IDENTIFY", "difficulty": 4, "question": 'Identify the relative pronoun in: "The topic about which we argued was controversial."', "options": None, "correct": "which", "tags": ["relative-clause", "preposition"], "explanation": '"which" is the relative pronoun referring to "the topic".'},
        {"type": "JUMBLE", "difficulty": 4, "question": 'Rearrange into a sentence with a preposition + relative pronoun: "the book / about / I / told / which / you". End your answer with a period.', "options": None, "correct": "The book about which I told you.", "tags": ["relative-clause", "preposition", "jumble"], "explanation": '"about which I told you" is the formal relative clause modifying "the book".'},
        {"type": "JUMBLE", "difficulty": 4, "question": 'Rearrange into a sentence with a preposition + relative pronoun: "the person / to / I / spoke / whom / was kind". End your answer with a period.', "options": None, "correct": "The person to whom I spoke was kind.", "tags": ["relative-clause", "preposition", "jumble"], "explanation": '"to whom I spoke" is the relative clause modifying "the person".'},
        {"type": "IDENTIFY", "difficulty": 4, "question": 'Identify the preposition + relative pronoun in: "The house in which we live is old."', "options": None, "correct": "in which", "tags": ["relative-clause", "preposition"], "explanation": '"in which" -- the preposition "in" + the relative pronoun "which" modifying "The house".'},
    ],
    "Inversion": [
        {"type": "MCQ", "difficulty": 4, "question": "Which sentence is correctly inverted for emphasis?", "options": ["Never I have seen such a sight.", "Never have I seen such a sight.", "Never I seen such a sight.", "I have never seen such a sight."], "correct": "Never have I seen such a sight.", "tags": ["inversion", "word-order"], "explanation": 'After the negative adverb "Never" at the start, the auxiliary "have" comes before the subject "I".'},
        {"type": "MCQ", "difficulty": 4, "question": "Which sentence correctly uses inversion?", "options": ["Not only he did win, but he also broke the record.", "Not only did he win, but he also broke the record.", "Not only he won, but he also broke the record.", "Not only did he won, but he also broke the record."], "correct": "Not only did he win, but he also broke the record.", "tags": ["inversion", "word-order"], "explanation": '"Not only" at the start triggers inversion: did + subject + base verb (did he win).'},
        {"type": "MCQ", "difficulty": 4, "question": "Which sentence is correctly inverted?", "options": ["Hardly she had left when the phone rang.", "Hardly had she left when the phone rang.", "Hardly she left when the phone rang.", "Hardly has she left when the phone rang."], "correct": "Hardly had she left when the phone rang.", "tags": ["inversion", "word-order"], "explanation": '"Hardly" at the start triggers inversion: had + subject + past participle.'},
        {"type": "IDENTIFY", "difficulty": 4, "question": 'Identify the inverted auxiliary in: "Never have I seen such a sight."', "options": None, "correct": "have", "tags": ["inversion", "identification"], "explanation": '"have" is the auxiliary that moves before the subject in inversion.'},
        {"type": "IDENTIFY", "difficulty": 4, "question": 'Identify the subject in: "Not only did he win, but he also broke the record."', "options": None, "correct": "he", "tags": ["inversion", "identification"], "explanation": '"he" is the subject, placed after the inverted auxiliary "did".'},
        {"type": "JUMBLE", "difficulty": 4, "question": 'Rearrange into an inverted sentence: "never / I / have / such / seen / a sight". End your answer with a period.', "options": None, "correct": "Never have I seen such a sight.", "tags": ["inversion", "jumble"], "explanation": '"Never" + auxiliary "have" + subject "I" + past participle "seen".'},
        {"type": "JUMBLE", "difficulty": 4, "question": 'Rearrange into an inverted sentence: "only / not / did / he / win / but / he / also / broke / the record". End your answer with a period.', "options": None, "correct": "Not only did he win, but he also broke the record.", "tags": ["inversion", "jumble"], "explanation": '"Not only" + "did" + subject "he" + base verb "win".'},
        {"type": "COMPLETION", "difficulty": 4, "question": 'Complete the inverted sentence with the correct auxiliary: "Hardly ___ she left when the phone rang."', "options": None, "correct": "had", "tags": ["inversion", "word-order"], "explanation": '"Hardly" at the start triggers inversion: "had" before the subject "she".'},
    ],
    "Advanced Punctuation": [
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence correctly uses a semicolon?", "options": ["I was tired, I went to bed.", "I was tired; I went to bed.", "I was tired; and I went to bed.", "I was tired I went to bed."], "correct": "I was tired; I went to bed.", "tags": ["punctuation", "semicolon"], "explanation": 'A semicolon joins two independent clauses without a conjunction: "I was tired; I went to bed."'},
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence correctly uses a colon?", "options": ["She brought three things: bread, milk, and eggs.", "She brought three things, bread, milk, and eggs.", "She brought three things; bread, milk, and eggs.", "She brought three things bread, milk, and eggs."], "correct": "She brought three things: bread, milk, and eggs.", "tags": ["punctuation", "colon"], "explanation": 'A colon introduces a list -- "three things: bread, milk, and eggs".'},
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence uses the dash correctly?", "options": ["She was late -- the traffic was terrible.", "She was late, the traffic was terrible.", "She was late; the traffic was terrible.", "She was late the traffic was terrible."], "correct": "She was late -- the traffic was terrible.", "tags": ["punctuation", "dash"], "explanation": "A dash (or em dash) can set off an explanation or a strong aside."},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the punctuation mark: "I wanted to go, but I was too tired."', "options": None, "correct": "comma", "tags": ["punctuation", "comma"], "explanation": 'A comma separates the two independent clauses before the coordinating conjunction "but".'},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the punctuation mark: "She had one goal: to win."', "options": None, "correct": "colon", "tags": ["punctuation", "colon"], "explanation": "The colon introduces the explanation of the goal."},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a sentence with a semicolon: "I / was / tired; / I / went / to / bed". End your answer with a period.', "options": None, "correct": "I was tired; I went to bed.", "tags": ["punctuation", "semicolon", "jumble"], "explanation": '"I was tired; I went to bed" -- the semicolon joins the two independent clauses.'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a sentence with a colon: "three things / she / brought / : / bread / milk / eggs". End your answer with a period.', "options": None, "correct": "She brought three things: bread, milk, eggs.", "tags": ["punctuation", "colon", "jumble"], "explanation": 'The colon introduces the list after "three things".'},
        {"type": "COMPLETION", "difficulty": 3, "question": 'Complete the sentence with the correct punctuation mark: "She had one goal___ to win the race."', "options": None, "correct": ":", "tags": ["punctuation", "colon"], "explanation": 'A colon introduces the explanation "to win the race".'},
    ],
}

total_questions = 0
for lesson_title, questions in questions_by_lesson.items():
    lesson = Lesson.objects.filter(title=lesson_title, tier='ADVANCED').first()
    if not lesson:
        print(f'  ⚠️ Lesson not found: {lesson_title}')
        continue
    lesson_unit = LessonUnit.objects.filter(lesson=lesson, unit=unit).first()
    if not lesson_unit:
        print(f'  ⚠️ LessonUnit not found: {lesson_title}')
        continue
    for q in questions:
        question, created = QuestionBank.objects.get_or_create(
            lesson_unit=lesson_unit,
            question_text=q['question'],
            defaults={
                'question_type': q['type'],
                'difficulty': q['difficulty'],
                'correct_answer': q['correct'],
                'options': q.get('options'),
                'explanation': q['explanation'],
                'tags': q['tags'],
                'is_active': True,
            }
        )
        if created:
            total_questions += 1
print(f'New ADVANCED questions created: {total_questions}')
print(f'Units: {Unit.objects.count()}')
print(f'Lessons: {Lesson.objects.filter(tier="ADVANCED").count()}')
print(f'LessonUnits: {LessonUnit.objects.count()}')
print(f'Questions: {QuestionBank.objects.count()}')
print('DONE: ADVANCED seed complete')
