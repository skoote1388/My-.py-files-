#!/usr/bin/env python3
"""Reusable mastery-trainer engine for terminal study apps.

A content script builds questions with mc() and typed(), then calls
run_app(config). Progress is stored as JSON so repeated runs resume.
"""

import json
import os
import random
import re
import shutil
import sys
import textwrap

USE_COLOR = sys.stdout.isatty()
COLOR_CODES = {
    "reset": "0",
    "bold": "1",
    "dim": "2",
    "red": "31",
    "green": "32",
    "yellow": "33",
    "blue": "34",
    "magenta": "35",
    "cyan": "36",
}


def color(name, text):
    if not USE_COLOR:
        return text
    return "\033[" + COLOR_CODES[name] + "m" + text + "\033[0m"


def mc(qid, category, question, choices, answer, explanation, shuffle=True):
    choices = list(choices)
    correct = choices[answer]
    if shuffle and len(choices) > 1:
        random.shuffle(choices)
    return {
        "id": qid,
        "category": category,
        "question": question,
        "choices": choices,
        "answer": choices.index(correct),
        "explanation": explanation,
    }


def typed(qid, category, question, answer_text, explanation, accept=None):
    return {
        "id": qid,
        "category": category,
        "question": question,
        "answer_text": answer_text,
        "explanation": explanation,
        "accept": accept or [],
    }


_STATE = {}


def term_width():
    return min(max(shutil.get_terminal_size((80, 24)).columns, 40), 88)


def wrap(text, width, indent=""):
    return textwrap.fill(
        text, width=width, initial_indent=indent, subsequent_indent=indent
    )


def clear_screen():
    if sys.stdout.isatty():
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()


def pause(message="Press Enter to return to the menu..."):
    input(color("dim", "  " + message))


def normalize(text):
    text = text.strip().lower()
    text = text.replace(",", "")
    text = re.sub(r"\s+", " ", text)
    return text.rstrip(".")


def is_typed_correct(question, raw):
    n = normalize(raw)
    accepted = [normalize(question["answer_text"])]
    accepted += [normalize(a) for a in question.get("accept", [])]
    if n in accepted:
        return True
    try:
        expected = float(question["answer_text"].split()[0])
    except (ValueError, IndexError):
        return False
    match = re.search(r"-?\d+(?:\.\d+)?", raw.replace(",", ""))
    if match:
        return abs(float(match.group()) - expected) < 1e-6
    return False


class QuitTest(Exception):
    pass


def ask_question(question, width):
    print()
    print(color("bold", "[" + question["category"] + "]"))
    print(wrap(question["question"], width, "  "))
    choices = question.get("choices")
    letters = "abcd"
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
        while True:
            raw = input(color("cyan", "  Your answer (a-d, skip, quit): ")).strip()
            low = raw.lower()
            if low in ("quit", "q"):
                raise QuitTest
            if low in ("skip", "s"):
                correct = False
                break
            if len(low) == 1 and low in letters[: len(choices)]:
                correct = letters.index(low) == question["answer"]
                break
            if low.isdigit() and 1 <= int(low) <= len(choices):
                correct = int(low) - 1 == question["answer"]
                break
            if any(normalize(raw) == normalize(c) for c in choices):
                correct = normalize(raw) == normalize(choices[question["answer"]])
                break
            print("  Enter a letter, the option number, skip, or quit.")
        correct_text = choices[question["answer"]]
    else:
        raw = input(color("cyan", "  Your answer (skip, quit): ")).strip()
        low = raw.lower()
        if low in ("quit", "q"):
            raise QuitTest
        if low in ("skip", "s"):
            correct = False
        else:
            correct = is_typed_correct(question, raw)
        correct_text = question["answer_text"]

    if correct:
        print(color("green", "  Correct."))
    else:
        print(color("red", "  Incorrect.") + " Correct answer: " + correct_text)
    print()
    print(wrap(question["explanation"], width, "  "))
    print()
    input(color("dim", "  Press Enter to continue..."))
    return correct


def save_progress(progress):
    data = {"mastered": sorted(progress["mastered"]), "stats": progress["stats"]}
    try:
        with open(_STATE["progress_file"], "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
    except OSError as error:
        print(color("yellow", "Could not save progress: " + str(error)))


def load_progress():
    empty = {
        "mastered": set(),
        "stats": {"attempts": 0, "correct": 0, "wrong": 0},
    }
    path = _STATE["progress_file"]
    if not os.path.exists(path):
        return empty
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return empty
    if not isinstance(data, dict):
        return empty
    mastered = data.get("mastered", [])
    if not isinstance(mastered, list):
        mastered = []
    stats = data.get("stats", {})
    if not isinstance(stats, dict):
        stats = {}
    return {
        "mastered": set(str(x) for x in mastered),
        "stats": {
            "attempts": int(stats.get("attempts", 0)),
            "correct": int(stats.get("correct", 0)),
            "wrong": int(stats.get("wrong", 0)),
        },
    }


def category_counts(progress):
    counts = {}
    questions = _STATE["questions"]
    for category in _STATE["categories"]:
        total = sum(1 for q in questions if q["category"] == category)
        done = sum(
            1
            for q in questions
            if q["category"] == category and q["id"] in progress["mastered"]
        )
        counts[category] = (done, total)
    return counts


def run_mastery(questions, label, progress):
    mastered = progress["mastered"]
    total_ids = {q["id"] for q in questions}
    pool = [q for q in questions if q["id"] not in mastered]
    print()
    print(color("bold", "Mastery test: " + label))
    if not pool:
        print(
            color(
                "green",
                "All "
                + str(len(questions))
                + " questions in this set are already mastered. Use reset to review them.",
            )
        )
        pause()
        return
    random.shuffle(pool)
    by_id = {q["id"]: q for q in questions}
    queue = [q["id"] for q in pool]
    first_seen = {}
    session_attempts = 0
    width = term_width()
    print(
        str(len(pool))
        + " question(s) to master. Missed questions return later. Answer every one correctly to finish."
    )
    while queue:
        qid = queue.pop(0)
        question = by_id[qid]
        session_attempts += 1
        try:
            correct = ask_question(question, width)
        except QuitTest:
            print()
            print(color("yellow", "Test paused. Mastered questions are saved."))
            pause()
            return
        progress["stats"]["attempts"] += 1
        if correct:
            progress["stats"]["correct"] += 1
            progress["mastered"].add(qid)
            if qid not in first_seen:
                first_seen[qid] = True
            save_progress(progress)
            done = len(mastered & total_ids)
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
            if qid not in first_seen:
                first_seen[qid] = False
            queue.append(qid)
            print(
                color(
                    "yellow",
                    "  This one will come back. "
                    + str(len(queue))
                    + " question(s) left in the queue.",
                )
            )
    first_try = sum(1 for value in first_seen.values() if value)
    print()
    print(color("green", "All questions in this set are mastered."))
    print(
        "  Session attempts: "
        + str(session_attempts)
        + "   First-try correct: "
        + str(first_try)
        + "/"
        + str(len(first_seen))
    )
    pause()


def show_study():
    print()
    print(color("bold", "Study guide"))
    for i, category in enumerate(_STATE["categories"], 1):
        print("  " + str(i) + ". " + category)
    print("  b. Back")
    raw = input(color("yellow", "Choose a topic: ")).strip().lower()
    if raw in ("", "b", "back"):
        return
    if raw.isdigit() and 1 <= int(raw) <= len(_STATE["categories"]):
        category = _STATE["categories"][int(raw) - 1]
        clear_screen()
        print(color("bold", category))
        print("=" * len(category))
        print(_STATE["study"][category])
        pause()


def choose_category():
    print()
    for i, category in enumerate(_STATE["categories"], 1):
        print("  " + str(i) + ". " + category)
    raw = input(color("yellow", "Choose a topic number: ")).strip()
    if raw.isdigit() and 1 <= int(raw) <= len(_STATE["categories"]):
        return _STATE["categories"][int(raw) - 1]
    print(color("red", "Invalid topic number."))
    return None


def show_progress(progress):
    questions = _STATE["questions"]
    ids = {q["id"] for q in questions}
    done = len(progress["mastered"] & ids)
    print()
    print(color("bold", "Progress"))
    print("  Mastered " + str(done) + "/" + str(len(questions)) + " questions.")
    counts = category_counts(progress)
    for category in _STATE["categories"]:
        d, t = counts[category]
        print("    " + str(d).rjust(2) + "/" + str(t).ljust(2) + "  " + category)
    stats = progress["stats"]
    print()
    print(
        "  Lifetime attempts: "
        + str(stats["attempts"])
        + "   correct: "
        + str(stats["correct"])
        + "   wrong: "
        + str(stats["wrong"])
    )
    if stats["attempts"]:
        accuracy = 100.0 * stats["correct"] / stats["attempts"]
        print("  Overall accuracy: " + str(round(accuracy, 1)) + "%")
    pause()


def reset_progress(progress):
    print()
    print(color("bold", "Reset mastery"))
    for i, category in enumerate(_STATE["categories"], 1):
        print("  " + str(i) + ". " + category)
    print("  a. All topics")
    raw = input(color("yellow", "Which set should be reset? ")).strip().lower()
    if raw in ("a", "all"):
        ids = {q["id"] for q in _STATE["questions"]}
        label = "all topics"
    elif raw.isdigit() and 1 <= int(raw) <= len(_STATE["categories"]):
        category = _STATE["categories"][int(raw) - 1]
        ids = {q["id"] for q in _STATE["questions"] if q["category"] == category}
        label = category
    else:
        print(color("red", "Invalid choice."))
        return
    confirm = input("Reset mastery for " + label + "? [y/N] ").strip().lower()
    if confirm not in ("y", "yes"):
        print(color("dim", "Canceled."))
        return
    progress["mastered"] -= ids
    save_progress(progress)
    print(color("green", "Reset complete."))
    pause()


def show_exam_overview():
    clear_screen()
    print(color("bold", "Exam overview and study plan"))
    print("=" * 30)
    print(_STATE["exam_overview"])
    pause()


def print_banner(progress):
    questions = _STATE["questions"]
    ids = {q["id"] for q in questions}
    done = len(progress["mastered"] & ids)
    print()
    print(color("bold", "  " + _STATE["title"]))
    print(color("dim", "  " + _STATE["subtitle"]))
    print(
        color(
            "dim",
            "  Mastered "
            + str(done)
            + "/"
            + str(len(questions))
            + "   Progress saved in "
            + _STATE["progress_file"],
        )
    )
    print("  " + "-" * 56)


def main_menu(progress):
    extras = _STATE.get("extra_menu", [])
    while True:
        clear_screen()
        print_banner(progress)
        print()
        print("  1. Study guide")
        print("  2. Mastery test: all topics")
        print("  3. Mastery test: one topic")
        print("  4. Progress and statistics")
        print("  5. Reset mastery")
        print("  6. Exam overview and study plan")
        for i, item in enumerate(extras, start=7):
            print("  " + str(i) + ". " + item["label"])
        print("  q. Quit")
        raw = input(color("yellow", "\nChoose an option: ")).strip().lower()
        if raw in ("q", "quit", "exit"):
            print(color("dim", "Keep studying. Good luck."))
            return
        if raw == "1":
            show_study()
        elif raw == "2":
            run_mastery(_STATE["questions"], "all topics", progress)
        elif raw == "3":
            category = choose_category()
            if category:
                subset = [
                    q for q in _STATE["questions"] if q["category"] == category
                ]
                run_mastery(subset, category, progress)
        elif raw == "4":
            show_progress(progress)
        elif raw == "5":
            reset_progress(progress)
        elif raw == "6":
            show_exam_overview()
        elif raw.isdigit() and 7 <= int(raw) < 7 + len(extras):
            extras[int(raw) - 7]["func"]()
        else:
            print(color("red", "Unknown option."))
            pause("Press Enter to continue...")


def run_app(config):
    _STATE.clear()
    _STATE.update(config)
    _STATE.setdefault("extra_menu", [])
    _STATE.setdefault("disclaimer", "Study aid only.")
    clear_screen()
    progress = load_progress()
    print_banner(progress)
    print(color("yellow", "\n  " + _STATE["disclaimer"]))
    input(color("dim", "  Press Enter to begin..."))
    main_menu(progress)
