# DSA Journal

A structured collection of Data Structures and Algorithms problems solved using **Python**.

This repository documents my learning and problem-solving journey, with an emphasis on understanding algorithmic patterns, writing clean and maintainable code, analyzing time and space complexity, and validating solutions through automated testing with **pytest**.

The goal is to build strong problem-solving fundamentals while developing the analytical and testing mindset required in software engineering and QA automation.

---

## Repository Structure

```text
DSA/
│
├── Strings/
├── arrays/
│
├── solutions/
│   ├── arrays/
│   ├── strings/
│   └── linked_lists/
│
├── notes/
│
├── progress/
│   └── tracker.md
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

**Directory overview:**

| Directory / File | Purpose |
|---|---|
| `solutions/` | Organized Python implementations of DSA problems |
| `Strings/` | Root-level string-related practice files |
| `arrays/` | Root-level array-related practice files |
| `notes/` | Algorithm explanations, patterns and learning notes |
| `progress/` | Problem-solving progress and tracking |
| `conftest.py` | Shared pytest fixtures and hooks |
| `pytest.ini` | Pytest configuration and test discovery |
| `requirements.txt` | Project dependencies |
| `.gitignore` | Files and directories excluded from Git |

---

## Problem Solutions

Solutions are organized by topic. Each documented problem includes its difficulty, algorithmic approach, and time and space complexity.

### Arrays

| # | Problem | Difficulty | Approach | Time | Space |
|---|---|---|---|---|---|
| 1 | [Two Sum](solutions/arrays/two_sum.py) | Easy | Hash Map | O(n) | O(n) |

### Strings

| # | Problem | Difficulty | Approach | Time | Space |
|---|---|---|---|---|---|
| 1 | [Valid Anagram](solutions/strings/valid_anagram.py) | Easy | Frequency Map | O(n) | O(1) |

### Linked Lists

| # | Problem | Difficulty | Approach | Time | Space |
|---|---|---|---|---|---|
| 1 | [Reverse Linked List](solutions/linked_lists/reverse_linked_list.py) | Easy | Iterative Reversal | O(n) | O(1) |

### Upcoming Topics

The following topics are part of the planned learning roadmap:

- Binary Search
- Stacks and Queues
- Recursion and Backtracking
- Sorting Algorithms
- Trees and Binary Trees
- Graph Algorithms
- Dynamic Programming
- Greedy Algorithms
- Two Pointers
- Sliding Window

These are planned areas of study, not completed sections.

---

## Testing Framework

Solutions are validated using **pytest**.

The repository includes shared test configuration and fixtures to support consistent test execution and reporting.

### Testing Features

- Automated test discovery
- Shared pytest fixtures
- Custom test markers
- Test execution timing
- Slow-test identification
- Custom terminal test summary
- Strict marker validation

### Test Configuration

| File | Responsibility |
|---|---|
| `pytest.ini` | Test discovery, execution options and markers |
| `conftest.py` | Shared fixtures, timing and reporting hooks |
| `requirements.txt` | Testing dependencies |

### Run the Tests

**1. Clone the repository**

```bash
git clone https://github.com/saqib777/DSA.git
cd DSA
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On Linux or macOS:

```bash
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Execute the test suite**

```bash
pytest
```

Run tests with more detailed output:

```bash
pytest -v
```

Run a specific solution's tests:

```bash
pytest solutions/arrays/ -v
```

*Note: Test coverage depends on the individual problem implementations and their corresponding test cases.*

---

## Algorithm Analysis

Understanding an algorithm involves more than obtaining the correct output.

Each solution is evaluated with consideration for:

- **Time Complexity:** How execution time grows with input size.
- **Space Complexity:** How additional memory requirements grow.
- **Edge Cases:** Empty inputs, duplicate values, boundary conditions and invalid inputs where applicable.
- **Correctness:** Whether the implementation produces the expected result.
- **Readability:** Whether the solution is understandable and maintainable.

Complexity analysis uses Big-O notation.

---

## Progress Tracker

Progress is documented by problem category, difficulty and completion status.

| Category | Target | Solved | Remaining |
|---|---:|---:|---:|
| Arrays | 20 | 1 | 19 |
| Strings | 15 | 1 | 14 |
| Linked Lists | 10 | 1 | 9 |
| Binary Search | 10 | 0 | 10 |
| Trees | 15 | 0 | 15 |
| Dynamic Programming | 15 | 0 | 15 |
| Graphs | 10 | 0 | 10 |
| **Total** | **95** | **3** | **92** |

For detailed daily logs, weekly summaries and category targets, see [Progress Tracker](progress/tracker.md).

---

## Learning Resources

- [Progress Tracker](progress/tracker.md)
- [Complexity Cheatsheet](notes/complexity_cheatsheet.md)
- [Patterns and Techniques](notes/patterns.md)

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Problem implementations |
| pytest | Automated testing |
| Git | Version control |
| GitHub | Source code management and documentation |

---

## Objectives

1. Develop a strong understanding of Data Structures and Algorithms.
2. Improve logical reasoning and problem-solving skills.
3. Understand common algorithmic patterns and their applications.
4. Write clean, modular and maintainable Python code.
5. Analyze time and space complexity.
6. Validate implementations through structured test cases.
7. Build consistency through daily practice and progress tracking.

---

## Repository Status

This is an actively maintained personal learning repository. Solutions, tests, notes and progress records will be updated as new topics are studied and problems are completed.

**Language:** Python  
**Testing:** pytest  
**Focus:** Data Structures, Algorithms, Problem Solving and Software Testing

---

*Learning one problem at a time. Understanding the logic, not just memorizing the solution.*
