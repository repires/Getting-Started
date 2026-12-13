# Hello World Distributed App (Frontend)

Serves the web UI and calls the greeting service backend to compose the greeting.

## Overview

This service provides a web page at `http://<edge-node-ip>:8081` with a form to enter a name. On submit, it calls the greeting backend service and displays the composed greeting. The backend URL comes from the `GREETING_URL` environment variable, injected by the Horizon agent when the frontend depends on the greeting service via `requiredServices`.

For local runs, `GREETING_URL` defaults to `http://localhost:8082`.

## Prerequisites

- Docker (for containerized deployment)
- Open Horizon edge node agent installed and registered with a Management Hub
- The greeting backend service running (see `../backend/`)

## Local Development

### Build the container

```bash
make build
```

### Run locally

```bash
# Start the backend first
cd ../backend && make run

# Then start the frontend
cd ../frontend && make run
```

The UI will be available at `http://localhost:8081`

### Stop the running container

```bash
make stop
```

## Makefile Targets

| Target | Description |
|--------|-------------|
| `init` | Mostly used for operator services to create scaffolding |
| `build` | Build the Docker container |
| `dev` | Open a shell in the container for development |
| `run` | Run the container locally |
| `stop` | Stop and remove the container |
| `test` | Run tests (assumes container is running) |
| `push` | Push the container image to a Docker registry |
| `publish` | Verify and publish the service to Horizon |
| `clean` | Stop and remove the container image |
| `distclean` | Remove all containers and images, prune Docker resources |

## Publishing to Horizon

After building the image, publish the service to your Horizon Management Hub:

```bash
make publish
```

This uses the `service.json` file to register the service with the exchange. The frontend declares a dependency on the `greeting` service via `requiredServices`; the Horizon agent injects `GREETING_URL` pointing at the deployed backend.

## Service Definition

The `service.json` file defines the service properties including:
- Service name and version
- Architecture and resource requirements
- Port mappings for the web UI
- Docker image information
- Required services (the greeting backend)

## License

MIT
