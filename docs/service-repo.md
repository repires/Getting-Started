# Service Repository

## Purpose
Service repositories contain Open Horizon microservices that can be built as containers and published to an Open Horizon management hub. Each service runs on an edge device or cluster and exposes functionality to other services or edge workloads.

## Typical Structure
- `README.md`: Overview and usage instructions
- `service.json`: Service definition for publishing to the management hub
- `Dockerfile`: Container image definition
- `Makefile`: Build, run, test, push, and publish targets
- `src/`: Service source code
- `tests/`: Service tests

## Example
This repository type is used for services like `web-helloworld-python`, `hello-world`, etc.