<h1 align="center">⚡ DSA Journal</h1># 

<h3 align="center">THINK · SOLVE · OPTIMIZE</h3>

<p align="center">
  A structured journey through Data Structures, Algorithms and problem-solving using Python.
</p>

<p align="center">
  <a href="https://github.com/saqib777/DSA">
    <img src="https://img.shields.io/badge/Repository-DSA%20Journal-181717?style=for-the-badge&logo=github" alt="GitHub Repository"/>
  </a>
  <img src="https://img.shields.io/badge/Language-Python%203-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Testing-pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest"/>
  <img src="https://img.shields.io/badge/Focus-Problem%20Solving-8B5CF6?style=for-the-badge" alt="Problem Solving"/>
</p>

---

## `01` / About the Project

**DSA Journal** is my personal repository for learning, implementing and documenting Data Structures and Algorithms using Python.

Rather than simply collecting solutions, this repository focuses on understanding the logic behind each problem, identifying efficient algorithmic approaches, analyzing complexity and validating implementations through structured test cases.

The objective is to develop strong problem-solving fundamentals while maintaining the engineering discipline of writing readable, testable and maintainable code.

### Core Principles

| Principle | Focus |
|---|---|
| 🧠 Problem Solving | Understand the problem before writing code |
| ⚙️ Algorithm Design | Identify patterns and optimize approaches |
| 📊 Complexity Analysis | Evaluate time and space requirements |
| 🧪 Test-Driven Validation | Validate solutions with pytest |
| 📝 Documentation | Record approaches, edge cases and learnings |
| 📈 Consistency | Track progress and learning milestones |

---

## `02` / Technology Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,pytest,git,github,vscode" alt="Technology Stack"/>
</p>

| Technology | Application |
|---|---|
| Python 3 | Algorithm implementation |
| pytest | Automated testing |
| Git | Version control |
| GitHub | Repository management |
| VS Code | Development environment |

---

## `03` / DSA Learning Roadmap

The repository follows a progressive learning structure, starting with fundamental data structures and moving towards more advanced algorithmic techniques.

```mermaid
flowchart TB
    A["DATA STRUCTURES & ALGORITHMS"]

    A --> B["FOUNDATIONS"]
    A --> C["LINEAR STRUCTURES"]
    A --> D["NON-LINEAR STRUCTURES"]
    A --> E["ALGORITHMIC PATTERNS"]

    B --> B1["Complexity Analysis"]
    B --> B2["Arrays"]
    B --> B3["Strings"]

    C --> C1["Linked Lists"]
    C --> C2["Stacks"]
    C --> C3["Queues"]

    D --> D1["Trees"]
    D --> D2["Graphs"]
    D --> D3["Heaps"]

    E --> E1["Binary Search"]
    E --> E2["Two Pointers"]
    E --> E3["Sliding Window"]
    E --> E4["Recursion"]
    E --> E5["Dynamic Programming"]

    style A fill:#312E81,color:#fff,stroke:#818CF8
    style B fill:#1E3A5F,color:#fff,stroke:#60A5FA
    style C fill:#134E4A,color:#fff,stroke:#2DD4BF
    style D fill:#4C1D45,color:#fff,stroke:#E879F9
    style E fill:#713F12,color:#fff,stroke:#FBBF24
```

### Topic Progress

| Topic | Status |
|---|---|
| Arrays | 🟢 In Progress |
| Strings | 🟢 In Progress |
| Linked Lists | 🟢 In Progress |
| Binary Search | ⚪ Planned |
| Stacks & Queues | ⚪ Planned |
| Recursion & Backtracking | ⚪ Planned |
| Sorting Algorithms | ⚪ Planned |
| Trees & Binary Trees | ⚪ Planned |
| Graphs | ⚪ Planned |
| Dynamic Programming | ⚪ Planned |
| Greedy Algorithms | ⚪ Planned |

*Status reflects the current learning roadmap, not mastery or completion.*

---

## `04` / Problem Solutions

Every problem is approached with an emphasis on correctness, readability and algorithmic efficiency.

### Arrays

| # | Problem | Difficulty | Technique | Complexity |
|---|---|---|---|---|
| 01 | [Two Sum](solutions/arrays/two_sum.py) | Easy | Hash Map | O(n) / O(n) |

### Strings

| # | Problem | Difficulty | Technique | Complexity |
|---|---|---|---|---|
| 01 | [Valid Anagram](solutions/strings/valid_anagram.py) | Easy | Frequency Map | O(n) / O(1) |

### Linked Lists

| # | Problem | Difficulty | Technique | Complexity |
|---|---|---|---|---|
| 01 | [Reverse Linked List](solutions/linked_lists/reverse_linked_list.py) | Easy | Iterative Reversal | O(n) / O(1) |

*Complexity is shown as Time / Auxiliary Space. Verify the linked-list implementation and paths against the current files.*

---

## `05` / Problem-Solving Workflow

A consistent workflow is followed for understanding, implementing and validating each problem.

```mermaid
flowchart TD
    A(["START"]) --> B["Read and Understand Problem"]
    B --> C["Identify Inputs and Constraints"]
    C --> D["Explore Possible Approaches"]
    D --> E["Select Optimal Algorithm"]
    E --> F["Implement in Python"]
    F --> G["Analyze Time & Space Complexity"]
    G --> H["Write Pytest Test Cases"]
    H --> I{"Tests Passing?"}
    I -->|No| J["Debug and Refine"]
    J --> H
    I -->|Yes| K["Document Solution"]
    K --> L["Update Progress Tracker"]
    L --> M(["COMPLETED"])

    style A fill:#166534,color:#fff,stroke:#4ADE80
    style M fill:#166534,color:#fff,stroke:#4ADE80
    style I fill:#713F12,color:#fff,stroke:#FBBF24
```

### What I evaluate in each solution

- **Correctness:** Does the implementation solve the problem?
- **Edge Cases:** Does it handle empty inputs, duplicates and boundary conditions?
- **Time Complexity:** How does execution time scale with input size?
- **Space Complexity:** How much additional memory is required?
- **Readability:** Is the implementation clean and understandable?
- **Test Coverage:** Are important scenarios validated?

---

## `06` / Automated Testing

One of the important parts of this repository is the use of `pytest` to validate algorithm implementations.

Instead of relying only on manually checking outputs, the testing setup provides a consistent environment for executing and monitoring test cases.

### Testing Infrastructure

| Component | Responsibility |
|---|---|
| `pytest.ini` | Test discovery and configuration |
| `conftest.py` | Shared fixtures and pytest hooks |
| `requirements.txt` | Testing dependencies |
| pytest markers | Test categorization |
| Timing hooks | Execution-time reporting |

### Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/saqib777/DSA.git
cd DSA
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

**3. Activate the environment**

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Execute tests**

```bash
pytest -v
```

**6. Run a specific test directory**

```bash
pytest solutions/arrays/ -v
```

---

## `07` / Progress & Learning Statistics

The repository includes a progress tracker to maintain consistency and monitor problem-solving activity.

| Metric | Current Progress |
|---|---:|
| Problems Solved | 3 |
| Arrays | 1 |
| Strings | 1 |
| Linked Lists | 1 |
| Other Topics | Planned |

### Learning Targets

```text
Arrays                  [#-------------------]  1 / 20
Strings                 [#-------------------]  1 / 15
Linked Lists            [##------------------]  1 / 10
Binary Search           [--------------------]  0 / 10
Trees                   [--------------------]  0 / 15
Dynamic Programming     [--------------------]  0 / 15
Graphs                  [--------------------]  0 / 10
```

For detailed daily logs, weekly summaries and category targets:

📌 **[View Progress Tracker](progress/tracker.md)**

---

## `08` / GitHub Activity

<p align="center">
  <img width="49%" src="https://github-readme-stats.vercel.app/api?username=saqib777&show_icons=true&theme=tokyonight&hide_border=true&rank_icon=github" alt="GitHub Statistics"/>
  <img width="49%" src="https://github-readme-stats.vercel.app/api/top-langs/?username=saqib777&layout=compact&theme=tokyonight&hide_border=true" alt="Most Used Languages"/>
</p>

<p align="center">
  <img width="85%" src="https://streak-stats.demolab.com?user=saqib777&theme=tokyonight&hide_border=true" alt="GitHub Contribution Streak"/>
</p>

*These cards display account-level GitHub activity and language statistics, not DSA repository-specific progress. Third-party card availability may vary.*

---

## `09` / Repository Structure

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

The repository structure will evolve as new topics, solutions and test cases are introduced.

---

## `10` / Future Improvements

- Expand the collection of solved DSA problems.
- Introduce dedicated test coverage for every solution.
- Add alternative approaches where meaningful.
- Document common algorithmic patterns.
- Introduce GitHub Actions for automated test execution.
- Improve complexity analysis and edge-case documentation.
- Maintain regular progress updates.

---

## Connect

<p align="center">
  <a href="https://github.com/saqib777">
    <img src="https://img.shields.io/badge/GitHub-saqib777-181717?style=for-the-badge&logo=github" alt="GitHub"/>
  </a>
</p>

<p align="center">
  <b>One problem at a time. One concept at a time.</b>
  <br/>
  <i>Understanding the logic, not just memorizing the solution.</i>
</p>
