# RPG Character Creator ⚔️

Hey! What's up! 

So this will be the **first code** that I'm pushing directly from my computer through **Git Bash** rather than from the website—and also, I'm writing this README straight from memory!

*(Note: I actually finished this lab like 3–5 weeks ago, but I was lowkey terrified of my skills with the terminal after watching Mr. Robot—like, what if I mess up and accidentally push something to God knows which server?! Git Bash feels like the kind of terminal actual professionals use—maybe I'll become a professional too—anyway, I still decided to try, and here I am!)*

---

### 🎯 About This Project

This code is part of a lab from **freeCodeCamp's Python Certification** course. 

In this lab, we practiced the basics of Python *"by building a small app that creates a character for an RPG adventure"* (according to freeCodeCamp). We were provided with about 5 user stories, and our objective was simple: *"Fulfill the user stories below and get all the tests to pass to complete the lab."*

In my POV, labs are a great way to make sure I actually understand the logic and syntax taught so far in each section. For example, the first user story was: *"You should have a function named `create_character`."* 

As a complete beginner *(trust me, I'm proud to even be a beginner considering where I started)*, prompts like that stop me from panicking *"OMG, what should I do?!"* Instead, it tells me exactly what to build, lets me search my mind (which is vast as the universe), grab the `def` keyword right off my forehead, and just build it!

---

### 🛠️ How It Works (Logic & Syntax Used)

- **Function & Parameters:** Defined `create_character` taking `name`, `strength`, `intelligence`, and `charisma`.
- **Validation Checks:** Used conditional `if` statements, `isinstance()` (to verify specific data types like `int`), comparison operators, and `len()` to validate inputs against user stories
- **Visual Dots:** The filled and empty dots were provided right at the start of the lab (`full_dot = '●'` and `empty_dot = '○'`), which made it easy to copy and format for the stat bars.

---

### 🤯 The Final Boss (Debugging & Lessons Learned)

The final return statement *(check the [code file](https://github.com/kfdhilfa-ctrl/sandbox/blob/main/python/rpg_bar/rpg_strength_bar.py) for more)* had to satisfy this specific user story:
> *"If all values pass the verification, the function should return a string with four lines: The first line should contain the character name. Lines 2-4 should start with the stat abbreviation, STR, INT, or CHA (in this order), then a space, and then a number of full dots (●) equal to the value of the stat, and a number of empty dots (○) to reach 10."*

Matching that exact "exactly 10 circles" math proved to be quite a headache! After much searching through my universe, I finally figured it out *(so silly though once you see it—refer to the code for more)*.

**Where I spent the most time (trust me on this):**
Was passing this exact test case:
```python
create_character('ren', 4, 2, 1)
# Expected output: 'ren\nSTR ●●●●○○○○○○\nINT ●●○○○○○○○○\nCHA ●○○○○○○○○○'
```

I initially used a multi-line (triple-quoted) f-string to format it, which never passed the test—even though the output looked identical to what the user story wanted! After seconds that felt like years wondering what I was doing staring at my computer screen, I finally looked closely at the test line itself and decided to use the `\n` escape character for new lines instead of a multi-line string. (And that’s when I realized that triple-quoted f-strings include unwanted whitespace before newlines depending on how they’re formatted!)

And boom—the lab finally showed that party popper animation, and I took a massive, deep breath! 🎉

## 🚀 How to Run My Code

Wondering how to run my code? (Hope you cloned my project; if not, and you don't know anything about GitHub cloning, pushing, and all that, watch this [Git & GitHub Crash Course: Create a Repository From Scratch on Udemy](https://www.udemy.com/course/git-and-github-crash-course-creating-a-repository-from-scratch)—this was what I used to begin! I only know up to that right now... will learn more later, but that's a great place to solve this whole Git and GitHub mystery.)

1. Open the project in an IDE or code editor (for example, VS Code).
2. Open the Python file, `rpg_strength_bar.py`.
3. Run the file using Python.

