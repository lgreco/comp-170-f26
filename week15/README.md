# Week 15: Objects at work, a student registration system

> **Note:** This README covers Monday 11/30 and Wednesday 12/2. It will
> be updated with material from Friday 12/4's class meeting.

## Monday 11/30: Why objects?

Monday was a review of the course, working backwards from objects to
where programming started.

- **What an object is:** a program with attitude. It bundles its own
  data and its own behavior.
- **Why structure emerged:** code in the 1950s was monolithic, thousands
  of lines with no breaks, like a book with no chapters. Subroutines and
  procedures (today's functions and methods) brought decomposition and
  modularity. We revisited the Caesar cipher as a data-in/data-out
  function ("hello" → "ifmmp", "IBM" → "HAL").
- **Where objects came from:** the telephone network. A phone call
  behaves like an object, and the signaling system ("is the phone off
  the hook?") was an early form of message passing between objects.
- **Entity relationship modeling:** we sketched a university on the
  board with Person, Student, Professor, Course and Registration. Objects
  let us design and critique a system on paper and catch errors before
  writing thousands of lines of code.

## Wednesday 12/2: From diagram to code

On Wednesday we turned the diagram into Python classes. The focus was
**data integrity**, which is what databases are built to enforce.

### The entities

```
                 Person  (name, age, id)
                /      \
         Student        Professor
        (+ major)       (+ department)

   Student ──────<  Registration  >────── Course
                         ^
                         |
                     Professor
```

The crow's foot (`──<`) means "many": a student may register for zero,
one or many courses, a professor may teach many courses, and a course
has many registrations.

| File | What it holds |
|---|---|
| `Person.py` | Abstract base class: name, age, and a unique `id` |
| `Student.py` | A `Person` with a `major` |
| `Professor.py` | A `Person` with a `department` |
| `Course.py` | A `name` and a `code` (e.g. `COMP 170`), the code being the course's ID |
| `Registration.py` | The transaction that links one student, one course and one professor |
| `registration_system.py` | Where everything comes together: sample professors, students and courses |

Every class has a `__str__`, so `print()` shows a readable description
of any object.

### Key ideas

- **Why a registration includes the professor.** At a small college
  where every course has one instructor, student + course would be
  enough. COMP 170 has several sections, each with a different
  instructor, so the registration must say which section. Design
  decisions like this depend on the client.
- **What a registration must record.** Room and time are details of a
  section. What belongs on a transcript is the **grade**, the
  **credits**, and **when** it happened (semester and year).
- **Every transaction is timestamped.** Dining hall swipes, phone call
  logs and credit card charges all record *when*. For a course, the
  timestamp is the semester and year.
- **Store IDs, not whole objects.** A full `Student` object is like the
  student's entire paper folder: application, essay, letters. A
  registration only needs to know *who*, so it stores the student's
  `id`. That also keeps memory use down, and memory is a resource to
  respect even when it is cheap.
- **Names are not unique; IDs are.** `registration_system.py` has two
  different students named John Smith, and a professor and a student
  who are both named Maria Garcia. Only their `id` values tell them
  apart.
- **Designing IDs is hard.** Our IDs are sequential: each new person
  gets the last ID plus one, from a counter shared by the whole `Person`
  class. That is fine for a demo but poor in practice:
  - Sequential IDs are predictable. If ID + 1 is always valid, an
    attacker is halfway to stealing an identity.
  - Building meaning into numbers ("1000–4999 are faculty, 5000+ are
    students") fails when a range runs out, and only the original
    designer remembers the rule.
  - IDs must never be recycled, or old transcripts would point to the
    wrong person.

  Real systems plan for growth (Social Security numbers), mix letters
  and digits (license plates), or use resettable prefixes such as a
  two-digit year.

## Final assignment

The final assignment has two parts: a technical part (register students
and assign grades) and a reflection in which you propose your final
course grade.

### Due dates

| What | Due |
|---|---|
| Part 1: technical | **Sunday 12/6, 11:59 PM** |
| Part 2: final grade reflection | **Thursday 12/10, 11:00 AM** |

The technical part is due 12/6 so that it does not get in the way of
your other finals. The reflection is due at 11:00 AM on 12/10, the
official end time of this course's final exam if we were sitting for
one.

If you prefer, you may turn in the technical part **at the same time as
your reflection**, by 11:00 AM on 12/10.

There are **two Sakai assignments** for this final week: **Part 1** for
the technical work and **Part 2** for the reflection. Submit each part to
its own assignment, even if you turn them in at the same time.

## Part 1: Register students and assign grades

Add two functions to `registration_system.py`. Keep all registrations in
a list named `registrations` in that file.

**You are encouraged to have your preferred AI system do the coding.**
Instead of writing the code yourself, write a prompt that gets the AI to
produce a `registration_system.py` that meets everything below. Your
prompt is the main work of Part 1: say clearly what the functions must
do, which checks they must make, and which rules the code must follow.
Then run the result and make sure it works. You may also write the code
by hand if you prefer.

### (a) Register a student for a course

```python
def register(student_id, course_code, professor_id, semester, year, credits):
    ...
```

Create a `Registration`, fill in its semester, year and credits, add it
to `registrations`, and return it.

Before registering, protect the integrity of the data:

- `student_id` must belong to a **student**, and `professor_id` to a
  **professor**. Remember that both come from the same ID counter.
- `course_code` must be a course that exists in `courses`.
- A student cannot be registered for the same course in the same
  semester and year twice.

If any check fails, do not register. Print a helpful message and return
`None`.

### (b) Assign a grade

```python
def assign_grade(student_id, course_code, semester, year, grade):
    ...
```

Find the student's registration for that course, semester and year, and
set its `grade`. Return the updated registration.

- If there is no such registration, print a helpful message and return
  `None`. You cannot grade a course the student did not take.
- Accept only valid letter grades: `A`, `A-`, `B+`, `B`, `B-`, `C+`, `C`,
  `C-`, `D+`, `D`, `F`.

### Requirements

- Every function you write has a **docstring** that says what it does,
  what it takes and what it returns, plus comments that explain the
  steps that are not obvious.
- **Single-return rule, no exceptions for guard conditions.** Each
  function has exactly one `return`. Express a failed check with a
  pessimistic default that is overwritten only when every check passes:
  for example, set `result = None` first, set `result` to the new
  registration only if all the checks pass, and `return result` once at
  the end. No early `return`.
- Work with IDs, not names. Registering "John Smith" is ambiguous;
  registering student `1003` is not.
- Under `if __name__ == "__main__":`, show that your functions work:
  - Register several students, including **both** John Smiths in the
    same course.
  - Assign grades, then print every registration.
  - Show at least one registration being refused (for example, using a
    professor's ID as a student) and one grade being refused.

These requirements apply whether you or an AI wrote the code.

### What to submit for Part 1

Upload to the **Part 1** assignment in Sakai:

- `registration_system.py`, the version you built with the help of AI
  (or by hand).
- `prompt.txt`, a plain text file with the prompt or prompts you gave
  the AI. If you refined your prompt over several tries, include each
  one, in order.

If you do not submit a `prompt.txt`, I will assume you wrote the code
yourself.

## Part 2: Final reflection and grade proposal

As with the midterm reflection ([Week 7](../week07/README.md)), your
grade in this course is not added up from scores on individual
assignments. You propose it, based on your own honest account of how you
engaged with the course, and I review it. This essay is that account for
the whole term.

Write your reflection as a single essay, not a checklist, of roughly
200–400 words. Cover each of the areas below with specific detail: not
just a number, but what that number says about how you engaged with the
course. Submit it to the **Part 2** assignment in Sakai by **11:00 AM on
Thursday 12/10**.

### What to cover

**Attendance.** How many class meetings did you miss this term, and how
does that compare with the [course attendance policy](https://lgreco.github.io/cdp/COMP170/organization.html#attendance-policy-attendance-is-required)?
If you missed meetings, say why in as much or as little detail as you
are comfortable sharing, and how you made up what you missed.

Count your absences the way the policy does:

- Arriving 5 or more minutes late, or leaving 5 or more minutes early,
  counts as a missed class.
- Absences the university classifies as excused do not count. Letting me
  know ahead of time is appreciated, but it does not make an absence
  excused.

The policy allows about 10% of class meetings, roughly five sessions in
our Monday/Wednesday/Friday schedule. For your proposal, that means:

- **5 or fewer absences** are within the policy.
- **6–10 absences** (more than 10% of meetings) have a serious impact on
  your final grade and **cannot justify an A**.
- **11 or more absences** (more than a quarter of meetings) **result in
  an F**.

**Homework submission.** How many assignments did you submit, and how
many, if any, did you miss? Include Part 1 of this final assignment. If
you missed one, what happened, and did you try to catch up even without
credit for it?

**Adherence to feedback.** This is the heart of how ungrading works in
this course: progress is measured by whether the issues identified in
feedback on one assignment show up again in the next. Look back over all
the feedback you received this term. Did you make the same mistake,
technical or otherwise, more than once? Be specific about which issue,
and whether you changed how you worked in response.

**Time spent outside class.** Roughly how many hours per week, outside
of class meetings, did you spend on this course: reading, practicing,
working on assignments? Was that consistent from week to week, or did it
vary? If you are not sure, say so rather than guessing a number that
sounds better.

**Class participation and engagement.** This area carries particular
weight. Showing up is not the same as taking part. Describe, with
specific examples, how you:

- **asked questions**, in class or outside it, when something was not
  clear;
- **offered to answer questions**, especially when you were not sure you
  had the exact right answer;
- **showed active participation**: following along, contributing to
  discussions and live coding, and staying engaged rather than
  distracted by your phone, laptop or other activities.

If your participation was not what you hoped, say so honestly.

**Since the midterm.** Reread your midterm reflection. Where did you
start the term, where are you now, and how well did you meet the
expectations set at the beginning of the course? If your midterm
reflection included a plan to improve, did you follow it?

### Proposing your final grade

Based on your answers above, propose a final course grade of **A, B, C,
D or F**. Your proposal must respect the attendance policy: with 6–10
absences you cannot propose an A, and 11 or more absences mean an F,
whatever the rest of your reflection says.
Within those limits, weigh class participation and engagement heavily.

If your term was a mix, doing well in some areas and not in
others, say so plainly and propose the grade that best reflects the
overall picture, with your reasoning. As with every reflection in this
course, your proposal is a starting point for my own determination, not
a final grade.

**End your reflection with this exact statement, filling in the
blank:**

> For the reasons above, I propose that my final course grade is ___

## Reading

- Lubanovic, *Introducing Python*, 3rd edition, Ch. 11, "Objects": [objects, classes and inheritance](https://learning.oreilly.com/library/view/introducing-python-3rd/9781098174392/ch11.html):
  the main reading for this week. Read it alongside
  `Person.py`, `Student.py`, `Professor.py`, `Course.py` and
  `Registration.py`, looking for: classes and `__init__`, inheritance and
  `super()`, class attributes (like `Person`'s shared ID counter), and
  special methods such as `__str__`.
- Lubanovic, *Introducing Python*, 3rd edition, Ch. 8, "Lists": [creating and using lists](https://learning.oreilly.com/library/view/introducing-python-3rd/9781098174392/ch08.html):
  the `professors`, `students`, `courses` and `registrations` lists in
  `registration_system.py`.
- Lubanovic, *Introducing Python*, 3rd edition, Ch. 10, "Functions": [defining and calling functions](https://learning.oreilly.com/library/view/introducing-python-3rd/9781098174392/ch10.html):
  for writing `register` and `assign_grade`.
- Lubanovic, *Introducing Python*, 3rd edition, Ch. 14, "Type Hints and Documentation": [type hints and docstrings](https://learning.oreilly.com/library/view/introducing-python-3rd/9781098174392/ch14.html):
  the type hints used throughout this week's classes, and the docstrings
  every function you write must have.
