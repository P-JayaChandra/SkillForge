from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils.text import slugify
from courses.models import Course, Enrollment
from courses.views import _sync_enrollment_progress
from lessons.models import Lesson
from challenges.models import Challenge
from assessments.models import Assessment, Question
from gamification.models import Achievement

COURSE_LESSONS = {'python-foundations': [(1, 'Introduction to Python and How Programs Run', 20, True, '## Why Python?\nPython is a high-level, interpreted programming language designed for readability and rapid problem-solving. Rather than forcing you to manage raw memory addresses or write verbose boilerplate, Python lets you express ideas clearly in code that reads almost like structured English.\n\n## How the Python Interpreter Works\nWhen you run a Python file (for example `python app.py`), the interpreter reads your source code line by line, compiles it into intermediate bytecode, and executes it on the Python Virtual Machine (PVM).\n- Interactive mode (`python`): great for quick experiments and testing expressions one line at a time.\n- Script mode (`python script.py`): executes a saved `.py` file from top to bottom.\n\n## Writing Your First Program\n```python\n# Comments start with # and are ignored by Python\nprint("Welcome to SkillForge!")\nprint("2 + 3 =", 2 + 3)\n```\n\n## Common Pitfalls\n- Mixing inconsistent indentation (always use 4 spaces per block).\n- Forgetting quotation marks around text literals.\n\n## Practice Prompt\nWrite a small script that prints your name, your current learning goal, and the result of multiplying `12 * 7`.'), (2, 'Variables, Data Types, and Type Conversion', 25, False, '## Storing Data with Variables\nA variable is a named label pointing to a value in memory. You create one with the assignment operator `=`—no separate type declaration is required because Python uses dynamic typing.\n\n## Core Built-in Types\n- `int`: whole numbers such as `0`, `42`, `-15`\n- `float`: decimal numbers such as `3.14`, `-0.5`\n- `str`: text sequences wrapped in single or double quotes, such as `\'Python\'`\n- `bool`: logical truth values `True` or `False`\n- `None`: represents the intentional absence of a value\n\n```python\nlearner_name = "Maya"\nlessons_done = 4\ncompletion_rate = 33.3\nis_active = True\n\nprint(type(learner_name))   # <class \'str\'>\nprint(type(lessons_done))   # <class \'int\'>\n```\n\n## Converting Between Types\nUser input from forms or `input()` arrives as a string. Convert explicitly before doing math:\n```python\nraw_hours = "6"\nhours = int(raw_hours)\nminutes = hours * 60\nsummary = "Total minutes: " + str(minutes)\n```\n\n## Naming Best Practices\nUse descriptive `snake_case` names like `total_score` instead of vague single letters like `x`. Avoid shadowing built-in names like `list`, `str`, or `id`.'), (3, 'Strings, Formatting, and Text Methods', 25, False, '## Working with Text\nStrings (`str`) are ordered, immutable sequences of characters. Because they are immutable, string methods always return a *new* string rather than modifying the original in place.\n\n## Indexing and Slicing\n- Zero-based indexing: `text[0]` gets the first character; `text[-1]` gets the last.\n- Slicing `[start:stop:step]` extracts substrings up to (but excluding) `stop`.\n\n```python\ncourse = "Python Foundations"\nprint(course[0:6])     # Python\nprint(course[-11:])    # Foundations\n```\n\n## Modern Formatting with f-Strings\nPrefix a string with `f` and embed expressions inside `{}`:\n```python\nmodule = "Strings"\nprogress = 0.25\nprint(f"Module: {module} | Progress: {progress:.0%}")\n```\n\n## Essential String Methods\n- `.strip()` removes leading and trailing whitespace.\n- `.lower()` / `.upper()` normalizes case for comparisons.\n- `.split(",")` breaks text into a list; `"-".join(items)` joins a list back into text.\n- `.replace("old", "new")` swaps substrings cleanly.'), (4, 'Operators, Comparisons, and Boolean Logic', 25, False, '## Arithmetic Operators\nPython supports standard math plus integer division and exponentiation:\n- `+`, `-`, `*`, `/` (always returns a `float`)\n- `//` floor division (`7 // 2 == 3`)\n- `%` modulo remainder (`7 % 2 == 1`, useful for checking even/odd numbers)\n- `**` exponentiation (`2 ** 5 == 32`)\n\n## Comparison Operators\nComparisons evaluate to `True` or `False`:\n`==` (equal), `!=` (not equal), `<`, `<=`, `>`, `>=`.\nPython also supports chained comparisons like `10 <= age <= 65`.\n\n## Logical Operators and Truthiness\nCombine conditions with `and`, `or`, and `not`:\n```python\nis_enrolled = True\nlessons_left = 3\ncan_study = is_enrolled and lessons_left > 0\n```\nIn Python, empty values (`""`, `[]`, `{}`, `0`, `None`) are *falsy*, while non-empty values and non-zero numbers are *truthy*.'), (5, 'Conditional Statements: if, elif, and else', 25, False, '## Branching Execution Paths\nConditionals let your program choose which block of code runs based on runtime data. Python evaluates branches from top to bottom and runs only the first branch whose condition is `True`.\n\n```python\nscore = 86\n\nif score >= 90:\n    grade = "A"\nelif score >= 80:\n    grade = "B"\nelif score >= 70:\n    grade = "C"\nelse:\n    grade = "Needs review"\n\nprint(f"Result: {grade}")\n```\n\n## Guard Clauses Keep Code Flat\nInstead of deeply nested `if` blocks, return early when preconditions fail:\n```python\ndef unlock_certificate(enrolled, progress):\n    if not enrolled:\n        return "Enroll first"\n    if progress < 100:\n        return "Finish remaining lessons"\n    return "Certificate unlocked"\n```\n\n## Common Pitfalls\n- Confusing assignment (`=`) with equality comparison (`==`).\n- Using multiple independent `if` statements when branches are mutually exclusive (`elif` should be used instead).'), (6, 'Loops: for, while, break, and continue', 30, False, '## Iterating with for Loops\nUse `for` when iterating over a sequence (string, list, dictionary) or a known numeric range:\n```python\ntopics = ["Variables", "Conditions", "Loops"]\nfor index, topic in enumerate(topics, start=1):\n    print(f"{index}. {topic}")\n\nfor step in range(1, 6):\n    print(f"Lesson {step}")\n```\n\n## Repeating with while Loops\nUse `while` when you want to repeat until a condition changes:\n```python\nattempts = 3\nwhile attempts > 0:\n    print(f"Remaining attempts: {attempts}")\n    attempts -= 1\n```\n\n## Controlling Loop Flow\n- `break` exits the loop immediately once you find what you need.\n- `continue` skips the rest of the current iteration and jumps to the next one.\n\n## Common Pitfalls\nForgetting to update the loop variable inside a `while` loop causes an infinite loop. Whenever you know the number of iterations upfront, prefer `for` with `range()`.'), (7, 'Functions, Parameters, Scope, and Docstrings', 30, False, '## Why Functions Matter\nFunctions turn repeated steps into reusable, named building blocks with explicit inputs (parameters) and outputs (`return` values).\n\n```python\ndef calculate_progress(completed, total):\n    """Return completion percentage rounded to the nearest integer."""\n    if total <= 0:\n        return 0\n    return round((completed / total) * 100)\n\npct = calculate_progress(6, 12)  # 50\n```\n\n## Parameters and Default Values\n- Positional arguments match by order: `calculate_progress(6, 12)`.\n- Keyword arguments match by name: `calculate_progress(completed=6, total=12)`.\n- Default values make parameters optional: `def greet(name, role="Learner"): ...`.\n\n## Understanding Scope\nVariables defined inside a function exist in *local scope* and vanish when the function finishes. Passing values through parameters and returning results keeps functions predictable and free of hidden side effects.'), (8, 'Lists, Tuples, and Comprehensions', 30, False, '## Lists: Ordered, Mutable Collections\nLists hold an ordered sequence of items that you can grow, shrink, or reorder:\n```python\nscores = [78, 85, 92]\nscores.append(96)\nscores.sort()\ntop_two = scores[-2:]  # [92, 96]\n```\n\n## List Comprehensions\nComprehensions offer a concise, readable way to transform or filter lists:\n```python\npassed = [s for s in scores if s >= 80]\ncurved = [min(s + 5, 100) for s in scores]\n```\n\n## Tuples: Immutable Sequences\nTuples use parentheses `()` and cannot be modified after creation. They are ideal for fixed records and unpacking:\n```python\npoint = (10, 25)\nx, y = point\n```\n\n## Choosing Between List and Tuple\nUse a list when items change over time (shopping carts, lesson queues); use a tuple for fixed-structure data (coordinates, RGB colors, `(status, message)` pairs).'), (9, 'Dictionaries and Sets', 30, False, '## Dictionaries: Fast Key-Value Lookup\nDictionaries (`dict`) map unique keys to values with average `O(1)` lookup speed:\n```python\nstudent = {\n    "username": "alex",\n    "xp": 140,\n    "enrolled": ["python-foundations"],\n}\nprint(student.get("level", "beginner"))\n```\n\n## Counting Pattern with Dictionaries\n```python\nwords = ["python", "web", "python", "data", "web", "python"]\ncounts = {}\nfor word in words:\n    counts[word] = counts.get(word, 0) + 1\n```\n\n## Sets: Uniqueness and Membership\nSets store unordered unique items and support mathematical set operations:\n```python\ncompleted = {"l1", "l2", "l3"}\nall_lessons = {"l1", "l2", "l3", "l4"}\nremaining = all_lessons - completed  # {"l4"}\n```\nUse sets whenever you need deduplication or fast `item in collection` checks.'), (10, 'Error Handling with try, except, and Exceptions', 25, False, '## Why Handle Exceptions?\nReal-world programs encounter missing files, invalid user input, and absent dictionary keys. Rather than crashing with a raw traceback, exception handling lets you recover gracefully.\n\n## Common Built-in Exceptions\n- `ValueError`: right type, invalid value (e.g., `int("abc")`)\n- `KeyError`: missing dictionary key\n- `IndexError`: list index out of range\n- `ZeroDivisionError`: dividing by zero\n\n## Using try / except / else / finally\n```python\ndef parse_minutes(raw_value):\n    try:\n        minutes = int(raw_value)\n        if minutes < 0:\n            raise ValueError("Minutes cannot be negative")\n    except ValueError as err:\n        return None, str(err)\n    else:\n        return minutes, "OK"\n```\n\n## Best Practice\nAlways catch specific exception types (like `ValueError`) instead of a bare `except:`, so real programming bugs aren\'t silently hidden.'), (11, 'Working with Files, JSON, and Standard Modules', 30, False, '## Safe File Handling with Context Managers\nThe `with` statement ensures files are automatically closed even if an error occurs:\n```python\nfrom pathlib import Path\n\nnotes_file = Path("study_notes.txt")\nnotes_file.write_text("Reviewed Python files and modules.\n", encoding="utf-8")\ncontent = notes_file.read_text(encoding="utf-8")\n```\n\n## Reading and Writing JSON\nJSON is the standard data exchange format across web APIs and config files:\n```python\nimport json\n\npayload = {"course": "Python Foundations", "completed": 11}\ntext = json.dumps(payload, indent=2)\nparsed = json.loads(text)\n```\n\n## Exploring the Standard Library\nPython ships with batteries included: `pathlib` for paths, `datetime` for dates, `math` for math helpers, and `collections` for specialized containers like `Counter` and `deque`.'), (12, 'Object-Oriented Programming and Mini-Project', 35, False, '## Modeling Concepts with Classes\nA `class` bundles state (attributes) and behavior (methods) into a reusable blueprint:\n```python\nclass StudyTracker:\n    def __init__(self, course_title):\n        self.course_title = course_title\n        self.completed_lessons = set()\n\n    def complete_lesson(self, lesson_number):\n        self.completed_lessons.add(lesson_number)\n\n    def progress_percent(self, total_lessons):\n        if total_lessons <= 0:\n            return 0\n        return round((len(self.completed_lessons) / total_lessons) * 100)\n```\n\n## Putting It All Together\n```python\ntracker = StudyTracker("Python Foundations")\nfor num in range(1, 13):\n    tracker.complete_lesson(num)\nprint(f"{tracker.course_title}: {tracker.progress_percent(12)}%")\n```\n\n## Next Steps\nYou now have the core toolkit of Python! Continue to the **Challenges** section to practice problem-solving or explore **Data Structures** to level up algorithmic thinking.')], 'web-development-essentials': [(1, 'How the Web Works: URLs, DNS, and HTTP', 20, True, '## The Request-Response Cycle\nEvery time you visit a web page, your browser acts as a **client** communicating with a remote **server** using the HTTP (or encrypted HTTPS) protocol.\n1. **DNS Lookup**: translates a domain like `example.com` into an IP address.\n2. **HTTP Request**: your browser sends a method (`GET`, `POST`, etc.), path (`/courses/`), headers, and optional body.\n3. **Server Processing**: the backend application routes the URL, fetches database records, and builds a response.\n4. **HTTP Response**: returns a status code (`200 OK`, `302 Found`, `404 Not Found`, `500 Server Error`) plus HTML, CSS, JS, or JSON.\n\n## Anatomy of a URL\n`https://skillforge.local:8000/courses/python-foundations/?tab=lessons`\n- Scheme: `https`\n- Host & Port: `skillforge.local:8000`\n- Path: `/courses/python-foundations/`\n- Query string: `?tab=lessons`\n\n## Key Takeaway\nUse `GET` requests for safe, idempotent reads (loading pages) and `POST` requests for actions that create or modify server state (enrolling, submitting forms).'), (2, 'HTML Document Anatomy and Core Elements', 20, False, '## Structure of an HTML5 Document\nHTML (HyperText Markup Language) defines the content and structure of every web page.\n```html\n<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="utf-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1">\n    <title>SkillForge Course</title>\n  </head>\n  <body>\n    <h1>Web Development Essentials</h1>\n    <p>Build solid pages from the ground up.</p>\n  </body>\n</html>\n```\n\n## Essential Content Elements\n- Headings `<h1>` through `<h6>` establish a logical outline (use one `<h1>` per page).\n- Paragraphs `<p>` and lists `<ul>`, `<ol>`, `<li>` organize readable text.\n- Links `<a href="/courses/">Explore courses</a>` connect pages together.\n- Images `<img src="..." alt="Descriptive text">` always need meaningful `alt` attributes.\n\n## Key Takeaway\nWrite clean, valid HTML first—good structure makes styling and scripting dramatically easier.')], 'data-structures': []}


class Command(BaseCommand):
    help = "Create sample SkillForge content for local development"

    def handle(self, *args, **options):
        instructor, _ = User.objects.get_or_create(
            username="demo_instructor",
            defaults={"email": "instructor@example.local", "is_staff": True},
        )
        instructor.set_password("ChangeMe123!")
        instructor.save()

        samples = [
            ("Python Foundations", "Learn Python from variables and control flow to functions, collections, files, and OOP.", "beginner", 6),
            ("Web Development Essentials", "Master HTTP, semantic HTML, modern CSS Flexbox/Grid, responsive design, and interactive JavaScript.", "beginner", 6),
            ("Data Structures", "Build intuition for Big-O, arrays, linked lists, stacks, queues, hash maps, trees, heaps, and graphs.", "intermediate", 7),
        ]
        for title, description, level, hours in samples:
            slug = slugify(title)
            course, _ = Course.objects.update_or_create(
                slug=slug,
                defaults={
                    "title": title,
                    "description": description,
                    "level": level,
                    "estimated_hours": hours,
                    "instructor": instructor,
                    "is_published": True,
                },
            )
            for order, lesson_title, minutes, is_preview, content in COURSE_LESSONS.get(slug, []):
                Lesson.objects.update_or_create(
                    course=course,
                    order=order,
                    defaults={
                        "title": lesson_title,
                        "content": content,
                        "estimated_minutes": minutes,
                        "is_preview": is_preview,
                    },
                )

        for enrollment in Enrollment.objects.select_related("course").all():
            _sync_enrollment_progress(enrollment)

        problems = [
            ("Two Sum", "Given a list of integers and a target, describe a pair whose sum equals the target.", "easy"),
            ("Palindrome Check", "Determine whether a given word reads the same forward and backward.", "easy"),
            ("Balanced Brackets", "Explain how to check whether brackets are correctly nested.", "medium"),
        ]
        for title, statement, difficulty in problems:
            Challenge.objects.get_or_create(
                slug=slugify(title),
                defaults={"title": title, "statement": statement, "difficulty": difficulty, "is_published": True},
            )

        assessment, _ = Assessment.objects.get_or_create(
            title="Python Basics Check",
            defaults={"instructions": "Choose the best answer for each question.", "is_published": True},
        )
        if not assessment.questions.exists():
            Question.objects.create(
                assessment=assessment,
                prompt="Which keyword defines a function in Python?",
                option_a="func",
                option_b="def",
                option_c="function",
                option_d="lambda",
                correct_option="B",
                explanation="The def keyword starts a function definition.",
            )

        for name, description in [
            ("First Steps", "Complete your first learning activity."),
            ("Problem Solver", "Submit your first coding challenge."),
            ("Consistent Learner", "Build a regular learning habit."),
        ]:
            Achievement.objects.get_or_create(name=name, defaults={"description": description})

        self.stdout.write(self.style.SUCCESS("Demo content created. Demo instructor: demo_instructor / ChangeMe123!"))
