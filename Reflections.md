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