from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils.text import slugify
from courses.models import Course
from challenges.models import Challenge
from assessments.models import Assessment,Question
from gamification.models import Achievement
class Command(BaseCommand):
    help="Create sample SkillForge content for local development"
    def handle(self,*args,**options):
        instructor,_=User.objects.get_or_create(username="demo_instructor",defaults={"email":"instructor@example.local","is_staff":True})
        instructor.set_password("ChangeMe123!"); instructor.save()
        samples=[("Python Foundations","Learn Python from variables to functions.","beginner"),("Web Development Essentials","Understand HTML, CSS and browser fundamentals.","beginner"),("Data Structures","Practice arrays, stacks, queues and trees.","intermediate")]
        for title,description,level in samples: Course.objects.get_or_create(slug=slugify(title),defaults={"title":title,"description":description,"level":level,"instructor":instructor,"is_published":True})
        problems=[("Two Sum","Given a list of integers and a target, describe a pair whose sum equals the target.","easy"),("Palindrome Check","Determine whether a given word reads the same forward and backward.","easy"),("Balanced Brackets","Explain how to check whether brackets are correctly nested.","medium")]
        for title,statement,difficulty in problems: Challenge.objects.get_or_create(slug=slugify(title),defaults={"title":title,"statement":statement,"difficulty":difficulty,"is_published":True})
        assessment,_=Assessment.objects.get_or_create(title="Python Basics Check",defaults={"instructions":"Choose the best answer for each question.","is_published":True})
        if not assessment.questions.exists(): Question.objects.create(assessment=assessment,prompt="Which keyword defines a function in Python?",option_a="func",option_b="def",option_c="function",option_d="lambda",correct_option="B",explanation="The def keyword starts a function definition.")
        for name,description in [("First Steps","Complete your first learning activity."),("Problem Solver","Submit your first coding challenge."),("Consistent Learner","Build a regular learning habit.")]: Achievement.objects.get_or_create(name=name,defaults={"description":description})
        self.stdout.write(self.style.SUCCESS("Demo content created. Demo instructor: demo_instructor / ChangeMe123!"))
