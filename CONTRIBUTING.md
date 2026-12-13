# Contributing to Open Horizon Services

## Overview
This document describes how to contribute to the Open Horizon Services project. Contributions are welcome from anyone with a GitHub account.

## How to contribute

1. **Fork the repository** on GitHub and clone your fork locally.
2. **Create a branch** for your change:
   ```bash
   git checkout -b <your-branch-name> upstream/main
   ```
   Replace `<your-branch-name>` with a short, descriptive name (e.g., `docs-contributing`).
3. **Make your changes**. Follow the project's coding style and conventions.
4. **Run tests and lint** to ensure your changes are correct:
   ```bash
   make test
   make lint
   ```
   (Adjust commands if the repository uses different scripts.)
5. **Commit your changes** with a signed commit:
   ```bash
   git commit -s -m "docs: add detailed CONTRIBUTING.md"
   ```
   The `-s` flag adds a `Signed-off-by` trailer with your GitHub email, required for DCO verification.
6. **Push your branch** to your fork:
   ```bash
   git push origin <your-branch-name>
   ```
7. **Open a Pull Request** against the `main` branch of `open-horizon-services/Getting-Started`. In the PR description, include the line:
   ```
   Fixes #17
   ```
   This links the PR to the issue.

## Development workflow

- **Branch base**: always base your branch on `upstream/main` to stay up to date.
- **Sync frequently**: run `git fetch upstream` and `git rebase upstream/main` often to avoid large merge conflicts.
- **Testing**: the repository uses `make test` for unit tests and `make lint` for style checks. Ensure all tests pass and linting succeeds before pushing.
- **CI**: GitHub Actions will run on each PR. Do not push again while a CI run is pending unless you are addressing a failure or review request.

## Code style and conventions

- Follow the existing code style (indentation, naming, etc.) as seen in the repository.
- Use meaningful commit messages that explain *what* changed and *why*.
- Keep changes small and focused on a single topic.
- Do not modify unrelated files or add unnecessary code.

## Testing and linting

- **Unit tests**: located in the `test/` directory, run with `make test`.
- **Linting**: uses a linter configured in the repository; run with `make lint`.
- **Coverage**: ensure test coverage does not decrease.

## Pull request process

1. Ensure your PR passes CI.
2. Address any feedback from maintainers promptly.
3. Once approved, a maintainer will merge the PR.

## License and DCO

All contributions must be made under the project's license and include a `Signed-off-by` trailer in each commit, as required by the Developer Certificate of Origin (DCO).

## Contact

If you have questions, reach out in the `#open-horizon-examples` Matrix room or open an issue in this repository.