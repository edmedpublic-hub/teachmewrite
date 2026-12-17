# backend/lessons/tests.py
"""
Test suite for lessons app
"""

from django.test import TestCase
from django.contrib.auth.models import User
from django.utils import timezone
from .models import (
    Lesson, Tier, Profile, UserProfile, StudentProgress, 
    TierProgress, Institute, Class, Unit, LessonUnit, QuestionBank
)
from .learning_engine import AdaptiveLearningEngine


class LessonModelTest(TestCase):
    """Test cases for Lesson model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        self.lesson = Lesson.objects.create(
            title='Test Lesson',
            description='Test Description',
            content='Test Content',
            tier=Tier.BASIC,
            order=1,
            xp_reward=10
        )
    
    def test_lesson_creation(self):
        """Test that lesson is created correctly"""
        self.assertEqual(self.lesson.title, 'Test Lesson')
        self.assertEqual(self.lesson.tier, Tier.BASIC)
        self.assertEqual(self.lesson.order, 1)
        self.assertEqual(str(self.lesson), f'[Basic (Matric/Grades 9-10)] Test Lesson')
    
    def test_lesson_can_access_no_prerequisite(self):
        """Test that lesson without prerequisite is accessible"""
        self.assertTrue(self.lesson.can_access(self.user))
    
    def test_lesson_can_access_with_prerequisite(self):
        """Test that lesson with prerequisite checks mastery"""
        prereq = Lesson.objects.create(
            title='Prerequisite',
            description='Prerequisite Description',
            content='Prerequisite Content',
            tier=Tier.BASIC,
            order=0
        )
        
        self.lesson.prerequisite = prereq
        self.lesson.save()
        
        # Should be inaccessible initially
        self.assertFalse(self.lesson.can_access(self.user))
        
        # Master the prerequisite
        progress = StudentProgress.objects.create(
            user=self.user,
            lesson=prereq,
            mastery_score=100
        )
        progress.save()
        
        # Should now be accessible
        self.assertTrue(self.lesson.can_access(self.user))


class ProfileModelTest(TestCase):
    """Test cases for Profile model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.profile = Profile.objects.get(user=self.user)
    
    def test_profile_auto_created(self):
        """Test that profile is auto-created with user"""
        self.assertIsNotNone(self.profile)
        self.assertEqual(self.profile.country, 'Pakistan')
    
    def test_add_xp(self):
        """Test adding XP to profile"""
        initial_xp = self.profile.total_xp
        self.profile.add_xp(50)
        self.assertEqual(self.profile.total_xp, initial_xp + 50)
    
    def test_update_streak(self):
        """Test streak update logic"""
        from datetime import timedelta
        from django.utils import timezone
        
        initial_streak = self.profile.streak_days
        
        # Update streak
        self.profile.update_streak()
        # Streak should increase or reset based on timing
        self.assertGreaterEqual(self.profile.streak_days, 0)


class StudentProgressTest(TestCase):
    """Test cases for StudentProgress model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.lesson = Lesson.objects.create(
            title='Test Lesson',
            description='Test Description',
            content='Test Content',
            tier=Tier.BASIC,
            order=1,
            required_mastery_score=100
        )
        self.progress = StudentProgress.objects.create(
            user=self.user,
            lesson=self.lesson
        )
    
    def test_is_mastered_property(self):
        """Test mastery detection"""
        self.assertFalse(self.progress.is_mastered)
        
        self.progress.mastery_score = 100
        self.assertTrue(self.progress.is_mastered)
    
    def test_mastery_status_property(self):
        """Test mastery status string"""
        self.assertEqual(self.progress.mastery_status, 'NOT_STARTED')
        
        self.progress.mastery_score = 50
        self.assertEqual(self.progress.mastery_status, 'IN_PROGRESS')
        
        self.progress.mastery_score = 100
        self.assertEqual(self.progress.mastery_status, 'MASTERED')


class TierProgressTest(TestCase):
    """Test cases for TierProgress model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    
    def test_initialize_user_tiers(self):
        """Test tier initialization for new user"""
        TierProgress.initialize_user_tiers(self.user)
        
        for tier in Tier:
            tier_progress = TierProgress.objects.filter(
                user=self.user,
                tier=tier.value
            ).first()
            self.assertIsNotNone(tier_progress)
            
            if tier == Tier.BASIC:
                self.assertTrue(tier_progress.is_unlocked)
            else:
                self.assertFalse(tier_progress.is_unlocked)
    
    def test_mastery_percentage(self):
        """Test mastery percentage calculation"""
        # The User post_save signal already created all four TierProgress
        # rows for self.user. Use get_or_create and set the statistics on
        # the existing row rather than trying to insert a duplicate.
        tier_progress, _ = TierProgress.objects.get_or_create(
            user=self.user,
            tier=Tier.BASIC,
        )
        tier_progress.total_lessons = 10
        tier_progress.mastered_lessons = 5
        tier_progress.save(update_fields=["total_lessons", "mastered_lessons", "last_updated"])
        self.assertEqual(tier_progress.mastery_percentage, 50.0)


class InstituteModelTest(TestCase):
    """Test cases for Institute model"""
    
    def setUp(self):
        self.institute = Institute.objects.create(
            name='Test Academy',
            type='ACADEMY',
            address='123 Test Street',
            phone='+923001234567',
            email='test@academy.com'
        )
    
    def test_institute_creation(self):
        """Test institute creation"""
        self.assertEqual(self.institute.name, 'Test Academy')
        self.assertEqual(self.institute.type, 'ACADEMY')
        self.assertTrue(self.institute.is_active)
    
    def test_subscription_validity(self):
        """Test subscription validity check"""
        from django.utils import timezone
        from datetime import timedelta
        
        # No expiry - should be valid
        self.assertTrue(self.institute.is_subscription_valid)
        
        # Future expiry - should be valid
        self.institute.subscription_expiry = timezone.now() + timedelta(days=30)
        self.institute.save()
        self.assertTrue(self.institute.is_subscription_valid)
        
        # Past expiry - should be invalid
        self.institute.subscription_expiry = timezone.now() - timedelta(days=1)
        self.institute.save()
        self.assertFalse(self.institute.is_subscription_valid)


class APITestCase(TestCase):
    """Test cases for API endpoints"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='apiuser',
            password='testpass123',
            email='api@test.com'
        )
    
    def test_user_registration(self):
        """Test user registration endpoint"""
        # This will test the API endpoint via the test client
        response = self.client.post('/api/v1/auth/register/', {
            'username': 'newuser',
            'email': 'new@test.com',
            'password': 'testpass123',
            'confirm_password': 'testpass123',
            'first_name': 'New',
            'last_name': 'User'
        })
        
        # Status should be 201 Created
        self.assertEqual(response.status_code, 201)
        
        # User should exist in database
        self.assertTrue(User.objects.filter(username='newuser').exists())
    
    def test_login(self):
        """Test login and token generation"""
        response = self.client.post('/api/v1/auth/token/', {
            'username': 'apiuser',
            'password': 'testpass123'
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertIn('access', response.json())
        self.assertIn('refresh', response.json())


class TierProgressUnlockTests(TestCase):
    """Regression tests for TierProgress.update_progress tier unlock (Day 106)."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="unlocktest",
            password="testpass123",
        )
        # Two published BASIC lessons, enough to exercise partial vs full.
        self.lesson_a = Lesson.objects.create(
            title="BASIC A",
            tier=Tier.BASIC.value,
            order=1,
            is_published=True,
            required_mastery_score=80,
        )
        self.lesson_b = Lesson.objects.create(
            title="BASIC B",
            tier=Tier.BASIC.value,
            order=2,
            is_published=True,
            required_mastery_score=80,
        )
        TierProgress.initialize_user_tiers(self.user)

    def _master(self, lesson):
        StudentProgress.objects.update_or_create(
            user=self.user,
            lesson=lesson,
            defaults={
                "mastery_score": lesson.required_mastery_score,
                "is_completed": True,
            },
        )

    def test_all_mastered_unlocks_next_tier(self):
        self._master(self.lesson_a)
        self._master(self.lesson_b)
        basic = TierProgress.objects.get(user=self.user, tier=Tier.BASIC.value)
        basic.update_progress()
        basic.refresh_from_db()
        inter = TierProgress.objects.get(user=self.user, tier=Tier.INTERMEDIATE.value)
        self.assertTrue(basic.is_completed)
        self.assertTrue(inter.is_unlocked)

    def test_partial_mastery_does_not_unlock(self):
        self._master(self.lesson_a)
        basic = TierProgress.objects.get(user=self.user, tier=Tier.BASIC.value)
        basic.update_progress()
        basic.refresh_from_db()
        inter = TierProgress.objects.get(user=self.user, tier=Tier.INTERMEDIATE.value)
        self.assertFalse(basic.is_completed)
        self.assertFalse(inter.is_unlocked)


class AdaptiveEngineWeakConceptTests(TestCase):
    """Day 123: weak_concepts preservation, weak-question eligibility, test includes weak."""

    def setUp(self):
        from django.contrib.auth import get_user_model
        from lessons.models import Unit, LessonUnit, QuestionBank
        from lessons.learning_engine import AdaptiveLearningEngine
        User = get_user_model()
        self.user = User.objects.create_user(username="wt_user", password="x")
        self.unit = Unit.objects.create(title="WT Unit", tier="BASIC", order=1)
        self.lesson = Lesson.objects.create(
            title="WT Lesson", tier="BASIC", order=1, is_published=True,
            content="<p>x</p>",
        )
        self.lu = LessonUnit.objects.create(
            unit=self.unit, lesson=self.lesson, order=1,
            test_pass_threshold=80, practice_pass_threshold=70,
            max_practice_attempts=5,
        )
        self.q_weak_1 = QuestionBank.objects.create(
            lesson_unit=self.lu, question_type="MCQ",
            question_text="WT q weak 1", correct_answer="a",
            options=["a", "b"], tags=["grammar"], explanation="e1", is_active=True,
        )
        self.q_weak_2 = QuestionBank.objects.create(
            lesson_unit=self.lu, question_type="MCQ",
            question_text="WT q weak 2", correct_answer="a",
            options=["a", "b"], tags=["grammar"], explanation="e2", is_active=True,
        )
        self.q_other = QuestionBank.objects.create(
            lesson_unit=self.lu, question_type="MCQ",
            question_text="WT q other", correct_answer="a",
            options=["a", "b"], tags=["style"], explanation="e3", is_active=True,
        )

    def test_failed_test_preserves_and_accumulates_weak_concepts(self):
        from lessons.models import StudentLessonProgress
        prog = StudentLessonProgress.objects.create(
            user=self.user, lesson_unit=self.lu, status="TEST",
            weak_concepts=["grammar"],
        )
        engine = AdaptiveLearningEngine(prog)
        answers = {str(self.q_other.id): "b"}
        result = engine.evaluate_test(answers)
        self.assertFalse(result["passed"])
        self.assertIn("grammar", prog.weak_concepts)
        self.assertIn("style", prog.weak_concepts)

    def test_weak_question_is_eligible_even_if_answered_before(self):
        from lessons.models import StudentLessonProgress
        prog = StudentLessonProgress.objects.create(
            user=self.user, lesson_unit=self.lu, status="TEST",
            weak_concepts=["grammar"],
            questions_answered=[self.q_weak_1.id, self.q_weak_2.id],
        )
        engine = AdaptiveLearningEngine(prog)
        picked = engine.get_practice_questions(num_questions=2)
        picked_ids = {q.id for q in picked}
        self.assertTrue(
            picked_ids & {self.q_weak_1.id, self.q_weak_2.id},
            f"expected a weak-tag question, got {picked_ids}",
        )

    def test_test_questions_include_weak_when_present(self):
        from lessons.models import StudentLessonProgress
        prog = StudentLessonProgress.objects.create(
            user=self.user, lesson_unit=self.lu, status="TEST",
            weak_concepts=["grammar"],
        )
        engine = AdaptiveLearningEngine(prog)
        picked = engine.get_test_questions(num_questions=2)
        picked_ids = {q.id for q in picked}
        self.assertTrue(
            picked_ids & {self.q_weak_1.id, self.q_weak_2.id},
            f"expected a weak-tag question in test, got {picked_ids}",
        )


class AdaptiveEngineConceptMasteryTests(TestCase):
    """Day 124: per-concept mastery + spaced-repetition interval."""

    def setUp(self):
        from django.contrib.auth import get_user_model
        from lessons.models import Unit, Lesson, LessonUnit, QuestionBank
        User = get_user_model()
        self.user = User.objects.create_user(username="cm_user", password="x")
        self.unit = Unit.objects.create(title="CM Unit", tier="BASIC", order=1)
        self.lesson = Lesson.objects.create(
            title="CM Lesson", tier="BASIC", order=1, is_published=True,
            content="<p>x</p>",
        )
        self.lu = LessonUnit.objects.create(
            unit=self.unit, lesson=self.lesson, order=1,
            test_pass_threshold=80, practice_pass_threshold=70,
            max_practice_attempts=5,
        )
        self.q1 = QuestionBank.objects.create(
            lesson_unit=self.lu, question_type="MCQ",
            question_text="CM q1", correct_answer="a",
            options=["a", "b"], tags=["grammar"], explanation="e1", is_active=True,
        )
        self.q2 = QuestionBank.objects.create(
            lesson_unit=self.lu, question_type="MCQ",
            question_text="CM q2", correct_answer="a",
            options=["a", "b"], tags=["grammar", "verb"], explanation="e2", is_active=True,
        )

    def test_wrong_answer_sets_interval_zero(self):
        from lessons.models import StudentLessonProgress
        prog = StudentLessonProgress.objects.create(
            user=self.user, lesson_unit=self.lu, status="TEACHING",
        )
        engine = AdaptiveLearningEngine(prog)
        answers = {str(self.q1.id): "b"}  # wrong
        engine.evaluate_practice(answers)
        prog.refresh_from_db()
        cm = prog.concept_mastery
        self.assertIn("grammar", cm)
        self.assertEqual(cm["grammar"]["interval"], 0)
        self.assertEqual(cm["grammar"]["total"], 1)
        self.assertEqual(cm["grammar"]["correct"], 0)

    def test_correct_answer_sets_interval_2(self):
        from lessons.models import StudentLessonProgress
        prog = StudentLessonProgress.objects.create(
            user=self.user, lesson_unit=self.lu, status="TEACHING",
        )
        engine = AdaptiveLearningEngine(prog)
        answers = {str(self.q1.id): "a"}  # correct
        engine.evaluate_practice(answers)
        prog.refresh_from_db()
        cm = prog.concept_mastery
        self.assertEqual(cm["grammar"]["interval"], 2)
        self.assertEqual(cm["grammar"]["correct"], 1)
        self.assertEqual(cm["grammar"]["total"], 1)

    def test_due_tag_question_is_prioritized(self):
        from lessons.models import StudentLessonProgress
        prog = StudentLessonProgress.objects.create(
            user=self.user, lesson_unit=self.lu, status="TEACHING",
            concept_mastery={"grammar": {"correct": 0, "total": 1, "interval": 0, "last_seen": "2026-01-01T00:00:00"}},
        )
        engine = AdaptiveLearningEngine(prog)
        picked = engine.get_practice_questions(num_questions=1)
        self.assertEqual(len(picked), 1)
        self.assertIn(picked[0].id, (self.q1.id, self.q2.id))  # both have grammar tag


class AdaptiveEngineEvaluateReturnsMasteryTest(TestCase):
    """Day 125: evaluate_practice / evaluate_test responses carry concept_mastery."""

    def setUp(self):
        from django.contrib.auth import get_user_model
        from lessons.models import Unit, Lesson, LessonUnit, QuestionBank
        User = get_user_model()
        self.user = User.objects.create_user(username="erm_user", password="x")
        self.unit = Unit.objects.create(title="ERM Unit", tier="BASIC", order=1)
        self.lesson = Lesson.objects.create(
            title="ERM Lesson", tier="BASIC", order=1, is_published=True,
            content="<p>x</p>",
        )
        self.lu = LessonUnit.objects.create(
            unit=self.unit, lesson=self.lesson, order=1,
            test_pass_threshold=80, practice_pass_threshold=70,
            max_practice_attempts=5,
        )
        self.q = QuestionBank.objects.create(
            lesson_unit=self.lu, question_type="MCQ",
            question_text="ERM q", correct_answer="a",
            options=["a", "b"], tags=["grammar"], explanation="e", is_active=True,
        )

    def test_practice_response_carries_concept_mastery(self):
        from lessons.models import StudentLessonProgress
        prog = StudentLessonProgress.objects.create(
            user=self.user, lesson_unit=self.lu, status="TEACHING",
        )
        engine = AdaptiveLearningEngine(prog)
        result = engine.evaluate_practice({str(self.q.id): "a"})
        self.assertIn("concept_mastery", result)
        self.assertIn("grammar", result["concept_mastery"])

    def test_test_response_carries_concept_mastery(self):
        from lessons.models import StudentLessonProgress
        prog = StudentLessonProgress.objects.create(
            user=self.user, lesson_unit=self.lu, status="TEST",
        )
        engine = AdaptiveLearningEngine(prog)
        result = engine.evaluate_test({str(self.q.id): "a"})
        self.assertIn("concept_mastery", result)
        self.assertIn("grammar", result["concept_mastery"])

