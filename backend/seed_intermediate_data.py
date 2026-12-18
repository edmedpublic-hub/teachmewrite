#!/usr/bin/env python
"""Seed data for TeachMeWrite Learning System - INTERMEDIATE tier."""
import os
import django
from django.db import models

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'writing_mastery_project.settings')
django.setup()

from lessons.models import Unit, Lesson, LessonUnit, QuestionBank

print('🌱 Seeding INTERMEDIATE tier curriculum...')
print('=' * 50)

# ============================================
# GET OR CREATE UNIT
# ============================================

unit, created = Unit.objects.get_or_create(
    title="Intermediate Sentence Structure",
    defaults={
        'tier': 'INTERMEDIATE',
        'description': """Master compound and complex sentences, clauses, and conditionals.
This unit builds on the BASIC tier's simple sentence structure.""",
        'order': 1,
        'is_active': True
    }
)
if created:
    print(f"✅ Created Unit: {unit.title}")
else:
    print(f"📚 Unit exists: {unit.title}")

# ============================================
# LESSONS (5, tier INTERMEDIATE, order 1-5)
# ============================================

lessons_data = [
    {
        'title': "Compound Sentences",
        'order': 1,
        'description': "Learn to join two independent clauses with coordinating conjunctions.",
        'teaching_content': """
<h2>Understanding Compound Sentences</h2>
<p>A <strong>compound sentence</strong> joins two independent clauses (each can stand alone) with a coordinating conjunction: <strong>and, but, or, so, for, nor, yet</strong>.</p>
<h3>Key Points:</h3>
<ul>
    <li>Two independent clauses + a coordinating conjunction + a comma before the conjunction</li>
    <li><strong>and</strong> adds, <strong>but</strong> contrasts, <strong>or</strong> offers a choice, <strong>so</strong> shows a result</li>
    <li>Each clause has its own subject and verb</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li>She was tired, <strong>but</strong> she finished her homework.</li>
    <li>He studied hard, <strong>so</strong> he passed the exam.</li>
    <li>I wanted to go, <strong>but</strong> it was raining.</li>
</ul>
""",
    },
    {
        'title': "Complex Sentences",
        'order': 2,
        'description': "Learn to combine an independent clause with a dependent clause using subordinating conjunctions.",
        'teaching_content': """
<h2>Understanding Complex Sentences</h2>
<p>A <strong>complex sentence</strong> has one independent clause and one or more dependent clauses, joined by a subordinating conjunction: <strong>because, although, when, if, since, while, until, so that</strong>.</p>
<h3>Key Points:</h3>
<ul>
    <li>A dependent clause cannot stand alone -- it depends on the main clause</li>
    <li>The subordinating conjunction shows the relationship (time, cause, condition, contrast)</li>
    <li>If the dependent clause comes first, use a comma</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li>She laughed <strong>because</strong> he told a joke.</li>
    <li><strong>Although</strong> it was late, we kept working.</li>
    <li>I will call you <strong>when</strong> I arrive.</li>
</ul>
""",
    },
    {
        'title': "Adjective Clauses",
        'order': 3,
        'description': "Learn to modify nouns with relative pronouns (who, which, that, whose, where, when).",
        'teaching_content': """
<h2>Understanding Adjective Clauses</h2>
<p>An <strong>adjective clause</strong> (relative clause) modifies a noun. It begins with a relative pronoun (<strong>who, whom, whose, which, that</strong>) or a relative adverb (<strong>where, when</strong>).</p>
<h3>Key Points:</h3>
<ul>
    <li><strong>who</strong> -- for people; <strong>which</strong> -- for things; <strong>that</strong> -- for people or things</li>
    <li><strong>whose</strong> -- possession; <strong>where</strong> -- a place; <strong>when</strong> -- a time</li>
    <li>The clause follows the noun it modifies</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li>The man <strong>who</strong> lives next door is a doctor.</li>
    <li>The woman <strong>whose</strong> car broke down called for help.</li>
    <li>The house <strong>where</strong> I grew up is still standing.</li>
</ul>
""",
    },
    {
        'title': "Adverb Clauses",
        'order': 4,
        'description': "Learn to modify verbs with clauses of time, cause, condition, and contrast.",
        'teaching_content': """
<h2>Understanding Adverb Clauses</h2>
<p>An <strong>adverb clause</strong> modifies a verb and answers when, why, or under what condition. It begins with a subordinating conjunction.</p>
<h3>Key Points:</h3>
<ul>
    <li>Time: <strong>when, while, after, before, until</strong></li>
    <li>Cause: <strong>because, since</strong>; Purpose: <strong>so that</strong></li>
    <li>Condition: <strong>if, unless</strong>; Contrast: <strong>although, though</strong></li>
</ul>
<h3>Examples:</h3>
<ul>
    <li>She left early <strong>because</strong> she was tired.</li>
    <li><strong>After</strong> the bell rang, the students left.</li>
    <li>He ran fast <strong>so that</strong> he could catch the bus.</li>
</ul>
""",
    },
    {
        'title': "Conditional Sentences",
        'order': 5,
        'description': "Learn the first, second, and third conditional forms.",
        'teaching_content': """
<h2>Understanding Conditional Sentences</h2>
<p>A <strong>conditional sentence</strong> has an if-clause (the condition) and a main clause (the result).</p>
<h3>Key Points:</h3>
<ul>
    <li><strong>First conditional</strong> (real): if + present simple, will + verb</li>
    <li><strong>Second conditional</strong> (unreal present): if + past simple, would + verb</li>
    <li><strong>Third conditional</strong> (unreal past): if + past perfect, would have + past participle</li>
</ul>
<h3>Examples:</h3>
<ul>
    <li><strong>If it rains</strong>, I will stay home. (first)</li>
    <li><strong>If I were rich</strong>, I would travel. (second)</li>
    <li><strong>If I had studied harder</strong>, I would have passed. (third)</li>
</ul>
""",
    },
]

lesson_objects = []
for ld in lessons_data:
    lesson, created = Lesson.objects.get_or_create(
        title=ld['title'],
        defaults={
            'tier': 'INTERMEDIATE',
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
# QUESTIONS (40, 8 per unit)
# ============================================

questions_by_lesson = {
    "Compound Sentences": [
        {"type": "MCQ", "difficulty": 2, "question": 'Which conjunction correctly joins these two sentences? "She was tired." "She finished her homework."', "options": ["but", "and", "because", "although"], "correct": "but", "tags": ["conjunction", "compound"], "explanation": '"but" shows contrast: she was tired, but she finished anyway.'},
        {"type": "MCQ", "difficulty": 2, "question": "Which sentence is a compound sentence?", "options": ["The boy ran.", "The boy ran and the girl walked.", "The boy who ran was fast.", "Running fast, the boy won."], "correct": "The boy ran and the girl walked.", "tags": ["compound", "identification"], "explanation": 'A compound sentence joins two independent clauses with a coordinating conjunction.'},
        {"type": "MCQ", "difficulty": 2, "question": 'What is the coordinating conjunction in: "He studied hard, so he passed the exam"?', "options": ["hard", "so", "passed", "the"], "correct": "so", "tags": ["conjunction", "compound"], "explanation": '"so" is a coordinating conjunction showing result.'},
        {"type": "IDENTIFY", "difficulty": 2, "question": 'Identify the coordinating conjunction in: "I wanted to go, but it was raining."', "options": None, "correct": "but", "tags": ["conjunction", "compound"], "explanation": '"but" joins the two independent clauses and shows contrast.'},
        {"type": "IDENTIFY", "difficulty": 2, "question": 'Identify the two independent clauses joined in: "She sings, and he plays the guitar."', "options": None, "correct": "She sings, and he plays the guitar.", "tags": ["compound", "identification"], "explanation": 'The two independent clauses are "She sings" and "he plays the guitar", joined by "and".'},
        {"type": "JUMBLE", "difficulty": 2, "question": 'Rearrange into a compound sentence: "rained / the match / it / was / cancelled / so". End your answer with a period.', "options": None, "correct": "It rained, so the match was cancelled.", "tags": ["compound", "jumble"], "explanation": '"so" joins the cause "It rained" and the result "the match was cancelled".'},
        {"type": "JUMBLE", "difficulty": 2, "question": 'Rearrange into a compound sentence: "wanted / he / but / he / stayed / to leave / home". End your answer with a period.', "options": None, "correct": "He wanted to leave, but he stayed home.", "tags": ["compound", "jumble"], "explanation": '"but" shows contrast between wanting to leave and staying home.'},
        {"type": "COMPLETION", "difficulty": 2, "question": 'Complete the compound sentence with the correct conjunction: "She was hungry, ___ she made a sandwich."', "options": None, "correct": "so", "tags": ["conjunction", "compound"], "explanation": '"so" shows the result of being hungry.'},
    ],
    "Complex Sentences": [
        {"type": "MCQ", "difficulty": 2, "question": "Which sentence is a complex sentence?", "options": ["She laughed.", "She laughed and he cried.", "She laughed because he told a joke.", "She laughed loudly."], "correct": "She laughed because he told a joke.", "tags": ["complex", "identification"], "explanation": "A complex sentence has one independent clause and one dependent clause."},
        {"type": "MCQ", "difficulty": 2, "question": 'What is the subordinating conjunction in: "Although it was late, we kept working"?', "options": ["late", "we", "Although", "working"], "correct": "Although", "tags": ["conjunction", "complex"], "explanation": '"Although" introduces the dependent clause "Although it was late".'},
        {"type": "MCQ", "difficulty": 2, "question": 'Which part of "When the bell rang, the students left" is the dependent clause?', "options": ["the students left", "When the bell rang", "the bell", "rang"], "correct": "When the bell rang", "tags": ["clause", "complex"], "explanation": '"When the bell rang" cannot stand alone -- it depends on the main clause.'},
        {"type": "IDENTIFY", "difficulty": 2, "question": 'Identify the subordinating conjunction in: "I will call you when I arrive."', "options": None, "correct": "when", "tags": ["conjunction", "complex"], "explanation": '"when" introduces the dependent clause "when I arrive".'},
        {"type": "IDENTIFY", "difficulty": 2, "question": 'Identify the dependent clause in: "Because she was tired, she went to bed early."', "options": None, "correct": "Because she was tired", "tags": ["clause", "complex"], "explanation": '"Because she was tired" is the dependent clause.'},
        {"type": "JUMBLE", "difficulty": 2, "question": 'Rearrange into a complex sentence: "arrived / we / when / started / he / dinner". End your answer with a period.', "options": None, "correct": "When he arrived, we started dinner.", "tags": ["complex", "jumble"], "explanation": '"When he arrived" is the dependent clause; "we started dinner" is the main clause.'},
        {"type": "JUMBLE", "difficulty": 2, "question": 'Rearrange into a complex sentence: "she / because / passed / studied / she / the exam". End your answer with a period.', "options": None, "correct": "She passed the exam because she studied.", "tags": ["complex", "jumble"], "explanation": '"because she studied" is the dependent clause explaining why she passed.'},
        {"type": "COMPLETION", "difficulty": 2, "question": 'Complete the complex sentence with the correct subordinating conjunction: "He stayed home ___ he was sick."', "options": None, "correct": "because", "tags": ["conjunction", "complex"], "explanation": '"because" introduces the reason -- the dependent clause "because he was sick".'},
    ],
    "Adjective Clauses": [
        {"type": "MCQ", "difficulty": 3, "question": 'What is the relative pronoun in: "The book that I read was interesting"?', "options": ["book", "that", "read", "interesting"], "correct": "that", "tags": ["relative-pronoun", "adjective-clause"], "explanation": '"that" introduces the adjective clause "that I read" modifying "book".'},
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence contains an adjective clause?", "options": ["The man is tall.", "The man who lives next door is a doctor.", "The man ran quickly.", "The man and the woman left."], "correct": "The man who lives next door is a doctor.", "tags": ["adjective-clause", "identification"], "explanation": '"who lives next door" is an adjective clause modifying "The man".'},
        {"type": "MCQ", "difficulty": 3, "question": 'Which relative pronoun correctly completes: "The woman ___ car broke down called for help"?', "options": ["who", "whom", "whose", "which"], "correct": "whose", "tags": ["relative-pronoun", "adjective-clause"], "explanation": '"whose" shows possession -- the car belongs to the woman.'},
        {"type": "IDENTIFY", "difficulty": 2, "question": 'Identify the adjective clause in: "The house where I grew up is still standing."', "options": None, "correct": "where I grew up", "tags": ["adjective-clause", "identification"], "explanation": '"where I grew up" modifies "The house".'},
        {"type": "IDENTIFY", "difficulty": 2, "question": 'Identify the relative pronoun in: "The student who won the prize is my sister."', "options": None, "correct": "who", "tags": ["relative-pronoun", "adjective-clause"], "explanation": '"who" introduces the adjective clause "who won the prize" modifying "student".'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a sentence with an adjective clause: "is / who / my teacher / the man / standing there". End your answer with a period.', "options": None, "correct": "The man who is standing there is my teacher.", "tags": ["adjective-clause", "jumble"], "explanation": '"who is standing there" is the adjective clause modifying "the man".'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a sentence with an adjective clause: "I / which / the movie / bought / was boring / watched". End your answer with a period.', "options": None, "correct": "The movie which I watched was boring.", "tags": ["adjective-clause", "jumble"], "explanation": '"which I watched" is the adjective clause modifying "the movie".'},
        {"type": "COMPLETION", "difficulty": 3, "question": 'Complete the adjective clause with the correct relative pronoun: "The boy ___ won the race is my cousin."', "options": None, "correct": "who", "tags": ["relative-pronoun", "adjective-clause"], "explanation": '"who" refers to a person (the boy) and introduces the adjective clause.'},
    ],
    "Adverb Clauses": [
        {"type": "MCQ", "difficulty": 3, "question": 'What type of adverb clause is: "She left early because she was tired"?', "options": ["time", "cause", "condition", "contrast"], "correct": "cause", "tags": ["adverb-clause", "types"], "explanation": '"because she was tired" gives the reason (cause).'},
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence contains an adverb clause of time?", "options": ["He ate a sandwich.", "After the bell rang, the students left.", "The book on the table is mine.", "She is a good singer."], "correct": "After the bell rang, the students left.", "tags": ["adverb-clause", "time"], "explanation": '"After the bell rang" tells when -- an adverb clause of time.'},
        {"type": "MCQ", "difficulty": 3, "question": 'Which conjunction correctly completes the adverb clause: "I will help you ___ you ask"?', "options": ["because", "if", "although", "until"], "correct": "if", "tags": ["adverb-clause", "condition"], "explanation": '"if" introduces a condition -- the adverb clause "if you ask".'},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the adverb clause in: "He ran fast so that he could catch the bus."', "options": None, "correct": "so that he could catch the bus", "tags": ["adverb-clause", "purpose"], "explanation": '"so that he could catch the bus" tells the purpose of running.'},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the subordinating conjunction in: "Until you finish your homework, you cannot go out."', "options": None, "correct": "Until", "tags": ["adverb-clause", "time"], "explanation": '"Until" introduces the adverb clause "Until you finish your homework".'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a sentence with an adverb clause: "the lights / when / turned off / I / was reading / they". End your answer with a period.', "options": None, "correct": "When the lights turned off, I was reading.", "tags": ["adverb-clause", "jumble"], "explanation": '"When the lights turned off" is an adverb clause of time.'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a sentence with an adverb clause: "we / although / went / was raining / it / outside". End your answer with a period.', "options": None, "correct": "Although it was raining, we went outside.", "tags": ["adverb-clause", "jumble"], "explanation": '"Although it was raining" is an adverb clause of contrast.'},
        {"type": "COMPLETION", "difficulty": 3, "question": 'Complete the adverb clause with the correct conjunction: "___ she was tired, she finished the essay."', "options": None, "correct": "Although", "tags": ["adverb-clause", "contrast"], "explanation": '"Although" introduces a contrast -- she was tired but finished anyway.'},
    ],
    "Conditional Sentences": [
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence is a first conditional (real condition)?", "options": ["If it rains, I would stay home.", "If it rains, I will stay home.", "If it rained, I would stay home.", "If it had rained, I would have stayed home."], "correct": "If it rains, I will stay home.", "tags": ["conditional", "first-conditional"], "explanation": "A first conditional uses present simple + will for a real, likely condition."},
        {"type": "MCQ", "difficulty": 3, "question": 'Which conditional form is: "If I had studied harder, I would have passed"?', "options": ["first", "second", "third", "zero"], "correct": "third", "tags": ["conditional", "third-conditional"], "explanation": "A third conditional uses past perfect + would have for an unreal past situation."},
        {"type": "MCQ", "difficulty": 3, "question": "Which sentence is a second conditional (unreal present)?", "options": ["If I am rich, I will travel.", "If I were rich, I would travel.", "If I had been rich, I would have travelled.", "If I was rich, I travel."], "correct": "If I were rich, I would travel.", "tags": ["conditional", "second-conditional"], "explanation": "A second conditional uses past simple (were) + would for an imaginary situation."},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the conditional clause in: "If you heat water, it boils."', "options": None, "correct": "If you heat water", "tags": ["conditional", "zero-conditional"], "explanation": '"If you heat water" is the conditional clause of a zero conditional (general truth).'},
        {"type": "IDENTIFY", "difficulty": 3, "question": 'Identify the main clause in: "If I had more time, I would learn another language."', "options": None, "correct": "I would learn another language", "tags": ["conditional", "second-conditional"], "explanation": '"I would learn another language" is the main clause; "If I had more time" is the condition.'},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a conditional sentence: "will / if / we / go / it / does not rain / outside". End your answer with a period.', "options": None, "correct": "If it does not rain, we will go outside.", "tags": ["conditional", "first-conditional", "jumble"], "explanation": "A first conditional: present simple in the if-clause, will in the main clause."},
        {"type": "JUMBLE", "difficulty": 3, "question": 'Rearrange into a conditional sentence: "would / if / buy / I / that car / I / had / money". End your answer with a period.', "options": None, "correct": "If I had money, I would buy that car.", "tags": ["conditional", "second-conditional", "jumble"], "explanation": "A second conditional: past simple in the if-clause, would in the main clause."},
        {"type": "COMPLETION", "difficulty": 3, "question": 'Complete the conditional sentence: "If she ___ harder, she would pass the test."', "options": None, "correct": "studied", "tags": ["conditional", "second-conditional"], "explanation": "A second conditional uses past simple (studied) in the if-clause."},
    ],
}

total_questions = 0
for lesson_title, questions in questions_by_lesson.items():
    lesson = Lesson.objects.filter(title=lesson_title, tier='INTERMEDIATE').first()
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
print(f'New INTERMEDIATE questions created: {total_questions}')
print(f'Units: {Unit.objects.count()}')
print(f'Lessons: {Lesson.objects.filter(tier="INTERMEDIATE").count()}')
print(f'LessonUnits: {LessonUnit.objects.count()}')
print(f'Questions: {QuestionBank.objects.count()}')
print('DONE: INTERMEDIATE seed complete')
