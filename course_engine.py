#!/usr/bin/env python3
"""Reusable lesson-course engine: lessons, checks, practice, mastery, progress."""

import json
import os
import random
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from mastery_engine import (  # noqa: E402
    QuitTest,
    ask_question,
    clear_screen,
    color,
    is_typed_correct,
    normalize,
    pause,
    term_width,
    wrap,
)

MODULES = []
QUESTIONS = []
PROGRESS_FILE = ""
TITLE = ""
SUBTITLE = ""


class CourseQuit(Exception):
    pass


def default_progress():
    return {
        "lessons": set(),
        "mastered": set(),
        "stats": {"attempts": 0, "correct": 0, "wrong": 0},
    }


def _as_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def load_progress():
    empty = default_progress()
    if not os.path.exists(PROGRESS_FILE):
        return empty
    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return empty
    if not isinstance(data, dict):
        return empty
    lessons = data.get("lessons", [])
    mastered = data.get("mastered", [])
    stats = data.get("stats", {})
    if not isinstance(lessons, list):
        lessons = []
    if not isinstance(mastered, list):
        mastered = []
    if not isinstance(stats, dict):
        stats = {}
    return {
        "lessons": set(str(x) for x in lessons),
        "mastered": set(str(x) for x in mastered),
        "stats": {
            "attempts": _as_int(stats.get("attempts", 0)),
            "correct": _as_int(stats.get("correct", 0)),
            "wrong": _as_int(stats.get("wrong", 0)),
        },
    }


def save_progress(progress):
    data = {
        "lessons": sorted(progress["lessons"]),
        "mastered": sorted(progress["mastered"]),
        "stats": progress["stats"],
    }
    try:
        with open(PROGRESS_FILE, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
    except OSError as error:
        print(color("yellow", "Could not save progress: " + str(error)))


def module_questions(module):
    return [q for q in QUESTIONS if q["category"] == module["category"]]


def choose_module(action):
    print()
    for i, module in enumerate(MODULES, 1):
        print("  " + str(i) + ". " + module["title"])
    print("  b. Back")
    raw = input(color("yellow", action + " (number): ")).strip().lower()
    if raw in ("", "b", "back"):
        return None
    if raw.isdigit() and 1 <= int(raw) <= len(MODULES):
        return MODULES[int(raw) - 1]
    print(color("red", "Invalid module number."))
    return None


def answer_label(question):
    if "choices" in question:
        return question["choices"][question["answer"]]
    return question["answer_text"]


def reveal_check(question, width):
    print(color("red", "  Not quite.") + " Answer: " + answer_label(question))
    print()
    print(wrap(question["explanation"], width, "  "))
    print()
    pause("Press Enter to continue...")


def ask_check(question, width):
    print()
    print(color("bold", "[" + question["category"] + "]"))
    print(wrap(question["question"], width, "  "))
    choices = question.get("choices")
    letters = "abcd"
    tries = 0
    while True:
        if choices:
            for i, choice in enumerate(choices):
                print(
                    textwrap.fill(
                        choice,
                        width=width,
                        initial_indent="    " + letters[i] + ") ",
                        subsequent_indent="       ",
                    )
                )
            raw = input(color("cyan", "  Your answer (a-d, skip, quit): ")).strip()
            low = raw.lower()
            if low in ("quit", "q"):
                raise CourseQuit
            if low in ("skip", "s"):
                reveal_check(question, width)
                return False
            if len(low) == 1 and low in letters[: len(choices)]:
                correct = letters.index(low) == question["answer"]
            elif low.isdigit() and 1 <= int(low) <= len(choices):
                correct = int(low) - 1 == question["answer"]
            elif any(normalize(raw) == normalize(c) for c in choices):
                correct = normalize(raw) == normalize(choices[question["answer"]])
            else:
                print("  Enter a letter, the option number, skip, or quit.")
                continue
        else:
            raw = input(color("cyan", "  Your answer (skip, quit): ")).strip()
            low = raw.lower()
            if not raw:
                print("  Please type an answer.")
                continue
            if low in ("quit", "q"):
                raise CourseQuit
            if low in ("skip", "s"):
                reveal_check(question, width)
                return False
            correct = is_typed_correct(question, raw)
        if correct:
            print(color("green", "  Correct."))
            print()
            print(wrap(question["explanation"], width, "  "))
            print()
            pause("Press Enter to continue...")
            return True
        tries += 1
        if tries >= 2:
            reveal_check(question, width)
            return False
        print(color("red", "  Not quite. Try once more."))


def run_lesson(module, progress):
    width = term_width()
    index = MODULES.index(module) + 1
    clear_screen()
    print(color("bold", "Lesson " + str(index) + " of " + str(len(MODULES))))
    print(color("bold", module["title"]))
    print("=" * min(len(module["title"]), 60))
    print()
    input(color("dim", "Press Enter to begin the lesson..."))

    for heading, body in module["sections"]:
        print()
        print(color("bold", heading))
        print(body)
        print()
        pause("Press Enter to continue...")

    for i, example in enumerate(module["examples"], 1):
        print()
        print(color("bold", "Worked example " + str(i)))
        print(wrap(example["problem"], width, "  "))
        print()
        input(color("dim", "Press Enter to reveal the solution..."))
        print()
        for step in example["steps"]:
            print(wrap("- " + step, width, "  "))
        print()
        print(color("green", "Answer: " + example["answer"]))
        print()
        pause("Press Enter to continue...")

    checks = module_questions(module)[:3]
    print(color("bold", "Check your understanding"))
    results = []
    try:
        for question in checks:
            results.append(ask_check(question, width))
    except CourseQuit:
        print(color("yellow", "\nLesson paused."))
        pause()
        return

    progress["lessons"].add(module["id"])
    save_progress(progress)
    print()
    print(
        color(
            "green",
            "Lesson complete. Checks: "
            + str(sum(1 for r in results if r))
            + "/"
            + str(len(results))
            + ".",
        )
    )
    pause("Press Enter to return to the menu...")


def run_mastery(questions, label, progress):
    width = term_width()
    ids = {q["id"] for q in questions}
    pool = [q for q in questions if q["id"] not in progress["mastered"]]
    clear_screen()
    print(color("bold", "Mastery test: " + label))
    if not pool:
        print(
            color(
                "green",
                "All "
                + str(len(questions))
                + " questions in this set are already mastered. Use reset to review.",
            )
        )
        pause()
        return
    random.shuffle(pool)
    by_id = {q["id"]: q for q in questions}
    queue = [q["id"] for q in pool]
    session = 0
    first_seen = {}
    print(
        str(len(pool))
        + " question(s) to master. Skipped questions return later. Answer every one correctly to finish."
    )
    try:
        while queue:
            qid = queue.pop(0)
            session += 1
            correct = ask_question(by_id[qid], width)
            progress["stats"]["attempts"] += 1
            if correct:
                progress["stats"]["correct"] += 1
                progress["mastered"].add(qid)
                first_seen.setdefault(qid, True)
                save_progress(progress)
                done = len(progress["mastered"] & ids)
                print(
                    color(
                        "green",
                        "  Mastered "
                        + str(done)
                        + "/"
                        + str(len(questions))
                        + ". "
                        + str(len(queue))
                        + " still in the queue.",
                    )
                )
            else:
                progress["stats"]["wrong"] += 1
                first_seen.setdefault(qid, False)
                queue.append(qid)
                print(
                    color(
                        "yellow",
                        "  This one will come back. "
                        + str(len(queue))
                        + " question(s) left in the queue.",
                    )
                )
    except QuitTest:
        print()
        print(color("yellow", "Test paused. Mastered questions are saved."))
        pause()
        return
    first_try = sum(1 for value in first_seen.values() if value)
    print()
    print(color("green", "All questions in this set are mastered."))
    print(
        "  Session attempts: "
        + str(session)
        + "   First-try correct: "
        + str(first_try)
        + "/"
        + str(len(first_seen))
    )
    pause()


def practice(progress):
    module = choose_module("Practice a topic")
    if module is None:
        return
    bank = module_questions(module)
    count = min(5, len(bank))
    picks = random.sample(bank, count)
    width = term_width()
    correct = 0
    try:
        for question in picks:
            if ask_check(question, width):
                correct += 1
                progress["stats"]["correct"] += 1
            else:
                progress["stats"]["wrong"] += 1
            progress["stats"]["attempts"] += 1
    except CourseQuit:
        print(color("yellow", "\nPractice paused."))
        save_progress(progress)
        pause()
        return
    save_progress(progress)
    print()
    print(color("green", "Practice complete: " + str(correct) + "/" + str(count) + " correct."))
    pause()


def show_formulas():
    module = choose_module("Reference sheet")
    if module is None:
        return
    clear_screen()
    print(color("bold", module["title"]))
    print("=" * min(len(module["title"]), 60))
    print()
    for formula in module["formulas"]:
        print(wrap("- " + formula, term_width(), "  "))
    pause()


def show_progress(progress):
    total_lessons = len(MODULES)
    done_lessons = len(progress["lessons"])
    all_ids = {q["id"] for q in QUESTIONS}
    done_questions = len(progress["mastered"] & all_ids)
    print()
    print(color("bold", "Progress"))
    print("  Lessons completed: " + str(done_lessons) + "/" + str(total_lessons))
    print("  Questions mastered: " + str(done_questions) + "/" + str(len(QUESTIONS)))
    print()
    for i, module in enumerate(MODULES, 1):
        bank = module_questions(module)
        done = sum(1 for q in bank if q["id"] in progress["mastered"])
        lesson_mark = "done" if module["id"] in progress["lessons"] else "not done"
        print(
            "  "
            + str(i)
            + ". "
            + module["title"]
            + ": lesson "
            + lesson_mark
            + "; mastery "
            + str(done)
            + "/"
            + str(len(bank))
        )
    stats = progress["stats"]
    print()
    print(
        "  Practice/mastery attempts: "
        + str(stats["attempts"])
        + "   correct: "
        + str(stats["correct"])
        + "   wrong: "
        + str(stats["wrong"])
    )
    if stats["attempts"]:
        accuracy = 100.0 * stats["correct"] / stats["attempts"]
        print("  Accuracy: " + str(round(accuracy, 1)) + "%")
    pause()


def reset_progress(progress):
    print()
    print(color("bold", "Reset progress"))
    for i, module in enumerate(MODULES, 1):
        print("  " + str(i) + ". " + module["title"])
    print("  a. Everything")
    print("  b. Back")
    raw = input(color("yellow", "What should be reset? ")).strip().lower()
    if raw in ("", "b", "back"):
        return
    if raw in ("a", "all", "everything"):
        confirm = input("Reset all lessons, mastery, and stats? [y/N] ").strip().lower()
        if confirm not in ("y", "yes"):
            print(color("dim", "Canceled."))
            return
        progress["lessons"].clear()
        progress["mastered"].clear()
        progress["stats"] = {"attempts": 0, "correct": 0, "wrong": 0}
    elif raw.isdigit() and 1 <= int(raw) <= len(MODULES):
        module = MODULES[int(raw) - 1]
        confirm = input("Reset " + module["title"] + "? [y/N] ").strip().lower()
        if confirm not in ("y", "yes"):
            print(color("dim", "Canceled."))
            return
        progress["lessons"].discard(module["id"])
        for question in module_questions(module):
            progress["mastered"].discard(question["id"])
    else:
        print(color("red", "Invalid choice."))
        return
    save_progress(progress)
    print(color("green", "Reset complete."))
    pause()


def next_lesson(progress):
    for module in MODULES:
        if module["id"] not in progress["lessons"]:
            return module
    return None


def print_banner(progress):
    all_ids = {q["id"] for q in QUESTIONS}
    done_questions = len(progress["mastered"] & all_ids)
    print()
    print(color("bold", "  " + TITLE))
    print(color("dim", "  " + SUBTITLE))
    print(
        color(
            "dim",
            "  Lessons "
            + str(len(progress["lessons"]))
            + "/"
            + str(len(MODULES))
            + "   Mastery "
            + str(done_questions)
            + "/"
            + str(len(QUESTIONS)),
        )
    )
    print(color("dim", "  Progress saved in " + PROGRESS_FILE))
    print("  " + "-" * 56)


def list_lessons(progress):
    print()
    print(color("bold", "Lessons"))
    for i, module in enumerate(MODULES, 1):
        bank = module_questions(module)
        done = sum(1 for q in bank if q["id"] in progress["mastered"])
        mark = "[x]" if module["id"] in progress["lessons"] else "[ ]"
        print(
            "  "
            + mark
            + " "
            + str(i)
            + ". "
            + module["title"]
            + "  (mastery "
            + str(done)
            + "/"
            + str(len(bank))
            + ")"
        )
    pause()


def main_menu(progress):
    while True:
        clear_screen()
        print_banner(progress)
        print()
        print("  1. Continue course")
        print("  2. List lessons")
        print("  3. Jump to a lesson")
        print("  4. Practice a topic (5 questions)")
        print("  5. Mastery test: all topics")
        print("  6. Mastery test: one topic")
        print("  7. Reference sheet")
        print("  8. Progress and statistics")
        print("  9. Reset progress")
        print("  q. Quit")
        raw = input(color("yellow", "\nChoose an option: ")).strip().lower()
        if raw in ("q", "quit", "exit"):
            print(color("dim", "Keep practicing. Good luck."))
            return
        if raw == "1":
            module = next_lesson(progress)
            if module is None:
                print(color("green", "All lessons are complete. Use 3 or 4 to review."))
                pause()
            else:
                run_lesson(module, progress)
        elif raw == "2":
            list_lessons(progress)
        elif raw == "3":
            module = choose_module("Jump to lesson")
            if module is not None:
                run_lesson(module, progress)
        elif raw == "4":
            practice(progress)
        elif raw == "5":
            run_mastery(QUESTIONS, "all topics", progress)
        elif raw == "6":
            module = choose_module("Mastery topic")
            if module is not None:
                run_mastery(module_questions(module), module["title"], progress)
        elif raw == "7":
            show_formulas()
        elif raw == "8":
            show_progress(progress)
        elif raw == "9":
            reset_progress(progress)
        else:
            print(color("red", "Unknown option."))
            pause("Press Enter to continue...")


def run_course(config):
    global PROGRESS_FILE, TITLE, SUBTITLE, MODULES, QUESTIONS
    PROGRESS_FILE = os.path.expanduser(config["progress_file"])
    TITLE = config["title"]
    SUBTITLE = config["subtitle"]
    MODULES = config["modules"]
    QUESTIONS = config["questions"]
    progress = load_progress()
    main_menu(progress)
