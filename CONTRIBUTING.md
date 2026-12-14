# Contributing to Getting-Started

Welcome, and thank you for considering a contribution to the Open Horizon
Services project. This repository is the getting-started guide for the
`open-horizon-services` organization: it explains how to install a management
hub, register an edge node, and propose new services. Contributions that fix
errors, clarify steps, or fill gaps for new users are especially valuable here.

This guide is modeled on the
[Open Horizon contributing guide](https://github.com/open-horizon/.github/blob/master/CONTRIBUTING.md)
and adapted to the specifics of this repository. For the technical background
behind the steps below, see the [README](README.md).

## Code of Conduct

This project follows the
[LF Projects code of conduct](https://lfprojects.org/policies/code-of-conduct/).
By participating, you agree to abide by its terms. Please keep discussions
helpful, respectful, and focused on the technical issue at hand.

## Before you start

* Search the [issues](https://github.com/open-horizon-services/Getting-Started/issues)
  of this repository, and of the repository your change concerns, to see
  whether it has already been reported.
* Check the [Open Horizon wiki](https://wiki.lfedge.org/display/OH/Project+Contributions)
  and the [documentation site](https://open-horizon.github.io/) — your
  question may already be answered there.
* For usage and getting-started questions, visit the Open Horizon
  [Element workspace](https://chat.lfx.linuxfoundation.org/#/welcome) and the
  `open-horizon-examples` Matrix room (see below).
* For code questions about a specific service or component, open an issue in
  that service's repository.

## Ways to contribute

* **Documentation fixes for this repository** — corrections, broken links,
  missing prerequisites, unclear steps. Follow
  [Making changes](#making-changes) below.
* **Bug reports and feature requests** — open an issue in the relevant
  repository describing the problem, what you expected, and steps to
  reproduce it where applicable.
* **New edge services** — follow
  [Proposing a new service](#proposing-a-new-service) below. New services are
  requested through Matrix, not by opening a pull request against this
  repository.
* **Changes to an existing service** — open a pull request in that service's
  own repository, using the same commit and pull request rules described
  below.

## Proposing a new service

New services live in their own repositories under the
`open-horizon-services` organization. To request one:

1. [Log in to Matrix](https://chat.lfx.linuxfoundation.org/#/login) (or create
   an account), then join the
   [`open-horizon-examples`](https://chat.lfx.linuxfoundation.org/#/room/#open-horizon-examples:chat.lfx.linuxfoundation.org)
   room and press **Join the discussion**.
2. Send a message in that room containing the tag `#new-edge-service`, a
   brief description of the service, the desired name of the service, and the
   GitHub usernames of each maintainer/contributor to be added to the new
   repository. The tag notifies the maintainers; `@tfine` can be selected from
   the dropdown after typing `@tfine`.

Use this format:

> #new-edge-service @tfine:chat.lfx.linuxfoundation.org Hello, I would like a new service repo created with the name of {name}. The maintainers will be {@maintainer1, @maintainer2, ...}

Naming conventions:

* Microservices designed to be building blocks incorporated into a variety of
  edge solutions are prepended with `"service-"`, like
  [`service-mqtt`](https://github.com/open-horizon-services/service-mqtt).
* Top-level services designed to be deployment patterns or deployment
  policies use a capitalized name, similar to `Achatina` in the
  [README](README.md).

All services in the organization follow a similar structure and set of files
so each service is easy to build, test, publish, and deploy. When your
repository is created, model it on
[`web-helloworld-python`](https://github.com/open-horizon-services/web-helloworld-python),
which shows the minimum set of files a service should have. In particular:

* A `Makefile` providing the standard targets (`init`, `build`, `dev`,
  `run`, `stop`, `agent-run`, `agent-stop`, `test`, `push`, `publish`,
  `clean`, `distclean` for microservices; top-level pattern/policy services
  additionally provide `publish-service`, `publish-pattern`, and
  `register-pattern`). See the
  [microservice targets](README.md#makefile-targets-for-microservices) and
  [top-level service targets](README.md#makefile-targets-for-top-level-services-designed-to-be-a-deployment-pattern-or-deployment-policy).
* A service definition file, `service.json`, used to publish the service to a
  management hub. Services composed as a deployment pattern also need a
  `pattern.json` file. See
  [Files for microservices](README.md#files-for-microservices).

## Making changes

1. Fork the repository you are changing, create a branch from `main` (this
   repository's default branch), and make your change there.
2. Keep the change focused on one issue. If you are fixing a problem that has
   no issue yet, open one first so the discussion is linked to the change.
3. Verify your change before submitting. For documentation changes, run the
   text through a language and grammar tool, check that every link works,
   and re-read the rendered page to confirm it is easy to follow for new
   users. For service changes, build, run, and test the service using its
   Makefile targets; the `test` target assumes the container is running (see
   the [README](README.md#makefile-targets-for-microservices)).
4. Commit with a sign-off (see [Signing your commits](#signing-your-commits)).
5. Open a pull request against the repository you changed:
   * Give the pull request a **descriptive title that includes the issue
     number**, for example `Add edge-node cleanup step to guide (#17)`.
   * In the pull request body, include the statement
     `Fixes #ISSUE_NUMBER` with the real issue number. This is required by
     the pull request template and links your change to the issue it resolves.
   * Complete the pull request template checklist honestly: the guide has
     been linted against a language and grammar tool, and it is easy to
     follow and understand for new users.
   * Make sure the branch has no merge conflicts with the base branch and
     that all checks pass.
6. A maintainer (see [MAINTAINERS.md](MAINTAINERS.md)) will review the pull
   request, may request changes, and merges it once approved. Please respond
   to review feedback with follow-up commits or an explanation.

## Signing your commits

All commits must include a `Signed-off-by` trailer certifying the
[Developer Certificate of Origin (DCO)](https://developercertificate.org/),
which states that you wrote the change or otherwise have the right to submit
it under its license. Sign off by committing with `git commit -s`:

```console
git commit -s -m "Describe the change (#17)"
```

This appends a line such as the following to your commit message:

```text
Signed-off-by: Random J Developer <random@developer.example.org>
```

## Reporting bugs, feedback, and feature requests

Open an issue in the repository the report concerns — this repository for
problems with the getting-started guide itself, the relevant service
repository otherwise. Include:

* a clear, descriptive title (including the issue number once assigned, when
  referring to it from a pull request),
* what happened, what you expected to happen, and steps to reproduce or
  locate the relevant documentation,
* for feature requests, the use case the feature would serve.

Maintainers triage issues and link accepted work to pull requests with
`Fixes #ISSUE_NUMBER`, so please check existing issues before opening a new
one to avoid duplicates.

## Questions

* General and usage questions: the Open Horizon
  [Element workspace](https://chat.lfx.linuxfoundation.org/#/welcome) and the
  `open-horizon-examples` Matrix room linked above.
* Project contribution process: the
  [Open Horizon wiki](https://wiki.lfedge.org/display/OH/Project+Contributions).
* Maintainer responsibilities and membership: [MAINTAINERS.md](MAINTAINERS.md).

Thank you for helping new users get started with Open Horizon Services.
