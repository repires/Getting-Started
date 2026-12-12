## Contributing to Open Horizon Services

Thank you for contributing! This guide explains how to contribute services, patterns, and fixes to this repository.

### Code of Conduct

Please read the [LF Edge Community Code of Conduct](https://lfedge.org/policies/code-of-conduct/).

### Quickstart

1. **Fork the repository** on GitHub and clone your fork locally.
2. **Create a branch** from `main` for your work:
   ```bash
   git checkout -b feature/<short-description>
   ```
   Avoid `main` or `master` branch names for feature work.
3. **Make your changes** following the guidelines below.
4. **Commit with a clear message**:
   ```bash
   git commit -m "short: descriptive summary"
   ```
   Reference any related issue: `Fixes #123`.
5. **Push and open a PR** against the upstream `main` branch.

### Development Workflow

- **Branch naming**: `feature/<topic>`, `fix/<topic>`, or `docs/<topic>`
- **Commit messages**: Use the [conventional commits](https://www.conventionalcommits.org/) format:
  ```
  <type>(<scope>): <subject>
  <BLANK LINE>
  <body>
  <BLANK LINE>
  <footer>
  ```
  Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
- **Rebase** your branch against `main` before opening a PR to reduce merge conflicts:
  ```bash
  git pull --rebase upstream main
  ```
- **Squash and merge** is preferred for PRs; squash commits into a single logical unit.

### Building and Testing

Each service has its own Makefile with standard targets:

| Target | Description |
|--------|-------------|
| `init` | Create scaffolding/generate code |
| `build` | Build the container image |
| `run` | Run container locally |
| `test` | Run tests (assumes container is running) |
| `push` | Push to a Docker-compliant registry |
| `publish` | Verify and publish the service |

Refer to each service's `Makefile` and the [web-helloworld-python](https://github.com/open-horizon-services/web-helloworld-python) example for target-specific details.

### Contributing a New Microservice

1. **Join the Matrix chat** at `open-horizon-examples` and introduce yourself.
2. **Post a contribution message** tagged `#new-edge-service`:
   ```
   #new-edge-service @tfine:chat.lfx.linuxfoundation.org
     Hello, I would like a new service repo created with the name of {name}.
     The maintainers will be {@maintainer1, @maintainer2, ...}
   ```
3. **Service structure**: Each microservice should have at minimum a `service.json` definition file. See the [web-helloworld-python service](https://github.com/open-horizon-services/web-helloworld-python) for the minimum file set.
4. **Naming convention**: Services that are building-blocks and can be incorporated into various edge solutions should be prepended with `service-` (e.g., `service-mqtt`).
5. **Supported architectures**: x86_64, ppc64le, ARM (32-bit), ARM (64-bit), and macOS. See the README for full details.

### Contributing a Top-Level Service (Deployment Pattern or Policy)

1. Follow the same Matrix chat steps as for microservices.
2. The solution name should be **capitalized** (e.g., `Achatina`).
3. Required files: `service.json` and `pattern.json` for pattern/policy services.
4. Makefile targets include all standard targets plus:
   - `publish-pattern` - publish the pattern using `pattern.json` properties
   - `register-pattern` - register an edge node with the published pattern

### Pull Request Checklist

Before opening a PR, ensure:

- [ ] The PR title follows conventional commits format
- [ ] Related issue is referenced (e.g., `Fixes #17`)
- [ ] New or modified services have a `service.json` definition
- [ ] Linting/grammar checks pass (the Guide has been linted)
- [ ] The Guide is easy to follow and understand for new users
- [ ] Tests pass locally (if applicable)
- [ ] Branch is up-to-date with `main` (rebase if needed)

### Release Process

- Releases are managed by maintainers when a service reaches stability.
- Tag versions using [semantic versioning](https://semver.org/) (e.g., `v1.2.3`).
- Update the support matrix and documentation when adding new architectures or patterns.

### Need Help?

- Open an issue in this repository for questions.
- Visit the [Open Horizon documentation](https://www.ibm.com/support/knowledgecenter/SSFKVV_4.2/kc_welcome_containers.html) for more context.
- Ask on the Matrix `open-horizon-examples` chat room.
