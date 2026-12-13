# Greeting Service (Backend)

Returns JSON greetings. The backend half of the hello-world distributed application.

## Overview

This service provides an HTTP API at `http://<edge-node-ip>:8080/greet?name=<name>` returning `{"message": "Hello, <name>!"}`. It also exposes `/health` for health checks.

## Prerequisites

- Docker (for containerized deployment)
- Open Horizon edge node agent installed and registered with a Management Hub

## Local Development

### Build the container

```bash
make build
```

### Run locally

```bash
make run
```

The API will be available at `http://localhost:8080`

### Test

```bash
make test
curl "http://localhost:8080/greet?name=World"
```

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

This uses the `service.json` file to register the service with the exchange.

## Service Definition

The `service.json` file defines the service properties including:
- Service name and version
- Architecture and resource requirements
- Port mappings for the API
- Docker image information

## License

MIT
