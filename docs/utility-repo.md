# Utility Repository

## Purpose
Utility repositories contain scripts, utilities, and helper tools that support the Open Horizon ecosystem. They are not end-user services but provide shared functionality for other services.

## Typical Structure
- `README.md`: Overview and usage instructions
- `scripts/`: Shell scripts or Python utilities
- `config/`: Configuration files
- `Makefile`: Build and test targets
- `service.json`: Service definition for publishing to the management hub

## Example
This repository type is used for tools like `deploy-helper`, `log-aggregator`, etc.