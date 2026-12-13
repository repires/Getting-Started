# Contributing

Thanks for helping improve these Getting Started guides. This repository holds documentation only: `README.md`, `MAINTAINERS.md`, and the templates in `.github/`. There is no build step and no Makefile here.

## Before you start

- Search the [issues board](https://github.com/open-horizon-services/Getting-Started/issues) and open pull requests to see if your change already exists.
- For anything beyond a small typo fix, open an issue first and wait for maintainer guidance. This avoids duplicated work.

## Set up a change

1. Fork this repository and clone your fork.
2. Create a branch off `main` with a short, descriptive name, for example `docs/ws-token-guide`.
3. Make your change. Keep the existing structure of the guide, and do not copy tables or instructions that already exist elsewhere in this repository. Link to them instead.
4. Preview your change in the pull request diff before you ask for review.

## Pull requests

- Use a descriptive title that includes the issue number, for example `Add WebSocket token guidance (#42)`. If there is no issue, say so in the pull request body.
- Link the issue you fix in the pull request body with `Fixes #<issue-number>`, and follow the checklist in the pull request template.
- Sign off every commit for the Developer Certificate of Origin (DCO):
  ```sh
  git commit -s -m "docs: add WebSocket token guidance"
  ```
  The `-s` flag adds one `Signed-off-by` line per commit. Keep the message short and describe the change, not the process.
- Keep one pull request to one topic. Small, single-topic pull requests are reviewed faster.

## Review

Maintainers review every pull request. Address review comments in new commits on the same branch, or reply and explain your reasoning. A maintainer merges the pull request. Do not merge your own pull request.

## Contributing a new service

New services follow the process in [Contributing a New Microservice](README.md#contributing-a-new-microservice) and [Contributing a new top-level service](README.md#contributing-a-new-top-level-service-designed-to-be-a-deployment-pattern-or-deployment-policy). Those sections list the request fields and the Matrix room to post the request in. Do not duplicate that process here.

Questions about the design belong on the [issues board](https://github.com/open-horizon-services/Getting-Started/issues).
