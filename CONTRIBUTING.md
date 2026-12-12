# Contributing to Open Horizon Services

Welcome! Thank you for considering a contribution. This guide expands on the
[Open Horizon contribution guideline](https://github.com/open-horizon/.github/blob/master/CONTRIBUTING.md)
with the specifics for `open-horizon-services` service repositories.

## Code of Conduct

Open Horizon governs its participants according to the Contributor
[Code of Conduct](https://lfprojects.org/policies/code-of-conduct/).
As a contributor, you agree to uphold this code. See also
[Community Membership](https://wiki.lfedge.org/display/OH/Community+Membership)
for maintainer roles and how to become a maintainer.

## FAQ and General Questions

Before asking, check:

- [Project Contributions wiki](https://wiki.lfedge.org/display/OH/Project+Contributions)
- [Documentation website](https://open-horizon.github.io/)
- Existing [issues](../../issues) in this repository — search before filing

Code questions should be filed as a new issue (see
[Reporting Bugs](#reporting-bugs-providing-feedback-or-requesting-features)).
You can also ask in the Open Horizon chat workspace
(`#open-horizon-examples` on Matrix:
<https://chat.lfx.linuxfoundation.org/#/room/#open-horizon-examples:chat.lfx.linuxfoundation.org>).

## How to Contribute

Ways to contribute include bug fixes, performance improvements, code
formatting, documentation, and new services. The issues list is a good
place to find work. Note the issue number before starting — you will need
it in the pull request title and body (see [Pull Requests](#pull-requests)).

### Contributing a New Microservice or Top-Level Service

New services in `open-horizon-services` are requested, not pushed cold:

1. Log in to (or create) a Matrix account at
   <https://chat.lfx.linuxfoundation.org/#/login>.
2. Join `#open-horizon-examples` and press `Join the discussion`.
3. Post a message tagged `#new-edge-service` that notifies the maintainer
   and lists every maintainer/contributor to be added to the new repository:

   > #new-edge-service @tfine:chat.lfx.linuxfoundation.org Hello, I would
   > like a new service repo created with the name of {name}. The
   > maintainers will be {@maintainer1, @maintainer2, ...}

4. Wait for the repository to be created, then fork it and develop there.
5. Open a pull request against that service repository (see below).

For a top-level service meant to be used as a deployment pattern or policy,
the same chat post applies. Name the service in Capitalized form (like
`Achatina`).

### Service Structure

Every service follows the same structure so it is easy to build, test,
publish, and deploy. Use
[web-helloworld-python](https://github.com/open-horizon-services/web-helloworld-python)
as the minimum example.

#### Required files

- `service.json` — service definition used to publish to a management hub
  (see the
  [example](https://github.com/open-horizon-services/web-helloworld-python/blob/main/service.json)).
- `Makefile` — with the targets below.
- Service source code and a `README` describing what the service does.

Top-level pattern/policy services also need `pattern.json`.

#### Makefile targets (microservices)

| Target       | Purpose                                             |
| ------------ | --------------------------------------------------- |
| `init`       | Scaffolding / operator code generation              |
| `build`      | Build the container                                 |
| `dev`        | Shell in the container, source dir mounted          |
| `run`        | Run container locally                               |
| `stop`       | Stop and remove the container                       |
| `agent-run`  | Deploy to your edge node using the agent            |
| `agent-stop` | Stop the container from `agent-run`                 |
| `test`       | Test (assumes container is running)                 |
| `push`       | Push to a Docker-compatible registry                |
| `publish`    | Verify and publish the service                      |
| `clean`      | `stop` plus remove the container image              |
| `distclean`  | Remove containers/images and prune Docker network   |

Top-level pattern/policy services add `publish-service`,
`publish-pattern` (publishes the pattern in `pattern.json`), and
`register-pattern` (registers an edge node with the published pattern)
instead of the single `publish` target.

## Pull Requests

To increase the chances of your change being merged, ensure that your
pull request:

- **Title** is descriptive and includes the issue number, e.g.
  `Fix #42: add health endpoint to web-helloworld-python`.
- **Body** links the issue with a closing keyword on its own line:
  `Fixes #ISSUE_NUMBER` (use `Fixes` for a change that resolves it;
  `Refs #ISSUE_NUMBER` only when the issue must stay open).
- Follows all guidelines in this document.
- Passes all checks and has no conflicts.
- Has a well-written title and message that briefly explain the proposed
  changes (what changed and why).
- Completes the checklist from the pull request template:
  - [ ] The Guide has been linted against a language and grammar tool.
  - [ ] The Guide is easy to follow and understand for new users.

Then a maintainer reviews and merges it — contributors do not merge their
own pull requests.

### Signing Commits (DCO)

Sign every commit with a `Signed-off-by` trailer:

```shell
git commit -s -m "Your descriptive message"
```

This adds:

```
Signed-off-by: Random J Developer <random@developer.example.org>
```

This shows agreement to the
[Developer Certificate of Origin (DCO)](https://developercertificate.org/):
you certify you wrote (or have the right to submit) your contribution.
The trailer email must match the commit author email, or the DCO check
will block the merge.

### Branching

- Branch from `main` (or the integration branch named in the repository
  instructions, if any): `git checkout -b <branch> upstream/main` after
  `git fetch upstream`.
- Keep each pull request focused on one issue/change.

## Reporting Bugs, Providing Feedback, or Requesting Features

Bug reports, feedback, and feature requests are welcome.

1. Search existing [issues](../../issues) first to avoid duplicates.
2. Open a [new issue](https://help.github.com/en/github/managing-your-work-on-github/creating-an-issue)
   in the relevant repository with a descriptive title (include the
   affected service name), steps to reproduce, expected vs. actual
   behavior, and relevant logs/versions.
3. For a new service, use the Matrix `#new-edge-service` flow above
   instead of a plain issue.

Maintainers for this repository are listed in [MAINTAINERS.md](MAINTAINERS.md).

## License

Contributions are made under the Apache License 2.0 terms that apply to
the project.
