# SE LAB 5
## Static Code Analysis

### Reflections
1. Which issues were the easiest to fix, and which were the hardest? Why?

    The easiest issues to fix were style-related ones. These fixes that didn’t affect program logic.
    The hardest issues were the security-related ones. These require understanding how the code behaves at runtime and deciding on safe, functional replacements.

2. Did the static analysis tools report any false positives? If so, describe one example.

    Not exactly, there were some flags related to adding extra newlines for more readability, while technically correct in such a short script the lack of two blank lines didn’t impact readability or functionality significantly.

3. How would you integrate static analysis tools into your actual software development workflow?

    Static analysis tools like Pylint, Flake8, and Bandit can be integrated both locally and in CI pipelines:
    - Local development: Configure a pre-commit hook (using tools like pre-commit or git hooks) to automatically run Flake8 and Bandit before committing code.
    - Continuous Integration (CI): Add these tools as part of a GitHub Actions or GitLab CI pipeline so that every pull request runs linting and security checks automatically.
    - IDE Integration: Enable linting inside the editor (like VS Code or PyCharm) for real-time feedback.

4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?

    After applying the fixes:
    Security improved by removing eval() and handling specific exceptions/logging exceptions properly.
    Robustness increased through the use of context managers (with open(...)) and explicit encodings, reducing resource leaks and cross-platform issues.
    Readability improved due to better naming, spacing, and f-strings.
    Maintainability increased by removing unused imports.


### Table
| Issue | Type | Line(s) | Description | Fix Approach |
| --------- | -------- | ----------- | --------------- | ---------------- |
| Invalid input parameters | Bug | 11 | Unintended or wrong input parameters can cause errors in runtime. | Add input validation to functions that take user input. |
| Use of `eval()` | Security | 59 | `eval()` can execute unsafe code and lead to security vulnerabilities. | Can be replaced with `print('eval used')` to obtain same functionality |
| Bare `except` block (`try/except/pass`) | Security / Reliability | 19 | Silently ignoring all exceptions can lead to errors which are harder to catch. | Catch specific exceptions or log them using `logging.exception()` |
| Dangerous default mutable argument `logs=[]` | Bug | 8 | Mutable defaults retain data between function calls, causing unintended behavior. | Use `logs=None` and initialize with `if logs is None: logs = []` |
| Missing `with` context for file operations | Resource Management | 26, 32 | Files opened without `with` might not close properly on exceptions. | Use context managers |
| No encoding specified in `open()` | Reliability | 26, 32 | Default encoding varies across systems; may cause Unicode errors. | Specify encoding explicitly: `encoding="utf-8"`.                                                                  |
| Unused import: `logging` | Code Hygiene | 2 | The `logging` module is imported but unused. | Remove the import or use it for proper error logging. |
| Missing final newline | Style | 61 | File should end with a single newline. | Add a newline at the end of the file. |
| Regular string formatting instead of f-string | Readability | 12 | Old-style string formatting is less readable and modern alternatives exist. | Use f-strings  |
| Missing docstrings for functions and module | Documentation | Multiple | Functions lack docstrings explaining purpose and parameters. | Add descriptive docstrings that explains the role of the code block. |
| Function names not in snake case | Style | 8, 14, 22, 25, 31, 36, 41 | Function names should follow `snake_case` for readability and consistency. | Rename all functions appropriately |