# Contributing to Open Horizon Services

Thank you for your interest in contributing! This guide explains how you can contribute to this repository.

## 🛠️ Getting Started

1. **Fork the repository** on GitHub and clone your fork locally:

   ```bash
   gh repo fork open-horizon-services/Getting-Started --clone=true -- /home/dev/workspace/open-horizon-services/Getting-Started
   cd Getting-Started
   ```

2. **Add the upstream remote** (if not already set) and keep it up to date:

   ```bash
   git remote add upstream https://github.com/open-horizon-services/Getting-Started.git
   git fetch upstream
   ```

3. **Create a topic branch** from the latest `main` (or the branch the repository requests for PRs). Name it descriptively, using a short prefix that describes your change:

   ```bash
   git checkout -b improve-contributing-docs upstream/main
   ```

   > **Branch naming:** Use a concise, descriptive name. Many repos follow conventional commits style (e.g., `fix/doc-readme`, `feat/contributing-guides`). If the repository has a stated target branch for PRs (check `AGENTS.md` or the pull-request template), base your branch on that; otherwise use `main`.

4. **Set up your environment** — ensure you have the tools listed in the repository's development documentation.

## 📝 Making Changes

- Follow the existing code style and formatting in the repository.
- If adding new documentation, keep it consistent with the existing style (markdown, headings, tables).
- If modifying existing services, follow each service's `Makefile` conventions (`make init`, `make build`, `make test`, `make push`, `make publish`).
- For new microservices, see the "Contributing a New Microservice" section in the `README.md`.
- For new top-level services (deployment patterns/policies), see "Contributing a new top-level service designed to be a deployment pattern or deployment policy" in the `README.md`.

## ✍️ DCO Sign-off

Every commit must carry a **Signed-off-by** trailer to certify you have the right to submit the contribution. Use:

```bash
git commit -s
```

The trailer adds `Signed-off-by: Your Name <your.email@example.com>` to the commit message. The email must match the author's email on the commit. Without this, the DCO check will block the merge.

## 📤 Opening a Pull Request

1. **Push your branch** to your fork:

   ```bash
   git push origin improve-contributing-docs
   ```

2. **Open the PR** against the upstream repository, using the branch the repository requests (check `AGENTS.md` or the pull-request template for the target branch; default is `main` if none is specified):

   ```bash
   gh pr create --repo open-horizon-services/Getting-Started --head <your-login>:improve-contributing-docs --base main
   ```

3. **PR description** must contain the line `Fixes #17` (or `Closes #17` / `Fixes #17`) so the hive's contributor lane links the PR to the issue.

4. **Checklist** — the pull-request template requires:
   - [ ] The Guide has been linted against a language and grammar tool.
   - [ ] The Guide is easy to follow and understand for new users.

## 💬 Getting Help

- **Matrix chat:** Join the [open-horizon-examples room](https://chat.lfx.linuxfoundation.org/#/room/#open-horizon-examples:chat.lfx.linuxfoundation.org) and send a message tagged `#new-edge-service` to request new services or repositories.
- **Maintainers:** See `MAINTAINERS.md` for the current maintainer list and contact emails.

## 📄 License

By contributing, you agree that your contributions will be licensed under the repository's license.