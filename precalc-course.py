#!/usr/bin/env python3
"""Pre-Calculus interactive course: lessons, examples, checks, mastery."""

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
    mc,
    normalize,
    pause,
    term_width,
    typed,
    wrap,
)

FUN = "Functions & Transformations"
POLY = "Polynomial & Rational Functions"
EXP = "Exponential & Logarithmic Functions"
TRIG1 = "Trigonometry Foundations"
TRIG2 = "Trig Graphs & Inverses"
TRIG3 = "Trig Identities & Equations"
SYS = "Systems, Matrices & Series"
CON = "Conic Sections & Limits"

MODULES = []
QUESTIONS = []

MODULES += [
    {
        "id": "functions",
        "title": "Functions, Domain, and Transformations",
        "category": FUN,
        "sections": [
            (
                "Functions and notation",
                """A function assigns exactly one output to each allowed input.
If f(x) = 3x - 2, then f(4) means substitute x = 4.

Domain: the set of allowed inputs.
Range: the set of possible outputs.
Vertical line test: a graph is a function if no vertical line crosses it
more than once.

Interval notation examples:
  (-inf, 3) U (3, inf)   all real numbers except 3
  [4, inf)               x >= 4
  (1, 3]                 1 < x <= 3""",
            ),
            (
                "Domain restrictions",
                """Find restrictions before simplifying:
  Fraction: denominator != 0.
  Even root: radicand >= 0.
  Logarithm: argument > 0.

Combine restrictions with intersection. For f(x) = sqrt(x - 1)/(x - 3):
  x - 1 >= 0 gives x >= 1.
  x - 3 != 0 gives x != 3.
  Domain: [1, 3) U (3, inf).

Always check the original expression, not a simplified version.""",
            ),
            (
                "Transformations",
                """Start with y = f(x) and build y = a f(b(x - h)) + k.
  a > 1: vertical stretch; 0 < a < 1: vertical compression;
  a < 0: reflect over the x-axis.
  b > 1: horizontal compression by 1/b;
  0 < b < 1: horizontal stretch; b < 0: reflect over the y-axis.
  h > 0: shift right h; h < 0: shift left.
  k > 0: shift up k; k < 0: shift down.

Inside changes affect x and behave opposite to intuition.""",
            ),
            (
                "Composition and inverses",
                """(f o g)(x) = f(g(x)). Work from the inside out.
An inverse f^-1 undoes f:
  f(f^-1(x)) = x and f^-1(f(x)) = x.
To find an inverse: write y = f(x), swap x and y, then solve for y.
Only one-to-one functions have inverses on their full domain. If the graph
fails the horizontal line test, restrict the domain.
The graph of f^-1 is the reflection of f across the line y = x.""",
            ),
        ],
        "examples": [
            {
                "problem": "Find the domain of f(x) = 1/(x - 3) and g(x) = sqrt(x - 4).",
                "steps": [
                    "For f, the denominator cannot be zero: x - 3 != 0.",
                    "So x != 3, and the domain is (-inf, 3) U (3, inf).",
                    "For g, the radicand must be nonnegative: x - 4 >= 0.",
                    "So x >= 4, and the domain is [4, inf).",
                ],
                "answer": "f: x != 3; g: x >= 4.",
            },
            {
                "problem": "Find the inverse of f(x) = 2x + 5.",
                "steps": [
                    "Write y = 2x + 5.",
                    "Swap x and y: x = 2y + 5.",
                    "Solve for y: 2y = x - 5, so y = (x - 5)/2.",
                    "Check: f((x - 5)/2) = 2((x - 5)/2) + 5 = x.",
                ],
                "answer": "f^-1(x) = (x - 5)/2.",
            },
            {
                "problem": "Describe the transformations from y = sqrt(x) to y = -2 sqrt(x + 1) + 3.",
                "steps": [
                    "x + 1 = x - (-1), so the graph shifts left 1.",
                    "The factor -2 stretches vertically by 2 and reflects over the x-axis.",
                    "The +3 shifts the graph up 3.",
                ],
                "answer": "Left 1, vertical stretch by 2, reflection over the x-axis, up 3.",
            },
        ],
        "formulas": [
            "f(x - h) + k shifts the graph right h units and up k units.",
            "Even function: f(-x) = f(x). Odd function: f(-x) = -f(x).",
            "(f o g)(x) = f(g(x)).",
            "To find an inverse: swap x and y, then solve for y.",
        ],
    },
    {
        "id": "polynomials",
        "title": "Polynomial and Rational Functions",
        "category": POLY,
        "sections": [
            (
                "Polynomial basics",
                """p(x) = a_n x^n + ... + a_1 x + a_0, with a_n != 0.
Degree n; leading coefficient a_n.

End behavior:
  Even degree, positive leading: both ends up.
  Even degree, negative leading: both ends down.
  Odd degree, positive leading: left down, right up.
  Odd degree, negative leading: left up, right down.

Zeros: p(c) = 0 means x = c is a zero (an x-intercept).
Multiplicity: odd multiplicity crosses the x-axis; even multiplicity
touches and turns.
A degree-n polynomial has at most n real zeros and at most n - 1 turning points.""",
            ),
            (
                "Division and theorems",
                """Long division or synthetic division divides p(x) by x - c.

Remainder Theorem: the remainder of p(x) / (x - c) is p(c).
Factor Theorem: x - c is a factor of p(x) exactly when p(c) = 0.

Example: p(x) = x^3 - 2x^2 + 4 divided by x - 2 has remainder p(2) = 4.
Synthetic division with 2 on coefficients 1, -2, 0, 4 gives quotient x^2
and remainder 4.""",
            ),
            (
                "Rational functions",
                """f(x) = numerator / denominator. Factor first.

Hole: a factor canceled from both numerator and denominator.
Vertical asymptote: a remaining zero of the denominator.
Horizontal asymptote:
  degree numerator < degree denominator: y = 0.
  degrees equal: y = ratio of leading coefficients.
  degree numerator > degree denominator: no horizontal asymptote.
  If the numerator degree is exactly one more, there is a slant asymptote.

Intercepts: x-intercepts from numerator zeros (not holes);
y-intercept from f(0).""",
            ),
        ],
        "examples": [
            {
                "problem": "Analyze p(x) = x^3 - 4x: factor it, find the zeros, and describe the end behavior.",
                "steps": [
                    "Factor: x^3 - 4x = x(x^2 - 4) = x(x - 2)(x + 2).",
                    "Zeros: x = -2, 0, 2, all multiplicity 1, so the graph crosses at each.",
                    "Degree 3 is odd and the leading coefficient is positive.",
                    "End behavior: down on the left, up on the right.",
                ],
                "answer": "Zeros -2, 0, 2; down left, up right.",
            },
            {
                "problem": "Find the asymptotes and intercepts of f(x) = (x^2 - 9)/(x^2 - 4).",
                "steps": [
                    "Factor: (x - 3)(x + 3) / ((x - 2)(x + 2)). Nothing cancels.",
                    "Vertical asymptotes: x = 2 and x = -2.",
                    "Degrees are equal, so the horizontal asymptote is y = 1 (ratio 1/1).",
                    "x-intercepts at x = 3 and x = -3; y-intercept f(0) = 9/4.",
                ],
                "answer": "Vertical x = +/-2; horizontal y = 1; intercepts x = +/-3, y = 9/4.",
            },
            {
                "problem": "Divide p(x) = x^3 - 2x^2 + 4 by x - 2.",
                "steps": [
                    "Use synthetic division with c = 2 and coefficients 1, -2, 0, 4.",
                    "Bring down 1; multiply by 2 and add: -2 + 2 = 0.",
                    "Multiply 0 by 2 and add: 0 + 0 = 0.",
                    "Multiply 0 by 2 and add: 4 + 0 = 4. The remainder is 4.",
                    "So p(2) = 4 by the Remainder Theorem.",
                ],
                "answer": "Quotient x^2, remainder 4.",
            },
        ],
        "formulas": [
            "Even degree: both ends match. Odd degree: ends go opposite ways.",
            "Positive leading coefficient: right end goes up.",
            "Remainder Theorem: remainder of p(x)/(x - c) is p(c).",
            "Factor Theorem: x - c is a factor exactly when p(c) = 0.",
            "Vertical asymptote: remaining denominator zero after canceling.",
            "Horizontal asymptote: compare degrees; equal degrees give ratio of leading coefficients.",
        ],
    },
]

QUESTIONS += [
    mc(
        "fun-domain-rational",
        FUN,
        "What is the domain of f(x) = 1/(x - 5)?",
        ["x != 5", "x >= 5", "x > 5", "All real numbers"],
        0,
        "The denominator cannot be zero, so x - 5 != 0 and x != 5.",
    ),
    typed(
        "fun-evaluate",
        FUN,
        "If f(x) = 3x - 2, what is f(4)?",
        "10",
        "Substitute x = 4: f(4) = 3(4) - 2 = 12 - 2 = 10.",
        accept=["10.0"],
    ),
    mc(
        "fun-inverse-linear",
        FUN,
        "What is the inverse of f(x) = 2x + 7?",
        ["(x - 7)/2", "(x + 7)/2", "2x - 7", "x/2 - 7"],
        0,
        "Write y = 2x + 7, swap x and y, then solve: x = 2y + 7 gives y = (x - 7)/2.",
    ),
    mc(
        "fun-shift",
        FUN,
        "How does the graph of g(x) = f(x - 3) + 2 compare with the graph of f?",
        ["Right 3, up 2", "Left 3, up 2", "Right 2, up 3", "Left 2, down 3"],
        0,
        "x - 3 shifts right 3, and the +2 outside shifts up 2.",
    ),
    mc(
        "fun-even",
        FUN,
        "Which function is even?",
        ["x^2", "x^3", "x", "x + 1"],
        0,
        "A function is even when f(-x) = f(x). For x^2, (-x)^2 = x^2.",
    ),
    mc(
        "fun-domain-root",
        FUN,
        "What is the domain of g(x) = sqrt(x - 4)?",
        ["x >= 4", "x > 4", "x <= 4", "All real numbers"],
        0,
        "The radicand must be nonnegative: x - 4 >= 0, so x >= 4.",
    ),
    typed(
        "fun-compose-value",
        FUN,
        "If f(x) = x^2 and g(x) = x + 1, what is f(g(2))?",
        "9",
        "Work inside out: g(2) = 2 + 1 = 3, then f(3) = 3^2 = 9.",
        accept=["9.0"],
    ),
    mc(
        "fun-compose-formula",
        FUN,
        "If f(x) = x^2 and g(x) = x + 1, what is (f o g)(x)?",
        ["(x + 1)^2", "x^2 + 1", "x^2 + x + 1", "x + 1"],
        0,
        "(f o g)(x) = f(g(x)) = f(x + 1) = (x + 1)^2.",
    ),
    mc(
        "poly-end-behavior",
        POLY,
        "What is the end behavior of p(x) = -2x^4 + 3x?",
        ["Both ends down", "Both ends up", "Left down, right up", "Left up, right down"],
        0,
        "Degree 4 is even and the leading coefficient -2 is negative, so both ends go down.",
    ),
    mc(
        "poly-multiplicity",
        POLY,
        "If a polynomial has a zero of multiplicity 2, what does its graph do at that zero?",
        ["Touches and turns", "Crosses straight through", "Has a vertical asymptote", "Has a hole"],
        0,
        "Even multiplicity means the graph touches the x-axis and turns around. Odd multiplicity crosses.",
    ),
    typed(
        "poly-remainder",
        POLY,
        "What is the remainder when p(x) = x^3 - 2x^2 + 4 is divided by x - 2?",
        "4",
        "By the Remainder Theorem, the remainder is p(2) = 8 - 8 + 4 = 4.",
        accept=["4.0"],
    ),
    mc(
        "poly-vertical-asymptote",
        POLY,
        "What are the vertical asymptotes of f(x) = (x + 1)/(x^2 - 9)?",
        ["x = 3 and x = -3", "x = -1", "x = 0", "y = 1"],
        0,
        "Factor the denominator: x^2 - 9 = (x - 3)(x + 3). Nothing cancels, so x = 3 and x = -3 are vertical asymptotes.",
    ),
    mc(
        "poly-horizontal-asymptote",
        POLY,
        "What is the horizontal asymptote of f(x) = (3x^2 + 1)/(x^2 - 5)?",
        ["y = 3", "y = 1", "y = 0", "No horizontal asymptote"],
        0,
        "The degrees are equal, so the horizontal asymptote is the ratio of leading coefficients: 3/1 = 3.",
    ),
    typed(
        "poly-hole",
        POLY,
        "At what x-value does f(x) = (x^2 - 4)/(x - 2) have a hole?",
        "2",
        "Factor: (x - 2)(x + 2)/(x - 2). The canceled factor x - 2 creates a hole at x = 2.",
        accept=["2.0", "x=2"],
    ),
    mc(
        "poly-factor-theorem",
        POLY,
        "According to the Factor Theorem, x - 3 is a factor of p(x) exactly when which is true?",
        ["p(3) = 0", "p(0) = 3", "p(-3) = 0", "p(3) = 3"],
        0,
        "x - c is a factor exactly when p(c) = 0. Here c = 3, so x - 3 is a factor exactly when p(3) = 0.",
    ),
    mc(
        "poly-slant",
        POLY,
        "When does a rational function have a slant asymptote?",
        [
            "The numerator degree is exactly one more than the denominator degree",
            "The degrees are equal",
            "The numerator degree is less than the denominator degree",
            "The denominator degree is one more than the numerator degree",
        ],
        0,
        "A slant asymptote occurs when the numerator degree is exactly one more than the denominator degree.",
    ),
]

MODULES += [
    {
        "id": "exponential",
        "title": "Exponential and Logarithmic Functions",
        "category": EXP,
        "sections": [
            (
                "Exponential functions",
                """f(x) = a^x, where a > 0 and a != 1.
  a > 1 gives growth; 0 < a < 1 gives decay.
The graph passes through (0, 1), has horizontal asymptote y = 0,
domain all real numbers, and range (0, inf).
e is about 2.71828, the natural base.
Transformations work as before: y = a^(x - h) + k shifts right h and up k.""",
            ),
            (
                "Logarithms",
                """y = log_b(x) means b^y = x.
A logarithm is the inverse of an exponential.
Domain: x > 0. Range: all real numbers.
Common log: log(x) means log_10(x).
Natural log: ln(x) means log_e(x).
Key values: log_b(1) = 0, log_b(b) = 1, and b^(log_b x) = x.""",
            ),
            (
                "Properties and solving",
                """Properties:
  log_b(m n) = log_b(m) + log_b(n)
  log_b(m/n) = log_b(m) - log_b(n)
  log_b(m^p) = p log_b(m)
  log_b(x) = ln(x)/ln(b)        change of base

Solving exponential equations:
  If bases match, set exponents equal: 2^(x+1) = 2^4 -> x + 1 = 4.
  Otherwise take a logarithm of both sides.
Solving logarithmic equations:
  Rewrite as an exponential. Check that every argument stays positive.""",
            ),
            (
                "Applications",
                """Compound interest: A = P(1 + r/n)^(n t).
Continuous compounding: A = P e^(r t).
Exponential growth/decay: A = A_0 e^(k t), with k > 0 for growth and k < 0
for decay.
P is principal, r is the annual rate as a decimal, n is the number of
compounds per year, and t is time in years.""",
            ),
        ],
        "examples": [
            {
                "problem": "Solve 2^(x + 1) = 16.",
                "steps": [
                    "Write 16 as a power of 2: 16 = 2^4.",
                    "So 2^(x + 1) = 2^4.",
                    "Matching bases gives x + 1 = 4.",
                    "Therefore x = 3.",
                ],
                "answer": "x = 3.",
            },
            {
                "problem": "Solve log_2(x - 1) = 3.",
                "steps": [
                    "Rewrite the logarithm as an exponential: x - 1 = 2^3.",
                    "2^3 = 8, so x - 1 = 8.",
                    "Therefore x = 9.",
                    "Check: x - 1 = 8 > 0, so the solution is valid.",
                ],
                "answer": "x = 9.",
            },
            {
                "problem": "Find the value of $1000 invested at 5% compounded monthly for 2 years.",
                "steps": [
                    "Use A = P(1 + r/n)^(n t).",
                    "P = 1000, r = 0.05, n = 12, and t = 2.",
                    "A = 1000(1 + 0.05/12)^(24).",
                    "A = 1000(1.0041667)^24 is about 1104.94.",
                ],
                "answer": "About $1104.94.",
            },
        ],
        "formulas": [
            "y = log_b(x) is equivalent to b^y = x.",
            "log_b(m n) = log_b(m) + log_b(n).",
            "log_b(m/n) = log_b(m) - log_b(n).",
            "log_b(m^p) = p log_b(m).",
            "Change of base: log_b(x) = ln(x)/ln(b).",
            "Compound interest: A = P(1 + r/n)^(n t).",
            "Continuous compounding: A = P e^(r t).",
        ],
    },
    {
        "id": "trig-foundations",
        "title": "Trigonometry Foundations",
        "category": TRIG1,
        "sections": [
            (
                "Angles and radians",
                """A full rotation is 360 degrees or 2 pi radians.
Conversion: radians = degrees * pi/180; degrees = radians * 180/pi.
Coterminal angles differ by 360 degrees or 2 pi.
The reference angle is the acute angle to the x-axis.
Arc length: s = r theta, with theta in radians.
Sector area: A = (1/2) r^2 theta.""",
            ),
            (
                "The unit circle",
                """On the unit circle, the point at angle theta is (cos theta, sin theta).
Special angles to memorize:
  0, pi/6, pi/4, pi/3, pi/2 and their quadrant relatives.
Signs by quadrant (ASTC):
  Quadrant I: all positive.
  Quadrant II: sin positive, cos and tan negative.
  Quadrant III: tan positive, sin and cos negative.
  Quadrant IV: cos positive, sin and tan negative.""",
            ),
            (
                "Right triangle trigonometry",
                """SOH-CAH-TOA:
  sin theta = opposite / hypotenuse
  cos theta = adjacent / hypotenuse
  tan theta = opposite / adjacent
Reciprocals:
  csc theta = 1/sin theta, sec theta = 1/cos theta, cot theta = 1/tan theta.
Pythagorean identity: sin^2 theta + cos^2 theta = 1.""",
            ),
            (
                "Law of sines and cosines",
                """Law of Sines: a/sin A = b/sin B = c/sin C.
Law of Cosines: c^2 = a^2 + b^2 - 2 a b cos C.
Use the Law of Cosines for SAS or SSS; use the Law of Sines for AAS, ASA,
or SSA (check for the ambiguous case).
Triangle area: (1/2) a b sin C.""",
            ),
        ],
        "examples": [
            {
                "problem": "Convert 150 degrees to radians and find its reference angle.",
                "steps": [
                    "Multiply by pi/180: 150 * pi/180 = 5 pi/6.",
                    "150 degrees is in Quadrant II.",
                    "The reference angle is 180 - 150 = 30 degrees, or pi/6.",
                ],
                "answer": "5 pi/6 radians; reference angle 30 degrees (pi/6).",
            },
            {
                "problem": "Find sin(7 pi/6) and cos(7 pi/6).",
                "steps": [
                    "7 pi/6 is in Quadrant III with reference angle pi/6.",
                    "In Quadrant III, sine and cosine are both negative.",
                    "sin(pi/6) = 1/2 and cos(pi/6) = sqrt(3)/2.",
                    "Therefore sin(7 pi/6) = -1/2 and cos(7 pi/6) = -sqrt(3)/2.",
                ],
                "answer": "sin = -1/2; cos = -sqrt(3)/2.",
            },
            {
                "problem": "A right triangle has hypotenuse 13 and opposite side 5. Find sin, cos, and tan of the angle.",
                "steps": [
                    "The adjacent side is sqrt(13^2 - 5^2) = sqrt(169 - 25) = sqrt(144) = 12.",
                    "sin = opposite/hypotenuse = 5/13.",
                    "cos = adjacent/hypotenuse = 12/13.",
                    "tan = opposite/adjacent = 5/12.",
                ],
                "answer": "sin = 5/13, cos = 12/13, tan = 5/12.",
            },
        ],
        "formulas": [
            "radians = degrees * pi/180.",
            "Unit circle point: (cos theta, sin theta).",
            "sin^2 theta + cos^2 theta = 1.",
            "Arc length: s = r theta (theta in radians).",
            "Sector area: A = (1/2) r^2 theta.",
            "Law of Cosines: c^2 = a^2 + b^2 - 2 a b cos C.",
        ],
    },
]

QUESTIONS += [
    typed(
        "exp-log-value",
        EXP,
        "What is log_3(81)?",
        "4",
        "Because 3^4 = 81, log_3(81) = 4.",
        accept=["4.0"],
    ),
    typed(
        "exp-solve-simple",
        EXP,
        "Solve 3^x = 27 for x.",
        "3",
        "Since 27 = 3^3, matching bases gives x = 3.",
        accept=["3.0"],
    ),
    mc(
        "exp-log-domain",
        EXP,
        "What is the domain of f(x) = ln(x - 2)?",
        ["x > 2", "x >= 2", "x != 2", "All real numbers"],
        0,
        "The argument of a logarithm must be positive: x - 2 > 0, so x > 2.",
    ),
    mc(
        "exp-log-product",
        EXP,
        "Which expression is equal to log(ab)?",
        ["log(a) + log(b)", "log(a) log(b)", "log(a) - log(b)", "a log(b)"],
        0,
        "The product property of logarithms says log(ab) = log(a) + log(b).",
    ),
    mc(
        "exp-change-base",
        EXP,
        "Which is the change-of-base formula for log_b(x)?",
        ["ln(x)/ln(b)", "ln(b)/ln(x)", "ln(x) ln(b)", "x/ln(b)"],
        0,
        "Change of base: log_b(x) = ln(x)/ln(b). Any consistent base works.",
    ),
    typed(
        "exp-interest",
        EXP,
        "How much is $2000 at 4% compounded annually for 3 years? Round to cents.",
        "2249.73",
        "A = 2000(1.04)^3 = 2000(1.124864) = 2249.728, which rounds to $2249.73.",
        accept=["2249.728", "$2249.73", "2249.7"],
    ),
    typed(
        "exp-e-zero",
        EXP,
        "What is e^0?",
        "1",
        "Any nonzero base raised to the zero power is 1, including e.",
        accept=["1.0"],
    ),
    mc(
        "exp-decay",
        EXP,
        "Does f(x) = 0.8^x model growth or decay?",
        ["Decay, because 0 < 0.8 < 1", "Growth, because 0.8 > 0", "Neither", "Both, depending on x"],
        0,
        "For a^x, 0 < a < 1 gives exponential decay. Here a = 0.8.",
    ),
    mc(
        "trig-degrees-radians",
        TRIG1,
        "What is 60 degrees in radians?",
        ["pi/3", "pi/6", "pi/4", "2 pi/3"],
        0,
        "Multiply by pi/180: 60 pi/180 = pi/3.",
    ),
    mc(
        "trig-sin-30",
        TRIG1,
        "What is sin(pi/6)?",
        ["1/2", "sqrt(2)/2", "sqrt(3)/2", "1"],
        0,
        "pi/6 is 30 degrees, and sin(30 degrees) = 1/2.",
    ),
    mc(
        "trig-cos-pi",
        TRIG1,
        "What is cos(pi)?",
        ["-1", "0", "1", "Undefined"],
        0,
        "On the unit circle, pi radians is the point (-1, 0), so cos(pi) = -1.",
    ),
    mc(
        "trig-reference",
        TRIG1,
        "What is the reference angle of 210 degrees?",
        ["30 degrees", "60 degrees", "45 degrees", "210 degrees"],
        0,
        "210 degrees is in Quadrant III. The reference angle is 210 - 180 = 30 degrees.",
    ),
    mc(
        "trig-quadrant-two",
        TRIG1,
        "In Quadrant II, which signs are correct for sine and cosine?",
        [
            "sin positive, cos negative",
            "sin negative, cos positive",
            "Both positive",
            "Both negative",
        ],
        0,
        "ASTC: Quadrant II has sine positive and cosine negative.",
    ),
    mc(
        "trig-law-cosines",
        TRIG1,
        "Which is the Law of Cosines?",
        [
            "c^2 = a^2 + b^2 - 2ab cos C",
            "c^2 = a^2 + b^2",
            "a/sin A = b/sin B",
            "sin^2 C + cos^2 C = 1",
        ],
        0,
        "The Law of Cosines is c^2 = a^2 + b^2 - 2ab cos C. It generalizes the Pythagorean theorem.",
    ),
    mc(
        "trig-tan-ratio",
        TRIG1,
        "Which ratio equals tan(theta)?",
        ["sin(theta)/cos(theta)", "cos(theta)/sin(theta)", "1/sin(theta)", "1/cos(theta)"],
        0,
        "tan(theta) = sin(theta)/cos(theta). It is undefined when cos(theta) = 0.",
    ),
    typed(
        "trig-arc-length",
        TRIG1,
        "A circle has radius 4 and central angle pi/3. What is the arc length?",
        "4pi/3",
        "Arc length s = r theta = 4(pi/3) = 4pi/3.",
        accept=["4π/3", "4/3pi", "4/3 pi", "4.19"],
    ),
]

MODULES += [
    {
        "id": "trig-graphs",
        "title": "Graphs of Trigonometric Functions",
        "category": TRIG2,
        "sections": [
            (
                "Sine and cosine graphs",
                """For y = A sin(B(x - C)) + D:
  amplitude = |A|
  period = 2 pi / |B|
  phase shift = C (right if C > 0, left if C < 0)
  midline = y = D
  maximum = D + |A|; minimum = D - |A|
Cosine has the same shape shifted left pi/2, and cos(0) = 1.
A negative A reflects the graph over its midline.""",
            ),
            (
                "Tangent and cotangent",
                """y = tan(x) has period pi and no amplitude.
Vertical asymptotes occur where cos(x) = 0:
  x = pi/2 + k pi for any integer k.
y = cot(x) has period pi and vertical asymptotes where sin(x) = 0:
  x = k pi.
The graph of tan rises from -inf to +inf between consecutive asymptotes.""",
            ),
            (
                "Inverse trigonometric functions",
                """arcsin(x): domain [-1, 1], range [-pi/2, pi/2].
arccos(x): domain [-1, 1], range [0, pi].
arctan(x): domain all reals, range (-pi/2, pi/2).
The restricted ranges make each inverse a function.
When composing, the answer must lie in the inverse function's range.
Example: arccos(-1/2) = 2 pi/3 because 2 pi/3 is in [0, pi] and cos(2 pi/3) = -1/2.""",
            ),
        ],
        "examples": [
            {
                "problem": "Find the amplitude, period, phase shift, and midline of y = 3 sin(2(x - pi/4)) + 1.",
                "steps": [
                    "Amplitude = |3| = 3.",
                    "Period = 2 pi / |2| = pi.",
                    "Phase shift = pi/4 to the right.",
                    "Midline = y = 1; maximum = 4 and minimum = -2.",
                ],
                "answer": "Amplitude 3, period pi, phase shift pi/4 right, midline y = 1.",
            },
            {
                "problem": "Evaluate arccos(-1/2).",
                "steps": [
                    "We need the angle in [0, pi] whose cosine is -1/2.",
                    "Cosine is negative in Quadrants II and III, but arccos only uses [0, pi].",
                    "The reference angle is pi/3, so the angle is pi - pi/3 = 2 pi/3.",
                ],
                "answer": "2 pi/3.",
            },
            {
                "problem": "Describe y = -2 cos(4x) + 3.",
                "steps": [
                    "Amplitude = |-2| = 2.",
                    "Period = 2 pi / 4 = pi/2.",
                    "The negative sign reflects cosine over its midline.",
                    "Midline = y = 3; maximum = 5 and minimum = 1.",
                ],
                "answer": "Amplitude 2, period pi/2, reflected, midline y = 3.",
            },
        ],
        "formulas": [
            "y = A sin(B(x - C)) + D: amplitude |A|, period 2 pi/|B|.",
            "Phase shift C; midline y = D.",
            "tan x and cot x have period pi.",
            "tan x asymptotes: x = pi/2 + k pi.",
            "arcsin range [-pi/2, pi/2]; arccos range [0, pi]; arctan range (-pi/2, pi/2).",
        ],
    },
    {
        "id": "trig-identities",
        "title": "Trigonometric Identities and Equations",
        "category": TRIG3,
        "sections": [
            (
                "Fundamental identities",
                """Reciprocal:
  csc x = 1/sin x, sec x = 1/cos x, cot x = 1/tan x.
Quotient:
  tan x = sin x / cos x, cot x = cos x / sin x.
Pythagorean:
  sin^2 x + cos^2 x = 1
  1 + tan^2 x = sec^2 x
  1 + cot^2 x = csc^2 x
Even/odd:
  sin(-x) = -sin x, cos(-x) = cos x, tan(-x) = -tan x.""",
            ),
            (
                "Sum, difference, and double-angle",
                """sin(a + b) = sin a cos b + cos a sin b
sin(a - b) = sin a cos b - cos a sin b
cos(a + b) = cos a cos b - sin a sin b
cos(a - b) = cos a cos b + sin a sin b
tan(a + b) = (tan a + tan b)/(1 - tan a tan b)

Double-angle:
  sin(2x) = 2 sin x cos x
  cos(2x) = cos^2 x - sin^2 x = 2 cos^2 x - 1 = 1 - 2 sin^2 x.""",
            ),
            (
                "Solving trig equations",
                """1. Isolate the trig function or use an identity to simplify.
2. Find solutions in one period.
3. Add k periods for all real solutions, or restrict to the requested interval.
4. Check for extraneous solutions, especially after squaring.

Example: 2 sin x - 1 = 0 gives sin x = 1/2.
On [0, 2 pi), the solutions are x = pi/6 and x = 5 pi/6.""",
            ),
        ],
        "examples": [
            {
                "problem": "Simplify (1 - cos^2 x)/sin x, assuming sin x != 0.",
                "steps": [
                    "Use sin^2 x + cos^2 x = 1, so 1 - cos^2 x = sin^2 x.",
                    "Substitute: sin^2 x / sin x.",
                    "Cancel one factor of sin x.",
                ],
                "answer": "sin x.",
            },
            {
                "problem": "Solve 2 sin x - 1 = 0 on [0, 2 pi).",
                "steps": [
                    "Isolate sine: 2 sin x = 1, so sin x = 1/2.",
                    "Sine is positive in Quadrants I and II.",
                    "The reference angle is pi/6.",
                    "Solutions: x = pi/6 and x = pi - pi/6 = 5 pi/6.",
                ],
                "answer": "x = pi/6 and x = 5 pi/6.",
            },
            {
                "problem": "Solve 2 cos^2 x - 1 = 0 on [0, 2 pi).",
                "steps": [
                    "2 cos^2 x = 1, so cos^2 x = 1/2.",
                    "Thus cos x = sqrt(2)/2 or cos x = -sqrt(2)/2.",
                    "Cosine equals +/-sqrt(2)/2 at the angles pi/4, 3 pi/4, 5 pi/4, 7 pi/4.",
                ],
                "answer": "x = pi/4, 3 pi/4, 5 pi/4, 7 pi/4.",
            },
        ],
        "formulas": [
            "sin^2 x + cos^2 x = 1.",
            "1 + tan^2 x = sec^2 x.",
            "tan x = sin x / cos x.",
            "sin(2x) = 2 sin x cos x.",
            "cos(2x) = cos^2 x - sin^2 x.",
            "sec x = 1/cos x.",
        ],
    },
]

QUESTIONS += [
    mc(
        "graph-period-sin",
        TRIG2,
        "What is the period of y = sin(3x)?",
        ["2 pi/3", "3 pi", "2 pi", "pi/3"],
        0,
        "For sin(Bx), the period is 2 pi/|B|. Here B = 3, so the period is 2 pi/3.",
    ),
    mc(
        "graph-amplitude",
        TRIG2,
        "What is the amplitude of y = -2 cos(x)?",
        ["2", "-2", "1", "pi"],
        0,
        "Amplitude is |A|, so |-2| = 2. The negative sign reflects the graph.",
    ),
    mc(
        "graph-phase-shift",
        TRIG2,
        "How is y = sin(x - pi/6) shifted from y = sin(x)?",
        ["pi/6 right", "pi/6 left", "pi/6 up", "pi/6 down"],
        0,
        "x - pi/6 = x - h with h = pi/6, so the graph shifts right pi/6.",
    ),
    mc(
        "graph-arcsin-range",
        TRIG2,
        "What is the range of arcsin(x)?",
        ["[-pi/2, pi/2]", "[0, pi]", "(-pi/2, pi/2)", "All real numbers"],
        0,
        "The inverse sine is restricted to [-pi/2, pi/2] so that it is a function.",
    ),
    mc(
        "graph-arctan-one",
        TRIG2,
        "What is arctan(1)?",
        ["pi/4", "pi/2", "pi", "pi/6"],
        0,
        "tan(pi/4) = 1, and pi/4 is in the range (-pi/2, pi/2) of arctan.",
    ),
    mc(
        "graph-tan-asymptotes",
        TRIG2,
        "Where does y = tan(x) have vertical asymptotes?",
        ["x = pi/2 + k pi", "x = k pi", "x = pi/4 + k pi", "x = 2 pi k"],
        0,
        "tan(x) = sin(x)/cos(x), so asymptotes occur where cos(x) = 0: x = pi/2 + k pi.",
    ),
    mc(
        "graph-cos-zero",
        TRIG2,
        "What is cos(0)?",
        ["1", "0", "-1", "Undefined"],
        0,
        "On the unit circle, angle 0 is the point (1, 0), so cos(0) = 1.",
    ),
    mc(
        "graph-tan-period",
        TRIG2,
        "What is the period of y = tan(x)?",
        ["pi", "2 pi", "pi/2", "2"],
        0,
        "Tangent repeats every pi radians, not 2 pi.",
    ),
    mc(
        "ident-pythagorean",
        TRIG3,
        "Which identity is always true?",
        ["sin^2 x + cos^2 x = 1", "sin x + cos x = 1", "tan x = cos x/sin x", "sin(2x) = sin x"],
        0,
        "The Pythagorean identity is sin^2 x + cos^2 x = 1 for every x.",
    ),
    mc(
        "ident-sec",
        TRIG3,
        "Which identity is correct?",
        ["1 + tan^2 x = sec^2 x", "1 + tan^2 x = csc^2 x", "1 - tan^2 x = sec^2 x", "tan^2 x = sec^2 x"],
        0,
        "Divide sin^2 x + cos^2 x = 1 by cos^2 x to get tan^2 x + 1 = sec^2 x.",
    ),
    mc(
        "ident-double-sin",
        TRIG3,
        "Which is the double-angle identity for sine?",
        ["sin(2x) = 2 sin x cos x", "sin(2x) = sin x cos x", "sin(2x) = 2 sin x", "sin(2x) = cos^2 x - sin^2 x"],
        0,
        "The double-angle identity is sin(2x) = 2 sin x cos x.",
    ),
    mc(
        "ident-solve-sin-zero",
        TRIG3,
        "Solve sin x = 0 on [0, 2 pi).",
        ["x = 0 and x = pi", "x = pi/2 only", "x = pi/2 and x = 3 pi/2", "x = pi only"],
        0,
        "Sine is zero at the x-axis crossings: x = 0 and x = pi in one period.",
    ),
    mc(
        "ident-double-cos",
        TRIG3,
        "Which expression equals cos(2x)?",
        ["cos^2 x - sin^2 x", "sin^2 x - cos^2 x", "2 sin x cos x", "1 + 2 sin^2 x"],
        0,
        "cos(2x) = cos^2 x - sin^2 x, which also equals 2 cos^2 x - 1 or 1 - 2 sin^2 x.",
    ),
    mc(
        "ident-tan-quotient",
        TRIG3,
        "Which quotient identity is correct?",
        ["tan x = sin x / cos x", "tan x = cos x / sin x", "tan x = 1 / sin x", "tan x = 1 / cos x"],
        0,
        "Tangent is sine divided by cosine. Cotangent is cosine divided by sine.",
    ),
    mc(
        "ident-solve-cos-half",
        TRIG3,
        "Solve cos x = 1/2 on [0, 2 pi).",
        ["x = pi/3 and x = 5 pi/3", "x = pi/6 and x = 5 pi/6", "x = pi/3 only", "x = 2 pi/3 and x = 4 pi/3"],
        0,
        "Cosine is positive in Quadrants I and IV. The reference angle is pi/3, giving pi/3 and 2 pi - pi/3 = 5 pi/3.",
    ),
    mc(
        "ident-sec-definition",
        TRIG3,
        "Which is equal to sec x?",
        ["1/cos x", "1/sin x", "cos x/sin x", "sin x/cos x"],
        0,
        "Secant is the reciprocal of cosine: sec x = 1/cos x.",
    ),
]

MODULES += [
    {
        "id": "systems-series",
        "title": "Systems, Matrices, and Series",
        "category": SYS,
        "sections": [
            (
                "Systems of equations",
                """Solve two equations by substitution or elimination.
Elimination: add or subtract equations to remove a variable.
A 2x2 system can have:
  one solution (lines cross),
  no solution (parallel lines, inconsistent),
  infinitely many solutions (same line, dependent).
For three variables, eliminate one variable at a time.""",
            ),
            (
                "Matrices and determinants",
                """A matrix has dimensions rows x columns.
Add or subtract matrices with the same dimensions.
Multiply A (m x n) by B (n x p): the inner dimensions must match.
The product has dimensions m x p.

For A = [[a, b], [c, d]]:
  determinant det(A) = ad - bc.
  inverse A^-1 = (1/det(A)) [[d, -b], [-c, a]], if det(A) != 0.
Solve AX = B by X = A^-1 B, or by row reduction.""",
            ),
            (
                "Sequences and series",
                """Arithmetic sequence: a_n = a_1 + (n - 1)d.
Arithmetic sum: S_n = n/2 (a_1 + a_n), or n/2 (2a_1 + (n - 1)d).

Geometric sequence: a_n = a_1 r^(n - 1).
Geometric sum: S_n = a_1 (1 - r^n)/(1 - r), for r != 1.
Infinite geometric sum: S = a_1/(1 - r), when |r| < 1.

Sigma notation: sum from k = 1 to n of a_k.
Binomial theorem: (a + b)^n = sum C(n, k) a^(n-k) b^k.
Binomial coefficient: C(n, k) = n!/(k!(n-k)!).""",
            ),
        ],
        "examples": [
            {
                "problem": "Solve the system x + y = 5 and 2x - y = 1.",
                "steps": [
                    "Add the equations: (x + y) + (2x - y) = 5 + 1.",
                    "This gives 3x = 6, so x = 2.",
                    "Substitute into x + y = 5: 2 + y = 5, so y = 3.",
                    "Check in the second equation: 2(2) - 3 = 1.",
                ],
                "answer": "x = 2, y = 3.",
            },
            {
                "problem": "For A = [[2, 1], [1, 1]], find A^-1 and solve AX = [5, 3].",
                "steps": [
                    "det(A) = (2)(1) - (1)(1) = 1.",
                    "A^-1 = (1/1) [[1, -1], [-1, 2]] = [[1, -1], [-1, 2]].",
                    "X = A^-1 [5, 3] = [1(5) + (-1)(3), -1(5) + 2(3)].",
                    "X = [2, 1], so x = 2 and y = 1.",
                ],
                "answer": "x = 2, y = 1.",
            },
            {
                "problem": "For the arithmetic sequence 3, 7, 11, ..., find a_10 and S_10.",
                "steps": [
                    "a_1 = 3 and d = 4.",
                    "a_10 = 3 + (10 - 1)(4) = 3 + 36 = 39.",
                    "S_10 = 10/2 (a_1 + a_10) = 5(3 + 39).",
                    "S_10 = 5(42) = 210.",
                ],
                "answer": "a_10 = 39; S_10 = 210.",
            },
        ],
        "formulas": [
            "Arithmetic: a_n = a_1 + (n - 1)d.",
            "Arithmetic sum: S_n = n/2 (a_1 + a_n).",
            "Geometric: a_n = a_1 r^(n - 1).",
            "Geometric sum: S_n = a_1(1 - r^n)/(1 - r).",
            "Infinite geometric sum: S = a_1/(1 - r) when |r| < 1.",
            "det [[a, b], [c, d]] = ad - bc.",
            "C(n, k) = n!/(k!(n-k)!).",
        ],
    },
    {
        "id": "conics-limits",
        "title": "Conic Sections and an Introduction to Limits",
        "category": CON,
        "sections": [
            (
                "Conic sections",
                """Circle: (x - h)^2 + (y - k)^2 = r^2. Center (h, k), radius r.
Parabola: y - k = a(x - h)^2 opens up if a > 0, down if a < 0.
  x - h = a(y - k)^2 opens right if a > 0, left if a < 0.
Ellipse: (x - h)^2/a^2 + (y - k)^2/b^2 = 1.
  If a > b, the major axis is horizontal with length 2a.
Hyperbola: (x - h)^2/a^2 - (y - k)^2/b^2 = 1 opens left and right.
  The y-term positive version opens up and down.""",
            ),
            (
                "Limits",
                """lim (x -> c) f(x) = L means f(x) gets arbitrarily close to L as x
approaches c. The value f(c) does not have to equal L.

Strategies:
  Try direct substitution first.
  If you get 0/0, factor and cancel, rationalize, or simplify.
  One-sided limits use x -> c^- and x -> c^+.
  lim (x -> infinity) 1/x = 0; compare highest powers for rational functions.
Limit laws: sums, products, quotients (denominator limit nonzero), and powers.""",
            ),
            (
                "Continuity",
                """f is continuous at x = c when all three hold:
  1. f(c) is defined.
  2. lim (x -> c) f(x) exists.
  3. lim (x -> c) f(x) = f(c).

Polynomials and sine/cosine are continuous everywhere.
Rational functions are continuous except where the denominator is zero.
A removable discontinuity is a hole; a jump or infinite discontinuity is not
removable.""",
            ),
        ],
        "examples": [
            {
                "problem": "Identify the center and radius of (x - 2)^2 + (y + 1)^2 = 9.",
                "steps": [
                    "Compare with (x - h)^2 + (y - k)^2 = r^2.",
                    "h = 2 and y + 1 = y - (-1), so k = -1.",
                    "r^2 = 9, so r = 3.",
                ],
                "answer": "Center (2, -1), radius 3.",
            },
            {
                "problem": "For x^2/25 + y^2/9 = 1, find the center and the major axis.",
                "steps": [
                    "The center is (0, 0).",
                    "The larger denominator is under x: a^2 = 25, so a = 5.",
                    "The major axis is horizontal with length 2a = 10.",
                    "The minor axis is vertical with length 2b = 6.",
                ],
                "answer": "Center (0, 0); major axis horizontal, length 10.",
            },
            {
                "problem": "Evaluate lim (x -> 2) (x^2 - 4)/(x - 2).",
                "steps": [
                    "Direct substitution gives 0/0, so factor.",
                    "x^2 - 4 = (x - 2)(x + 2).",
                    "Cancel x - 2: the expression becomes x + 2 for x != 2.",
                    "Now substitute: 2 + 2 = 4.",
                ],
                "answer": "4.",
            },
        ],
        "formulas": [
            "Circle: center (h, k), radius r.",
            "Ellipse: major axis length 2a, minor axis length 2b.",
            "Hyperbola with x^2/a^2 - y^2/b^2 = 1 opens left and right.",
            "lim (x -> infinity) 1/x = 0.",
            "Continuity: f(c) defined, limit exists, and they are equal.",
            "lim (x -> 0) sin(x)/x = 1.",
        ],
    },
]

QUESTIONS += [
    mc(
        "sys-determinant",
        SYS,
        "For A = [[a, b], [c, d]], what is det(A)?",
        ["ad - bc", "ab - cd", "ac - bd", "a + d"],
        0,
        "The determinant of a 2x2 matrix is ad - bc.",
    ),
    typed(
        "sys-solve-x",
        SYS,
        "Solve the system x + y = 5 and x - y = 1. What is x?",
        "3",
        "Add the equations: 2x = 6, so x = 3. Then y = 2.",
        accept=["3.0", "x=3"],
    ),
    mc(
        "sys-arithmetic-formula",
        SYS,
        "Which is the formula for the nth term of an arithmetic sequence?",
        [
            "a_n = a_1 + (n - 1)d",
            "a_n = a_1 r^(n - 1)",
            "a_n = a_1 + n d",
            "a_n = n/2 (a_1 + a_n)",
        ],
        0,
        "Arithmetic sequences add the common difference d each time: a_n = a_1 + (n - 1)d.",
    ),
    mc(
        "sys-geometric-sum",
        SYS,
        "Which is the sum of the first n terms of a geometric sequence with ratio r != 1?",
        [
            "S_n = a_1(1 - r^n)/(1 - r)",
            "S_n = a_1(1 - r)/(1 - r^n)",
            "S_n = n/2 (a_1 + a_n)",
            "S_n = a_1 r^n",
        ],
        0,
        "The finite geometric sum is S_n = a_1(1 - r^n)/(1 - r).",
    ),
    mc(
        "sys-matrix-multiply",
        SYS,
        "When can you multiply an m x n matrix A by a p x q matrix B?",
        ["When n = p", "When m = q", "When m = p", "Always"],
        0,
        "The number of columns of A must equal the number of rows of B, so n = p. The product is m x q.",
    ),
    typed(
        "sys-binomial",
        SYS,
        "What is C(5, 2)?",
        "10",
        "C(5, 2) = 5!/(2! 3!) = (5 * 4)/(2 * 1) = 10.",
        accept=["10.0"],
    ),
    typed(
        "sys-arithmetic-term",
        SYS,
        "For the arithmetic sequence 3, 7, 11, ..., what is the 10th term?",
        "39",
        "a_1 = 3 and d = 4, so a_10 = 3 + 9(4) = 39.",
        accept=["39.0"],
    ),
    typed(
        "sys-sum-100",
        SYS,
        "What is the sum 1 + 2 + 3 + ... + 100?",
        "5050",
        "Use S_n = n(n + 1)/2 with n = 100: 100(101)/2 = 5050.",
        accept=["5,050", "5050.0"],
    ),
    mc(
        "con-circle",
        CON,
        "What are the center and radius of (x - 2)^2 + (y + 1)^2 = 9?",
        [
            "Center (2, -1), radius 3",
            "Center (-2, 1), radius 3",
            "Center (2, -1), radius 9",
            "Center (2, 1), radius 9",
        ],
        0,
        "Compare with (x - h)^2 + (y - k)^2 = r^2. h = 2, k = -1, and r = sqrt(9) = 3.",
    ),
    mc(
        "con-ellipse-axis",
        CON,
        "For x^2/25 + y^2/9 = 1, what is the major axis?",
        ["Horizontal, length 10", "Vertical, length 10", "Horizontal, length 6", "Vertical, length 6"],
        0,
        "The larger denominator 25 is under x, so a = 5 and the major axis is horizontal with length 2a = 10.",
    ),
    mc(
        "con-hyperbola-direction",
        CON,
        "Which way does x^2/a^2 - y^2/b^2 = 1 open?",
        ["Left and right", "Up and down", "Only right", "It is a circle"],
        0,
        "The positive x^2 term means the hyperbola opens left and right.",
    ),
    typed(
        "con-limit-factor",
        CON,
        "Evaluate lim (x -> 3) (x^2 - 9)/(x - 3).",
        "6",
        "Factor x^2 - 9 = (x - 3)(x + 3). Cancel x - 3, then substitute x = 3 to get 6.",
        accept=["6.0"],
    ),
    mc(
        "con-limit-infinity",
        CON,
        "What is lim (x -> infinity) 1/x?",
        ["0", "1", "Infinity", "Does not exist"],
        0,
        "As x grows without bound, 1/x approaches 0.",
    ),
    mc(
        "con-parabola-direction",
        CON,
        "Which way does the parabola y^2 = 4px open when p > 0?",
        ["Right", "Left", "Up", "Down"],
        0,
        "A y^2 parabola opens horizontally. With p > 0, it opens to the right.",
    ),
    mc(
        "con-continuity",
        CON,
        "Which set of conditions makes f continuous at x = c?",
        [
            "f(c) is defined, the limit exists, and the limit equals f(c)",
            "f(c) is defined only",
            "The limit exists only",
            "f(c) = 0",
        ],
        0,
        "Continuity requires all three: defined value, existing limit, and equality of the two.",
    ),
    mc(
        "con-sin-x-over-x",
        CON,
        "What is lim (x -> 0) sin(x)/x?",
        ["1", "0", "Infinity", "Undefined"],
        0,
        "This important limit equals 1. It is used to derive the derivative of sine.",
    ),
]

PROGRESS_FILE = os.path.expanduser("~/.precalc-course-progress.json")
TITLE = "Pre-Calculus Interactive Course"
SUBTITLE = "Lessons, worked examples, practice, and mastery tests."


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
    module = choose_module("Formula reference")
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
        print("  7. Formula reference")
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


def main():
    progress = load_progress()
    main_menu(progress)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Progress is saved.")
