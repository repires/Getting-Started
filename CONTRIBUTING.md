# Contributing to Open Horizon Services

Thank you for your interest in contributing to the Open Horizon Services project!

This document provides detailed guidelines for contributing to this repository, including how to:
- Report bugs and request features
- Contribute new microservices
- Set up your development environment
- Submit pull requests

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Reporting Issues](#reporting-issues)
- [Contributing a New Microservice](#contributing-a-new-microservice)
- [Development Workflow](#development-workflow)
- [Makefile Targets](#makefile-targets)
- [Required Files](#required-files)
- [Commit Messages and DCO](#commit-messages-and-dco)
- [Pull Request Process](#pull-request-process)
- [Testing](#testing)
- [Getting Help](#getting-help)

## Code of Conduct

This project and everyone participating in it is governed by the [Open Horizon Code of Conduct](https://github.com/open-horizon/open-horizon/blob/master/docs/code-of-conduct.md). By participating, you are expected to uphold this code. Please report unacceptable behavior to the maintainers listed in [MAINTAINERS.md](MAINTAINERS.md).

## Getting Started

### Prerequisites

Before contributing, ensure you have:

- **Git** installed and configured
- **GitHub account** - [Create one here](https://github.com/join) if you don't have one
- **Matrix account** - Required for discussing new services (see [Contributing a New Microservice](#contributing-a-new-microservice))
- **Docker** - For building and running containers (most services use Docker)
- **Make** - For running Makefile targets

### Fork and Clone

1. Fork this repository on GitHub:
   - Go to https://github.com/open-horizon-services/Getting-Started
   - Click the "Fork" button in the top-right corner

2. Clone your fork locally:
   ```bash
   git clone https://github.com/<your-username>/Getting-Started.git
   cd Getting-Started
   ```

3. Add the upstream repository as a remote:
   ```bash
   git remote add upstream https://github.com/open-horizon-services/Getting-Started.git
   git fetch upstream
   ```

## Reporting Issues

### Bug Reports

When reporting a bug, please include:

- **Description**: Clear description of the problem
- **Steps to reproduce**: Exact steps to trigger the issue
- **Expected behavior**: What you expected to happen
- **Actual behavior**: What actually happened
- **Environment**: OS, architecture, Open Horizon version, etc.
- **Logs**: Relevant log output (remove sensitive information)

### Feature Requests

For feature requests, please include:

- **Description**: What feature you'd like to see
- **Use case**: Why this feature would be useful
- **Alternatives considered**: Any alternative approaches you've thought about

## Contributing a New Microservice

If you want to contribute a new edge microservice to the `open-horizon-services` project, follow these steps:

### Step 1: Discuss Your Service in Matrix Chat

1. [Login or create a Matrix account](https://chat.lfx.linuxfoundation.org/#/login) if you haven't yet
2. Visit the [#open-horizon-examples](https://chat.lfx.linuxfoundation.org/#/room/#open-horizon-examples:chat.lfx.linuxfoundation.org) room
3. Press `Join the discussion` to enable public messages
4. Send a message following this format:

   ```
   #new-edge-service @tfine:chat.lfx.linuxfoundation.org Hello, I would like a new service repo created with the name of {name}. The maintainers will be {@maintainer1, @maintainer2, ...}
   ```

   **Example:**
   ```
   #new-edge-service @tfine:chat.lfx.linuxfoundation.org Hello, I would like a new service repo created with the name of my-sensor-service. The maintainers will be @your-github-username
   ```

### Step 2: Wait for Repository Creation

Maintainers will create a new repository for your service and add you as a maintainer. You'll be notified in the Matrix chat when the repository is ready.

### Step 3: Develop Your Service

Each service in the `open-horizon-services` project follows a similar structure to make services easy to build, test, publish, and deploy.

**Reference implementation:** See [web-helloworld-python](https://github.com/open-horizon-services/web-helloworld-python) for an example of the minimum set of files a service should have.

## Contributing a Top-Level Service (Pattern/Policy)

For top-level services designed to be deployment patterns or policies:

1. Follow the same Matrix chat process as above (tag with `#new-edge-service`)
2. Provide a brief description of the service
3. Include GitHub usernames of all maintainers/contributors to add
4. Use a **capitalized name** (e.g., `Achatina`)

**Reference implementation:** See the `Achatina` service for an example of a pattern/policy service structure.

## Development Workflow

### Creating a Branch

Always create a feature branch from the latest `main`:

```bash
# Update your local main branch
git checkout main
git pull upstream main

# Create a new branch for your changes
git checkout -b feature/your-feature-name
```

**Branch naming conventions:**
- `feature/<description>` - New features
- `fix/<description>` - Bug fixes
- `docs/<description>` - Documentation changes
- `refactor/<description>` - Code refactoring

### Making Changes

1. Make your changes in your feature branch
2. Test your changes locally (see [Testing](#testing))
3. Commit your changes with DCO sign-off (see [Commit Messages and DCO](#commit-messages-and-dco))
4. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

### Keeping Your Branch Updated

Regularly sync with upstream to avoid merge conflicts:

```bash
git checkout main
git pull upstream main
git checkout feature/your-feature-name
git rebase main
```

## Makefile Targets

Services in this project should implement standard Makefile targets. Here are the common targets:

### For Microservices

| Target | Description |
|--------|-------------|
| `init` | Create scaffolding or run code generation (mostly for operator services) |
| `build` | Build the container image |
| `dev` | Open a shell in the container for development with source dir mounted |
| `run` | Run container locally |
| `stop` | Stop and remove the container |
| `agent-run` | Deploy the container to your edge node using the agent |
| `agent-stop` | Stop the container running from `agent-run` |
| `test` | Run tests (assumes container is running) |
| `push` | Push image to Docker-compliant registry |
| `publish` | Verify and publish the service |
| `clean` | Stop container and remove container image |
| `distclean` | Clean everything: remove containers, images, prune Docker networks |

**Example:** See the [Makefile in web-helloworld-python](https://github.com/open-horizon-services/web-helloworld-python/blob/89ecbea75dfbd40ab939a711c879db81907120d1/Makefile) for implementation examples (dev target at line 18, test target at line 31).

### For Pattern/Policy Services

| Target | Description |
|--------|-------------|
| `init` | Create scaffolding or run code generation |
| `build` | Build the container image |
| `dev` | Open a shell in the container for development |
| `run` | Run container locally |
| `stop` | Stop and remove the container |
| `agent-run` | Deploy to edge node using agent |
| `agent-stop` | Stop container from `agent-run` |
| `test` | Run tests (assumes container is running) |
| `push` | Push image to registry |
| `publish-service` | Verify and publish the service |
| `publish-pattern` | Publish pattern using `pattern.json` properties |
| `register-pattern` | Register edge node with published pattern |
| `clean` | Stop and remove container image |
| `distclean` | Clean everything |

## Required Files

### Microservices

Each microservice must include at minimum:

1. **Service definition JSON** (`service.json`)
   - Used to publish the service to a management hub
   - [Example from web-helloworld-python](https://github.com/open-horizon-services/web-helloworld-python/blob/main/service.json)

2. **Makefile** with standard targets (see above)

3. **Dockerfile** for building the container image

4. **README.md** describing the service

5. **Source code** for the service

### Pattern/Policy Services

In addition to the above, pattern/policy services must include:

1. **Service definition JSON** (`service.json`)
2. **Pattern definition JSON** (`pattern.json`)
   - Used to publish the deployment pattern
   - See Achatina service for example

## Commit Messages and DCO

### Developer Certificate of Origin (DCO)

All commits must be signed off with the Developer Certificate of Origin (DCO). This certifies that you have the right to submit your contribution under the project's license.

**Always use `git commit -s` to sign off:**

```bash
git commit -s -m "Your commit message"
```

This automatically adds a `Signed-off-by: Your Name <your.email@example.com>` trailer to your commit message.

**Important:** The email in the Signed-off-by trailer must match your Git commit author email.

To check your Git configuration:
```bash
git config user.name
git config user.email
```

If needed, set them:
```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### Commit Message Format

Use clear, descriptive commit messages:

```
Short summary (50 chars or less)

Longer description explaining what changed and why,
wrapped at 72 characters. Explain the motivation for
the change, not just what was done.

- Bullet points if needed
- Reference issues: Fixes #123, Related to #456
```

**Good examples:**
- `feat: add sensor data collection service`
- `fix: resolve container startup failure on ARM`
- `docs: update installation instructions`
- `refactor: simplify Makefile targets`

## Pull Request Process

### Opening a Pull Request

1. Ensure your branch is up to date with upstream `main`
2. Push your branch to your fork
3. Go to the original repository: https://github.com/open-horizon-services/Getting-Started
4. Click "New pull request"
5. Select your fork and branch
6. Fill out the pull request template:

   ```
   ## Issues 
   Fixes #ISSUE_NUMBER

   ## Checklist 
   - [ ] The Guide has been linted against a language and grammar tool.
   - [ ] The Guide is easy to follow and understand for new users.
   ```

   **Remember to replace `#ISSUE_NUMBER` with the actual issue number.**

7. Submit the pull request

### PR Description Guidelines

Your PR description should include:

- **What:** Brief summary of changes
- **Why:** Motivation for the changes
- **How:** Technical details if non-obvious
- **Testing:** How you tested the changes
- **Issues:** Link to related issues using `Fixes #N` or `Refs #N`

### Review Process

1. Maintainers will review your PR
2. Address any feedback by pushing additional commits
3. Once approved, a maintainer will merge your PR
4. Your branch can be safely deleted after merging

**Note:** You cannot merge your own PR - a maintainer must review and merge it.

## Testing

### Running Tests Locally

Most services use Make targets for testing:

```bash
# Build and run the service
make build
make run

# Run tests (service must be running)
make test

# Stop and clean up
make stop
make clean
```

### Testing Checklist

Before submitting a PR, verify:

- [ ] Service builds successfully (`make build`)
- [ ] Service runs locally (`make run`)
- [ ] Tests pass (`make test`)
- [ ] Service can be deployed to edge node (`make agent-run`)
- [ ] Service stops cleanly (`make agent-stop`)
- [ ] No linting errors in code or documentation
- [ ] Documentation is clear and follows the checklist in the PR template

## Getting Help

### Matrix Chat

Join us on Matrix:
- **Main channel:** [#open-horizon-examples](https://chat.lfx.linuxfoundation.org/#/room/#open-horizon-examples:chat.lfx.linuxfoundation.org)
- Use `#new-edge-service` tag when proposing new services

### GitHub Issues

- Search existing issues before creating a new one
- Use issue templates when available
- Be descriptive and include relevant details

### Maintainers

See [MAINTAINERS.md](MAINTAINERS.md) for the list of project maintainers and their contact information.

## Additional Resources

- [Open Horizon Documentation](https://www.ibm.com/support/knowledgecenter/SSFKVV_4.2/kc_welcome_containers.html)
- [Community Membership Roles](https://wiki.lfedge.org/display/OH/Community+Membership)
- [web-helloworld-python example service](https://github.com/open-horizon-services/web-helloworld-python)

---

Thank you for contributing to Open Horizon Services!
