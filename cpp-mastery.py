#!/usr/bin/env python3
"""C++ mastery trainer: study notes, mastery quiz, compile/run, code review."""

import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from mastery_engine import (  # noqa: E402
    clear_screen,
    color,
    mc,
    pause,
    run_app,
    term_width,
    typed,
)

BAS = "C++ Basics & Syntax"
CTL = "Control Flow & Functions"
PTR = "Pointers, References & Memory"
OOP = "Classes & Object-Oriented C++"
STL = "STL & Standard Library"
MOD = "Templates & Modern C++"
IO = "Streams, Files & Exceptions"
DBG = "Debugging & Best Practices"

CATEGORIES = [BAS, CTL, PTR, OOP, STL, MOD, IO, DBG]

QUESTIONS = []

QUESTIONS += [
    mc(
        "bas-iostream",
        BAS,
        "Which header must be included to use std::cout and std::cin?",
        ["<iostream>", "<stdio.h>", "<string>", "<fstream>"],
        0,
        "<iostream> declares the standard input/output streams. <fstream> is for files, and <string> is for std::string.",
    ),
    mc(
        "bas-main-return",
        BAS,
        "What does returning 0 from main() conventionally indicate?",
        ["Successful program termination", "A compiler warning", "An uncaught exception", "That main is recursive"],
        0,
        "Returning 0 signals success to the operating system. A nonzero value signals failure. Reaching the end of main also returns 0.",
    ),
    mc(
        "bas-auto",
        BAS,
        "What does the auto keyword do in a declaration such as auto x = 5;?",
        [
            "Deduces the variable's type from its initializer",
            "Makes the variable dynamically typed at runtime",
            "Creates a global variable",
            "Stores the value on the heap",
        ],
        0,
        "auto performs compile-time type deduction. The type is fixed once deduced; it is not runtime dynamic typing like Python.",
    ),
    mc(
        "bas-int-division",
        BAS,
        "What is the value of 7 / 2 when both operands are int?",
        ["3", "3.5", "4", "2"],
        0,
        "Integer division truncates toward zero, so 7/2 is 3. Use 7.0/2 or a cast to get 3.5.",
    ),
    mc(
        "bas-cin",
        BAS,
        "Which object is normally used to read formatted input from the console?",
        ["std::cin", "std::cout", "std::cerr", "std::clog"],
        0,
        "std::cin reads from standard input. std::cout writes to standard output, and std::cerr writes unbuffered error output.",
    ),
    mc(
        "bas-sizeof-char",
        BAS,
        "What is sizeof(char) guaranteed to be in standard C++?",
        ["1", "2", "4", "It depends on the compiler"],
        0,
        "By definition, sizeof(char) is always 1 byte. The number of bits in a byte can vary, but the size of char is one byte.",
    ),
    mc(
        "bas-uninitialized",
        BAS,
        "What happens when you read an uninitialized local int variable?",
        [
            "The behavior is undefined",
            "It is always 0",
            "The compiler always stops the program",
            "It becomes nullptr",
        ],
        0,
        "Reading an uninitialized local variable is undefined behavior. Initialize variables, for example with int x{}; to get zero.",
    ),
    mc(
        "bas-string-header",
        BAS,
        "Which header provides std::string?",
        ["<string>", "<cstring>", "<strstream>", "<text>"],
        0,
        "<string> provides std::string. <cstring> provides C string functions such as strlen and strcpy.",
    ),
    mc(
        "ctl-do-while",
        CTL,
        "What is special about a do-while loop?",
        [
            "Its body executes at least once before the condition is tested",
            "It can never terminate",
            "It cannot use break",
            "It requires a counter variable",
        ],
        0,
        "A do-while tests the condition after the body, so the body always runs at least once. A while loop may run zero times.",
    ),
    mc(
        "ctl-continue",
        CTL,
        "Which statement skips the rest of the current loop iteration and starts the next one?",
        ["continue", "break", "return", "goto"],
        0,
        "continue jumps to the loop's next iteration. break exits the loop entirely, and return leaves the function.",
    ),
    mc(
        "ctl-reference-param",
        CTL,
        "Which parameter type lets a function modify the caller's variable without using pointers?",
        ["int&", "int", "const int", "int* const"],
        0,
        "A non-const reference parameter aliases the caller's object, so changes are visible to the caller. Pass by value makes a copy.",
    ),
    mc(
        "ctl-overload",
        CTL,
        "What is function overloading?",
        [
            "Multiple functions with the same name but different parameter lists",
            "Calling a function more times than declared",
            "Defining a function inside main only",
            "Replacing a function at runtime",
        ],
        0,
        "Overloads are resolved at compile time by argument types and counts. Return type alone cannot distinguish overloads.",
    ),
    mc(
        "ctl-recursion",
        CTL,
        "What must every recursive function have to avoid infinite recursion?",
        ["A base case that stops the recursion", "A global variable", "A pointer parameter", "A void return type"],
        0,
        "A base case returns without recursing. Without it, the call stack grows until the program crashes or overflows.",
    ),
    mc(
        "ctl-range-for",
        CTL,
        "What does for (int x : values) do?",
        [
            "Iterates over each element of values, copying it into x",
            "Runs exactly values times",
            "Loops while x is less than values",
            "Sorts values before iterating",
        ],
        0,
        "This is a range-based for loop. Use const auto& x to avoid copies, or auto& x to modify elements in place.",
    ),
    mc(
        "ctl-switch-break",
        CTL,
        "In a switch statement, what happens if a case has no break and no return?",
        [
            "Execution falls through into the next case",
            "The compiler deletes the case",
            "The switch exits automatically",
            "An exception is thrown",
        ],
        0,
        "Without break, control continues into the following case. Fall-through is sometimes intentional, so comment it clearly.",
    ),
    mc(
        "ctl-void",
        CTL,
        "What does a function with a void return type return?",
        ["Nothing", "Always 0", "nullptr", "An empty string"],
        0,
        "void means the function returns no value. A return statement without an expression is allowed to exit early.",
    ),
]

QUESTIONS += [
    mc(
        "ptr-address",
        PTR,
        "What does a pointer variable store?",
        [
            "The memory address of another object",
            "A copy of another object's value",
            "Only integers",
            "A reference that cannot change",
        ],
        0,
        "A pointer holds an address. You use *p to access the object at that address and &x to obtain x's address.",
    ),
    mc(
        "ptr-deref",
        PTR,
        "Given int x = 10; int* p = &x; what does *p evaluate to?",
        ["10", "The address of x", "A compiler error", "0"],
        0,
        "p stores the address of x, and *p dereferences it to the value 10. Assigning *p = 20 would change x.",
    ),
    mc(
        "ptr-nullptr",
        PTR,
        "Why is nullptr preferred over NULL in modern C++?",
        [
            "It has a distinct pointer type and avoids integer overload confusion",
            "It is faster at runtime",
            "It automatically allocates memory",
            "It can be dereferenced safely",
        ],
        0,
        "nullptr is type-safe. NULL is often an integer macro, which can select the wrong overload. Never dereference a null pointer.",
    ),
    mc(
        "ptr-new-delete",
        PTR,
        "Which delete form matches int* p = new int[10];?",
        ["delete[] p;", "delete p;", "free(p);", "delete p[10];"],
        0,
        "Memory from new[] must be released with delete[]. Mixing new[] with delete (or new with delete[]) is undefined behavior.",
    ),
    mc(
        "ptr-dangling",
        PTR,
        "What is a dangling pointer?",
        [
            "A pointer to an object whose lifetime has ended",
            "A pointer that is set to nullptr",
            "A pointer to a global variable",
            "A pointer that owns a smart pointer",
        ],
        0,
        "After the pointed-to object is destroyed or freed, the pointer still holds the old address. Using it is undefined behavior.",
    ),
    mc(
        "ptr-leak",
        PTR,
        "What is a memory leak?",
        [
            "Allocated memory that is never freed and no longer reachable",
            "A pointer that points to the stack",
            "Freeing the same pointer twice",
            "Reading past the end of an array",
        ],
        0,
        "If you lose every pointer to allocated memory without freeing it, the memory stays reserved. Smart pointers and RAII prevent most leaks.",
    ),
    mc(
        "ptr-unique",
        PTR,
        "What is the ownership model of std::unique_ptr?",
        [
            "Exactly one owner; it can be moved but not copied",
            "Multiple owners that share a count",
            "A non-owning observer",
            "A pointer that never frees memory",
        ],
        0,
        "unique_ptr has exclusive ownership and deletes its object automatically. Use std::make_unique and std::move to transfer ownership.",
    ),
    mc(
        "ptr-use-after-free",
        PTR,
        "int* p = new int(5); delete p; std::cout << *p; What is wrong?",
        [
            "Use-after-free: the pointer is dereferenced after deletion",
            "The new expression is invalid",
            "int cannot be allocated on the heap",
            "Nothing is wrong",
        ],
        0,
        "After delete, p is dangling. Dereferencing it is undefined behavior. Set p = nullptr and avoid using freed objects.",
    ),
    mc(
        "oop-class-default",
        OOP,
        "What is the default access level for members of a class?",
        ["private", "public", "protected", "internal"],
        0,
        "In a class, members are private by default. In a struct they are public by default.",
    ),
    mc(
        "oop-constructor",
        OOP,
        "When does a constructor run?",
        [
            "When an object is created",
            "When an object is destroyed",
            "Only when explicitly called like a normal function",
            "At program startup for every class",
        ],
        0,
        "A constructor initializes a new object. A destructor runs when the object's lifetime ends and is used for cleanup.",
    ),
    mc(
        "oop-virtual-dtor",
        OOP,
        "Why should a polymorphic base class usually have a virtual destructor?",
        [
            "So deleting through a base pointer runs the derived destructor",
            "So the destructor can be called manually",
            "To make the class abstract",
            "To prevent inheritance",
        ],
        0,
        "Without virtual, delete base_ptr may skip the derived destructor, causing leaks or undefined behavior. Use virtual ~Base() = default;",
    ),
    mc(
        "oop-override",
        OOP,
        "What does the override specifier do on a derived method?",
        [
            "Asks the compiler to verify it overrides a virtual base method",
            "Makes the method static",
            "Prevents the method from being called",
            "Creates a new overload instead",
        ],
        0,
        "override catches signature mistakes at compile time. It does not change behavior; it documents and checks intent.",
    ),
    mc(
        "oop-const-method",
        OOP,
        "What does a const member function promise?",
        [
            "It will not modify the object's non-mutable members",
            "It always returns a const value",
            "It can only be called once",
            "It runs at compile time",
        ],
        0,
        "A const method such as int size() const; may be called on const objects. It cannot modify ordinary members.",
    ),
    mc(
        "oop-rule-zero",
        OOP,
        "What is the Rule of Zero?",
        [
            "Prefer classes that need no custom copy/move/destructor logic",
            "Never write a constructor",
            "Always delete the copy constructor",
            "Use only C-style arrays",
        ],
        0,
        "Let standard containers and smart pointers manage resources. Then the compiler-generated special members are correct and safe.",
    ),
    mc(
        "oop-static-member",
        OOP,
        "How many copies of a static data member exist for a class?",
        ["One, shared by all objects", "One per object", "One per function call", "None unless inherited"],
        0,
        "A static member belongs to the class, not to individual objects. Access it as Class::member or through an object.",
    ),
    mc(
        "oop-pure-virtual",
        OOP,
        "What does a pure virtual function do?",
        [
            "Makes the class abstract so it cannot be instantiated directly",
            "Provides a default implementation that cannot be overridden",
            "Makes the function static",
            "Deletes the class at runtime",
        ],
        0,
        "A pure virtual function is declared with = 0. Derived classes must override it to become concrete.",
    ),
]

QUESTIONS += [
    mc(
        "stl-vector",
        STL,
        "Which STL container is a dynamically sized array?",
        ["std::vector", "std::map", "std::set", "std::stack"],
        0,
        "std::vector stores elements contiguously and grows automatically. It provides fast indexing and push_back.",
    ),
    mc(
        "stl-pushback",
        STL,
        "What does std::vector::push_back do?",
        [
            "Adds an element at the end, growing the vector if needed",
            "Inserts an element at the front",
            "Removes the last element",
            "Sorts the vector",
        ],
        0,
        "push_back appends an element. Growth may reallocate, which invalidates iterators and references to elements.",
    ),
    mc(
        "stl-map",
        STL,
        "What is the main difference between std::map and std::unordered_map?",
        [
            "map keeps keys sorted; unordered_map uses hashing for average O(1) lookup",
            "map is always faster for every operation",
            "unordered_map does not store values",
            "map allows duplicate keys",
        ],
        0,
        "std::map is an ordered tree with O(log n) operations. std::unordered_map hashes keys, giving average O(1) lookup but no key order.",
    ),
    mc(
        "stl-sort",
        STL,
        "Which header must be included to use std::sort?",
        ["<algorithm>", "<vector>", "<numeric>", "<utility>"],
        0,
        "std::sort lives in <algorithm>. It works with iterators such as v.begin() and v.end().",
    ),
    mc(
        "stl-find",
        STL,
        "If std::find does not find a value, what does it return?",
        [
            "The end iterator of the range",
            "A null pointer",
            "-1",
            "The first element",
        ],
        0,
        "Compare the result with the end iterator: if (it != v.end()) { ... }. Dereferencing end is undefined.",
    ),
    mc(
        "stl-emplace",
        STL,
        "How does emplace_back differ from push_back for a std::vector?",
        [
            "emplace_back constructs the element in place from the arguments",
            "emplace_back only works with integers",
            "emplace_back removes an element",
            "They are exactly the same function",
        ],
        0,
        "emplace_back forwards constructor arguments and avoids a temporary in many cases, for example v.emplace_back(1, 2).",
    ),
    mc(
        "stl-array",
        STL,
        "What is std::array?",
        [
            "A fixed-size array with value semantics and STL support",
            "A dynamically growing array",
            "A hash table",
            "A linked list",
        ],
        0,
        "std::array<int, 5> has a compile-time size and does not decay to a pointer as easily as a C array. It knows its size.",
    ),
    mc(
        "stl-invalidation",
        STL,
        "Why can calling push_back invalidate iterators to a std::vector?",
        [
            "Growth may reallocate the backing buffer and move elements",
            "push_back sorts the vector",
            "push_back deletes all elements",
            "Iterators are always invalid after any read",
        ],
        0,
        "When capacity is exceeded, the vector allocates new storage and moves elements, so old iterators and references dangle.",
    ),
    mc(
        "mod-template",
        MOD,
        "What does a function template allow you to write?",
        [
            "One function definition that works with multiple types",
            "A function that changes type at runtime",
            "A function that cannot be inlined",
            "A function without a return type",
        ],
        0,
        "Templates are instantiated by the compiler for the types you use, such as template <typename T> T max(T a, T b).",
    ),
    mc(
        "mod-make-unique",
        MOD,
        "Which is the preferred way to create a std::unique_ptr<int> holding 5?",
        [
            "std::make_unique<int>(5)",
            "new std::unique_ptr<int>(5)",
            "std::unique_ptr<int>(new int(5)) only",
            "std::make_shared<int>(5)",
        ],
        0,
        "std::make_unique<int>(5) is concise and exception-safe. Avoid raw new; make_shared creates a shared_ptr, not a unique_ptr.",
    ),
    mc(
        "mod-lambda",
        MOD,
        "What is the capture list in a C++ lambda such as [x](int y) { return x + y; }?",
        [
            "It specifies which surrounding variables the lambda can use",
            "It lists the function's parameters",
            "It declares the return type",
            "It names the lambda for recursion",
        ],
        0,
        "The capture list controls access to local variables. [x] copies x, [&x] captures by reference, and [=] or [&] capture broadly.",
    ),
    mc(
        "mod-constexpr",
        MOD,
        "What does constexpr indicate?",
        [
            "The value or function can be evaluated at compile time when possible",
            "The variable is stored on the heap",
            "The function runs in a separate thread",
            "The value cannot be used in constant expressions",
        ],
        0,
        "constexpr enables compile-time evaluation and can improve safety and performance. It does not force every call to be compile-time.",
    ),
    mc(
        "mod-move",
        MOD,
        "What does std::move(x) actually do?",
        [
            "Casts x to an rvalue so move operations can be selected",
            "Physically moves the bytes to a new address immediately",
            "Deletes x",
            "Makes x const",
        ],
        0,
        "std::move is a cast; it does not move anything by itself. A move constructor or assignment can then take ownership of resources.",
    ),
    mc(
        "mod-structured",
        MOD,
        "What does auto [key, value] = pair; do?",
        [
            "Structured binding: copies the two elements into key and value",
            "Creates a std::map automatically",
            "Declares an array of two elements",
            "Moves pair into a tuple",
        ],
        0,
        "Structured bindings (C++17) unpack pairs, tuples, arrays, and simple structs. Use auto& to bind by reference.",
    ),
    mc(
        "mod-optional",
        MOD,
        "What is std::optional<int> useful for?",
        [
            "Representing either an int or no value",
            "Storing an int on the heap",
            "Making an int atomic",
            "Sorting integers automatically",
        ],
        0,
        "std::optional models a value that may be absent without using a magic sentinel. Check it with if (opt) or opt.has_value().",
    ),
    mc(
        "mod-unique-move",
        MOD,
        "Which operations does std::unique_ptr support?",
        [
            "Move construction and move assignment, but not copying",
            "Copying and moving",
            "Neither copying nor moving",
            "Copying only",
        ],
        0,
        "Exclusive ownership means unique_ptr is movable but not copyable. Use std::move(ptr) to transfer ownership to another unique_ptr.",
    ),
]

QUESTIONS += [
    mc(
        "io-ifstream",
        IO,
        "Which type is normally used to read from a file?",
        ["std::ifstream", "std::ofstream", "std::stringstream", "std::fstream only"],
        0,
        "std::ifstream is an input file stream. std::ofstream writes files, and std::fstream can do both.",
    ),
    mc(
        "io-ofstream",
        IO,
        "Which type is normally used to write to a file?",
        ["std::ofstream", "std::ifstream", "std::istream", "std::cin"],
        0,
        "std::ofstream opens a file for output. By default it truncates an existing file unless you add std::ios::app.",
    ),
    mc(
        "io-open-check",
        IO,
        "How should you check whether a file opened successfully?",
        [
            "Test the stream, for example if (!file) { ... }",
            "Assume it worked if the program compiles",
            "Call file.size() before opening",
            "Always call file.close() first",
        ],
        0,
        "Streams convert to bool based on state. Check after opening and handle failure before reading or writing.",
    ),
    mc(
        "io-getline",
        IO,
        "Which function reads an entire line including spaces into a std::string?",
        ["std::getline", "std::cin >>", "std::read", "std::scanf"],
        0,
        "std::getline(in, line) reads up to the newline. The >> operator stops at whitespace.",
    ),
    mc(
        "io-cerr",
        IO,
        "Which stream is intended for error messages?",
        ["std::cerr", "std::cout", "std::cin", "std::clog only"],
        0,
        "std::cerr is unbuffered and used for errors. std::clog is buffered logging, and std::cout is normal output.",
    ),
    mc(
        "io-try-catch",
        IO,
        "What is the purpose of try and catch?",
        [
            "Run code that may throw and handle exceptions from it",
            "Compile code conditionally",
            "Loop until an error occurs",
            "Declare a function as noexcept",
        ],
        0,
        "Code in the try block is protected. A matching catch handles the exception. Uncaught exceptions terminate the program.",
    ),
    mc(
        "io-stoi",
        IO,
        "What can std::stoi throw on invalid input?",
        [
            "std::invalid_argument, or std::out_of_range for overflow",
            "Nothing; it returns 0",
            "A compile error",
            "std::bad_alloc only",
        ],
        0,
        "std::stoi validates and converts. Catch std::exception or the specific types when input is untrusted.",
    ),
    mc(
        "io-catch-ref",
        IO,
        "Why catch exceptions by const reference, as in catch (const std::exception& e)?",
        [
            "It avoids slicing and copying while preventing modification",
            "It makes the exception faster to throw",
            "It is required by the compiler",
            "It silences all warnings",
        ],
        0,
        "Catching by value can slice derived exceptions. A const reference preserves the dynamic type and avoids copies.",
    ),
    mc(
        "dbg-compile-runtime",
        DBG,
        "What is the difference between a compile-time error and a runtime error?",
        [
            "Compile-time errors stop the build; runtime errors occur while the program runs",
            "Runtime errors are always syntax errors",
            "Compile-time errors only happen in headers",
            "There is no difference",
        ],
        0,
        "The compiler catches syntax, type, and some semantic errors. Runtime errors include logic bugs, exceptions, and undefined behavior.",
    ),
    mc(
        "dbg-warnings",
        DBG,
        "Why compile with -Wall -Wextra?",
        [
            "They enable useful warnings that can reveal real bugs",
            "They make the program run faster",
            "They disable all errors",
            "They are required for C++20",
        ],
        0,
        "Warnings often catch uninitialized variables, unused results, and suspicious conversions. Treat warnings seriously.",
    ),
    mc(
        "dbg-breakpoint",
        DBG,
        "What does a breakpoint do in a debugger such as gdb?",
        [
            "Pauses execution at a chosen line so you can inspect state",
            "Deletes the line from the program",
            "Recompiles the program automatically",
            "Skips all function calls",
        ],
        0,
        "Breakpoints let you step through code, inspect variables, and examine the call stack. Compile with -g for useful debug info.",
    ),
    mc(
        "dbg-at-vs-subscript",
        DBG,
        "How does std::vector::at() differ from operator[]?",
        [
            "at() performs bounds checking and throws std::out_of_range",
            "at() is always faster",
            "operator[] throws on an invalid index",
            "They are identical",
        ],
        0,
        "at() is safer for untrusted indices. operator[] does no bounds check, so an invalid index is undefined behavior.",
    ),
    mc(
        "dbg-use-after-free",
        DBG,
        "int* p = new int(5); delete p; std::cout << *p; What bug is this?",
        [
            "Use-after-free",
            "Double free",
            "Buffer overflow",
            "Memory leak",
        ],
        0,
        "The object is deleted, then the dangling pointer is dereferenced. Undefined behavior can crash or produce garbage.",
    ),
    mc(
        "dbg-off-by-one",
        DBG,
        "int a[3]; for (int i = 0; i <= 3; ++i) a[i] = i; What is the bug?",
        [
            "Off-by-one: i reaches 3, which is out of bounds for a[3]",
            "The loop never runs",
            "int arrays cannot be modified",
            "There is no bug",
        ],
        0,
        "Valid indices are 0, 1, and 2. The <= allows index 3, writing past the array. Use i < 3.",
    ),
    mc(
        "dbg-sanitizers",
        DBG,
        "What do AddressSanitizer and UndefinedBehaviorSanitizer help find?",
        [
            "Memory errors and undefined behavior during testing",
            "Spelling mistakes in comments",
            "Missing header files at compile time only",
            "Slow network connections",
        ],
        0,
        "Compile with -fsanitize=address,undefined (and -g). Sanitizers catch many bugs that would otherwise be silent corruption.",
    ),
    mc(
        "dbg-assert",
        DBG,
        "What is assert(condition) used for?",
        [
            "Checking an invariant during development; disabled with NDEBUG",
            "Handling user input errors in production",
            "Throwing a catchable exception",
            "Logging to a file",
        ],
        0,
        "assert aborts if the condition is false. Use it for programmer errors, not for expected runtime input failures.",
    ),
]

STUDY = {
    BAS: """PROGRAM SHAPE
  #include <iostream>
  int main() { std::cout << "hi\\n"; return 0; }
  main returns int. 0 means success; a nonzero value means failure.

CORE TYPES
  int, long, long long - whole numbers (sizes vary by platform).
  double, float - floating point (double is usually preferred).
  char - one character; sizeof(char) is always 1.
  bool - true or false.
  std::string - dynamic text; include <string>.
  Prefer double over float unless memory or an API requires float.

VARIABLES AND CONST
  int x = 5;        copy initialization
  int y{5};         brace initialization (narrowing checks)
  const int k = 7;  cannot be modified after initialization
  auto z = 2.5;     deduces double at compile time
  Uninitialized locals have indeterminate values; reading them is undefined.
  Use {} to value-initialize: int count{}; gives 0.

OPERATORS
  / on two ints truncates: 7 / 2 == 3. Use 7.0 / 2 for 3.5.
  % is remainder for integers only.
  Signed overflow is undefined behavior; do not rely on wraparound.
  Comparison, logical && || !, and compound assignment += -= *= /=.

INPUT AND OUTPUT
  std::cout << value;  std::cin >> value;
  '\\n' is a newline; std::endl also flushes the stream.
  std::cerr is for errors. std::getline(std::cin, line) reads a full line.

NAMESPACES AND HEADERS
  std:: names live in the standard namespace.
  Avoid 'using namespace std;' in headers; prefer std:: or targeted using declarations.
  Include only what you use: <iostream>, <string>, <vector>, <algorithm>.

BUILD
  g++ -std=c++20 -Wall -Wextra -g main.cpp -o main
  Run: ./main""",
    CTL: """CONDITIONALS
  if (condition) { ... } else if (...) { ... } else { ... }
  switch (value) { case 1: ...; break; default: ...; }
  Missing break causes fall-through; comment intentional fall-through.
  Prefer braces even for one-line bodies to prevent mistakes.

LOOPS
  for (int i = 0; i < n; ++i) { ... }
  while (condition) { ... }        may run zero times
  do { ... } while (condition);    runs at least once
  for (int x : values) { ... }     range-based for
  break exits the loop; continue skips to the next iteration.
  Watch off-by-one errors: valid indices for n elements are 0..n-1.

FUNCTIONS
  return_type name(parameters) { ... }
  A function must be declared before use, or declared in a header.
  Overloading: same name, different parameter types or counts.
  Default arguments go in the declaration; callers may omit them.
  void means no return value; main is special and returns 0 implicitly.

PARAMETER PASSING
  int x         by value: a copy; changes do not affect the caller.
  int& x        by reference: aliases caller's object; can modify it.
  const int& x  by const reference: no copy, cannot modify; good for large objects.
  int* x        by pointer: may be null; caller passes an address.

RECURSION AND SCOPE
  Every recursive function needs a base case and progress toward it.
  Variables live in the smallest enclosing scope. Shadowing outer names can hide bugs.
  Prefer early returns to deep nesting when it improves clarity.""",
    PTR: """ADDRESSES AND POINTERS
  int x = 10;
  int* p = &x;    p stores the address of x (& is address-of)
  *p = 20;        * dereferences p, modifying x
  A pointer can be reassigned and can be null.
  nullptr is the type-safe null pointer; prefer it over NULL.

REFERENCES
  int& r = x;     r is another name for x
  References must be initialized and cannot be rebound to another object.
  Use const T& parameters to avoid copies without allowing modification.

STACK VS HEAP
  Local variables live on the stack and are destroyed at scope exit.
  new allocates on the heap and returns a pointer; it does not free automatically.
  delete frees a single object; delete[] frees an array from new[].
  Mixing new/new[] with the wrong delete form is undefined behavior.

COMMON MEMORY BUGS
  Memory leak: allocated memory is never freed and no pointer remains.
  Dangling pointer: points to an object whose lifetime ended.
  Double free: deleting the same allocation twice.
  Use-after-free: dereferencing memory after it was freed.
  Buffer overflow: writing past the bounds of an array or buffer.

SMART POINTERS AND RAII
  std::unique_ptr<T> - exclusive ownership, movable, not copyable.
  std::shared_ptr<T> - shared ownership with a reference count.
  std::weak_ptr<T>   - observes a shared_ptr without keeping it alive.
  Create with std::make_unique<T>(...) and std::make_shared<T>(...).
  RAII ties resource lifetime to object lifetime, so cleanup is automatic.
  Prefer containers and smart pointers over raw new/delete.""",
    OOP: """CLASSES AND STRUCTS
  class Point { public: int x; int y; };
  struct defaults to public members; class defaults to private.
  Access specifiers: public, protected, private.
  Encapsulate invariants; expose behavior rather than raw data when possible.

CONSTRUCTION AND DESTRUCTION
  A constructor initializes an object and runs when it is created.
  Use member initializer lists: Point(int x) : x_(x) {}
  A destructor ~Point() runs when lifetime ends and releases resources.
  Mark single-argument constructors explicit unless implicit conversion is intended.

INHERITANCE AND POLYMORPHISM
  class Derived : public Base { ... };
  virtual functions allow derived overrides to be called through a base pointer/reference.
  Use override to have the compiler verify an override.
  Use final to prevent further overriding or inheritance.
  A polymorphic base needs a virtual destructor: virtual ~Base() = default;
  Pure virtual: virtual void draw() = 0; makes the class abstract.

SPECIAL MEMBERS
  Rule of Zero: prefer members that manage themselves (vector, string, smart pointers).
  Rule of Three: if you need a destructor, copy constructor, or copy assignment,
    you probably need all three.
  Rule of Five adds move constructor and move assignment.
  Copy is for independent duplicates; move transfers resources from a temporary.

OTHER ESSENTIALS
  const member functions cannot modify ordinary members and can be called on const objects.
  static members belong to the class and are shared by all objects.
  Prefer composition over inheritance when there is no true is-a relationship.""",
    STL: """HEADERS AND CONTAINERS
  <vector>   dynamic array; fast indexing and push_back; contiguous storage.
  <array>    fixed-size array with STL support; size known at compile time.
  <string>   text; use std::string instead of raw char arrays.
  <map>      sorted key/value tree; O(log n) lookup, ordered keys.
  <unordered_map>  hashed key/value; average O(1) lookup, no order.
  <set>/<unordered_set>  unique keys.
  <deque>    double-ended queue; fast push at both ends.
  <list>     doubly linked list; fast splice, poor locality.
  <stack>, <queue>, <priority_queue>  container adapters.

ALGORITHMS (<algorithm>, <numeric>)
  std::sort(v.begin(), v.end());
  std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });
  std::find, std::count, std::any_of, std::min_element, std::max_element.
  std::accumulate(v.begin(), v.end(), 0) needs <numeric>.
  Check results against end(): if (it != v.end()) { ... }

ITERATORS
  begin() points at the first element; end() points one past the last.
  Do not dereference end(). Prefer range-based for when you do not need positions.
  Operations that grow a vector can reallocate and invalidate iterators/references.

SAFE ACCESS AND GROWTH
  v.at(i) is bounds-checked and throws std::out_of_range.
  v[i] does no bounds check; an invalid index is undefined behavior.
  reserve(n) can prevent repeated reallocations if you know the size.
  emplace_back(args...) constructs in place; push_back(value) adds a copy/move.

MODERN USAGE
  for (const auto& item : container) { ... }   no copy, read-only
  for (auto& item : container) { ... }         modify elements in place
  Prefer standard containers and algorithms over hand-written loops when clearer.""",
    MOD: """TEMPLATES
  template <typename T> T max(T a, T b) { return a < b ? b : a; }
  Templates are instantiated at compile time for the types used.
  Class templates: template <typename T> class Box { T value; };
  Keep templates in headers so every translation unit can instantiate them.

MODERN C++ FEATURES (C++11 AND LATER)
  auto: deduce a type from an initializer.
  nullptr: type-safe null pointer.
  Range-based for: for (const auto& x : v).
  Lambdas: [capture](params) -> ret { body }; capture by value [x] or reference [&x].
  constexpr: evaluate at compile time when possible.
  Structured bindings: auto [key, value] = pair;
  std::optional<T>: a value that may be absent.
  std::variant<A, B>: a type-safe union.
  std::filesystem for paths and directories.
  [[nodiscard]] warns when a return value is ignored.

MOVE SEMANTICS
  Copy duplicates resources; move transfers them from a temporary.
  std::move(x) is a cast to an rvalue; it does not move by itself.
  A moved-from object is valid but unspecified; do not assume its value.
  Use = default and = delete to control special members explicitly.

SMART POINTERS
  std::unique_ptr - exclusive owner; movable, not copyable; use make_unique.
  std::shared_ptr - shared owner with a control block; use make_shared.
  std::weak_ptr - observes shared ownership without extending lifetime.
  Prefer smart pointers and containers over raw owning pointers.
  Use override and final to make polymorphic intent explicit.

BUILD FLAG
  g++ -std=c++20 -Wall -Wextra -g main.cpp -o main
  Check what standard your course requires; C++17 is a common baseline.""",
    IO: """STREAMS
  std::cin, std::cout - standard input/output; include <iostream>.
  std::cerr - unbuffered error output; std::clog - buffered logging.
  The >> operator skips leading whitespace and stops at whitespace.
  std::getline(in, line) reads a whole line, including spaces.

FILES (<fstream>)
  std::ifstream in("data.txt");      read
  std::ofstream out("out.txt");      write (truncates by default)
  std::fstream both;                 read and write
  Open modes: std::ios::in, out, app, binary, trunc, ate.
  Check state after opening: if (!in) { /* handle error */ }
  Files close automatically when the stream object is destroyed (RAII).

PARSING
  std::stringstream ss(line);
  while (ss >> word) { ... }
  std::stoi, std::stod convert strings to numbers and throw on invalid input.
  std::to_string converts numbers to strings.

EXCEPTIONS
  throw std::runtime_error("message");
  try { ... } catch (const std::exception& e) { std::cerr << e.what(); }
  Catch by const reference to avoid slicing and copies.
  Catch specific types before more general ones.
  Do not use exceptions for ordinary control flow; do use them for exceptional failures.
  Mark functions that never throw as noexcept when appropriate.

PRACTICAL HABITS
  Validate input and file state instead of assuming success.
  Prefer std::string and streams over printf/scanf in modern C++.
  Close or flush output before the program ends if data must be durable.""",
    DBG: """COMPILER ERRORS AND WARNINGS
  Read the FIRST error; later errors are often cascades.
  Use -Wall -Wextra (and optionally -Wpedantic). Treat warnings seriously.
  -Werror turns warnings into errors; useful in CI, sometimes noisy locally.
  Compile with -g for debug symbols and -O0 while debugging.
  Keep a minimal reproducible example when asking for help.

SANITIZERS AND STATIC ANALYSIS
  -fsanitize=address finds many memory errors (out-of-bounds, use-after-free, leaks).
  -fsanitize=undefined finds undefined behavior such as signed overflow.
  Run tests with sanitizers enabled; they are not a substitute for testing.
  clang-tidy and cppcheck can flag risky patterns before runtime.

DEBUGGING WITH GDB
  gdb ./program
  break main          set a breakpoint
  run                 start the program
  next / step         step over / into
  print x             inspect a variable
  backtrace           show the call stack
  continue / quit

COMMON BUG PATTERNS
  Off-by-one: using <= with an index that must stay below size.
  Uninitialized variables: initialize with {} or a real value.
  Dangling pointers and use-after-free: null out or use smart pointers.
  Integer division and signed/unsigned comparisons: check types.
  Missing return in a non-void function; falling off the end is undefined.
  Shadowing: an inner variable hides an outer one you meant to use.
  Copy vs reference: unintended copies hide modifications.

PRACTICE
  Use assert for invariants during development; it is removed with NDEBUG.
  Add temporary logging, then remove or lower it.
  Explain the code aloud, reduce the failing case, and test one change at a time.
  Use version control so you can compare a working state with a broken one.""",
}

SCRATCH = os.path.expanduser("~/.cpp-mastery-scratch")

REVIEW_RULES = [
    (r"\bgets\s*\(", "gets() cannot limit input; use std::getline."),
    (r"\bstrcpy\s*\(", "strcpy() can overflow; prefer std::string or bounded copies."),
    (r"\bstrcat\s*\(", "strcat() can overflow; prefer std::string."),
    (r"\bsprintf\s*\(", "sprintf() can overflow; prefer std::format or snprintf."),
    (r"\bscanf\s*\(", "scanf() is error-prone; prefer std::cin or parse with std::stoi."),
    (r"\bsystem\s*\(", "system() can enable command injection; avoid or validate strictly."),
    (r"\brand\s*\(\s*\)", "rand() is weak; prefer <random> (std::mt19937)."),
    (r"\busing\s+namespace\s+std\b", "Global 'using namespace std;' risks name collisions; use std::."),
    (r"\bNULL\b", "Prefer nullptr over NULL in modern C++."),
    (r"\bvoid\s+main\s*\(", "main must return int; 'void main' is not standard C++."),
    (r"#include\s*<bits/stdc\+\+\.h>", "bits/stdc++.h is non-portable; include the headers you use."),
    (r"\bgoto\b", "goto makes control flow harder to follow; prefer loops/functions."),
    (r"catch\s*\(\s*\.\.\.\s*\)", "Bare catch(...) hides errors; catch specific exceptions."),
    (r"\b(?:std::)?endl\b", "std::endl flushes every time; prefer '\\n' unless a flush is needed."),
    (r"\bif\s*\(\s*[A-Za-z_][\w.\[\]]*\s*=\s*[^=]", "Possible assignment inside if; did you mean == ?"),
    (
        r"\bfor\s*\([^)]*<=\s*[^)]*(size|length)\s*\(",
        "Possible off-by-one: <= with size()/length() typically should be <.",
    ),
    (
        r"\bfloat\s+\w+\s*(=|\{)[^;]*(price|cost|amount|money|balance)",
        "float is imprecise for money; use integer cents or a decimal type.",
    ),
]


def read_snippet():
    print()
    print(color("bold", "Paste your C++ code. Finish with a line containing only EOF."))
    print(color("dim", "Start with an empty buffer and type CANCEL to abort."))
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "EOF":
            break
        if not lines and line.strip().upper() == "CANCEL":
            return None
        lines.append(line)
    if not lines:
        return None
    return "\n".join(lines) + "\n"


def _trim(text, limit=40):
    lines = text.rstrip().splitlines()
    if len(lines) <= limit:
        return "\n".join(lines)
    return "\n".join(lines[:limit]) + "\n  ... (" + str(len(lines) - limit) + " more lines)"


def compile_and_run():
    compiler = shutil.which("g++")
    if not compiler:
        print(color("red", "g++ was not found. Install a C++ compiler first."))
        pause()
        return
    code = read_snippet()
    if code is None:
        print(color("dim", "Canceled."))
        pause()
        return
    try:
        os.makedirs(SCRATCH, exist_ok=True)
        source = os.path.join(SCRATCH, "snippet.cpp")
        binary = os.path.join(SCRATCH, "snippet")
        with open(source, "w", encoding="utf-8") as handle:
            handle.write(code)
    except OSError as error:
        print(color("red", "Could not save the snippet: " + str(error)))
        pause()
        return
    print(color("dim", "\n  Compiling with -std=c++20 -Wall -Wextra -g ..."))
    try:
        build = subprocess.run(
            [
                compiler,
                "-std=c++20",
                "-Wall",
                "-Wextra",
                "-g",
                "-O0",
                "-o",
                binary,
                source,
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        print(color("red", "Compilation timed out."))
        pause()
        return
    if build.returncode != 0:
        print(color("red", "\nCompile failed:"))
        print(_trim(build.stderr or build.stdout))
        print(color("dim", "\n  Saved source: " + source))
        pause()
        return
    if build.stderr.strip():
        print(color("yellow", "\nWarnings:"))
        print(_trim(build.stderr, 20))
    print(color("green", "\nCompiled. Running with empty stdin and a 5 second limit..."))
    print(color("dim", "For programs that prompt for input, run this in a terminal: " + binary))
    try:
        result = subprocess.run(
            [binary], input="", capture_output=True, text=True, timeout=5
        )
    except subprocess.TimeoutExpired:
        print(color("red", "\nProgram timed out after 5 seconds; it may be waiting for input."))
        print(color("dim", "Run it manually: " + binary))
        pause()
        return
    if result.stdout:
        print(color("bold", "\nOutput:"))
        print(_trim(result.stdout, 60))
    if result.stderr:
        print(color("red", "\nStderr:"))
        print(_trim(result.stderr, 30))
    print(color("dim", "\nExit code: " + str(result.returncode)))
    print(color("dim", "Source: " + source))
    print(color("dim", "Binary: " + binary))
    pause()


def static_review():
    code = read_snippet()
    if code is None:
        print(color("dim", "Canceled."))
        pause()
        return
    try:
        os.makedirs(SCRATCH, exist_ok=True)
        path = os.path.join(SCRATCH, "review.cpp")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(code)
    except OSError as error:
        print(color("red", "Could not save the snippet: " + str(error)))
        pause()
        return
    lines = code.splitlines()
    findings = []
    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("//"):
            continue
        for pattern, message in REVIEW_RULES:
            if re.search(pattern, line):
                findings.append((number, message))
    news = len(re.findall(r"\bnew\b", code))
    deletes = len(re.findall(r"\bdelete\b", code))
    if news:
        findings.append(
            (0, "Found " + str(news) + " 'new' and " + str(deletes) + " 'delete'; prefer smart pointers and containers.")
        )
    if re.search(r"\bnew\s+[^;]*\[", code) and re.search(r"\bdelete\s+(?!\[)", code):
        findings.append((0, "new[] should be paired with delete[], not plain delete."))
    if re.search(r"\bmalloc\s*\(", code):
        findings.append((0, "malloc/free do not run constructors or destructors; prefer new or containers."))
    if code.count("{") != code.count("}"):
        findings.append(
            (0, "Braces may be unbalanced: " + str(code.count("{")) + " '{' vs " + str(code.count("}")) + " '}'.")
        )
    findings.sort(key=lambda item: (item[0] == 0, item[0]))
    clear_screen()
    print(color("bold", "Static code review"))
    print(color("dim", "  " + str(len(lines)) + " lines, saved to " + path))
    print()
    if findings:
        for number, message in findings:
            where = "line " + str(number) if number else "note"
            print("  " + color("yellow", where.rjust(8)) + ": " + message)
    else:
        print(color("green", "  No common red flags found by these basic checks."))
    print()
    print("  This is a heuristic review, not a compiler or proof of correctness.")
    print("  Next: compile with -Wall -Wextra and test boundary cases.")
    pause()


EXAM_OVERVIEW = """WHAT C++ EXAMS TEND TO TEST
  Reading and predicting output, including integer division and truncation.
  References vs pointers and pass-by-value vs pass-by-reference.
  Object lifetimes: constructors, destructors, stack vs heap, copies vs moves.
  Inheritance and virtual dispatch through base pointers/references.
  STL containers, iterators, algorithms, and complexity basics.
  Spotting bugs: off-by-one, uninitialized data, dangling pointers, leaks.
  Writing small functions/classes on paper or in a locked-down editor.

A FOUR-WEEK STUDY LOOP
  Week 1: Basics, syntax, control flow, functions, compiling with warnings.
  Week 2: Pointers, references, memory, and smart pointers.
  Week 3: Classes, inheritance, virtual functions, and the Rule of Zero.
  Week 4: STL, templates, modern C++, exceptions, and debugging practice.
  Daily: one study guide plus one category mastery test.
  Weekly: all-topics test, then rewrite every missed explanation from memory.

DELIBERATE PRACTICE
  Type every example yourself instead of only reading it.
  Compile with -Wall -Wextra and fix or explain each warning.
  Run memory-heavy exercises with -fsanitize=address,undefined.
  Predict output before running; then verify and explain any surprise.
  Write tiny programs: swap two values, reverse a vector, count words in a file,
    implement a Shape hierarchy, and fix intentionally broken code.
  Trace short recursive functions by hand with a call-stack diagram.

DEBUGGING ROUTINE
  Read the first compiler error and fix that before looking at later ones.
  Minimize the failing input and reproduce it reliably.
  Add assertions or logging around the suspect state.
  Use a debugger for control flow you cannot reason about.
  Check boundaries, empty input, negative numbers, and very large values.

EXAM TIPS
  For output questions, track exact types; int / int stays int.
  For pointer questions, draw boxes for objects and arrows for pointers.
  For polymorphism, ask whether the function is virtual and whether the call is
    through a pointer/reference.
  For "find the bug" questions, check initialization, bounds, ownership, and
    missing returns before anything exotic.
  If code is undefined behavior, the correct answer is often that no reliable
    result can be predicted.

COMPILER REFERENCE
  g++ -std=c++20 -Wall -Wextra -g main.cpp -o main
  g++ -std=c++20 -Wall -Wextra -g -fsanitize=address,undefined main.cpp -o main
  Confirm the standard and flags required by your course."""

CONFIG = {
    "title": "C++ Mastery Trainer",
    "subtitle": "Concepts, code reading, and debugging until every question is correct.",
    "progress_file": os.path.expanduser("~/.cpp-mastery-progress.json"),
    "categories": CATEGORIES,
    "questions": QUESTIONS,
    "study": STUDY,
    "exam_overview": EXAM_OVERVIEW,
    "extra_menu": [
        {"label": "Compile and run a C++ snippet", "func": compile_and_run},
        {"label": "Static review of pasted code", "func": static_review},
    ],
    "disclaimer": (
        "Study aid only. Examples target modern C++ (C++17/20). "
        "Follow your course's required standard and compiler."
    ),
}


if __name__ == "__main__":
    try:
        run_app(CONFIG)
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Progress is saved.")
