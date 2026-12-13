# Distributed hello world: backend-hello-world + frontend-hello-world (requires backend)
DOCKER_HUB_ID ?= your-dockerhub-id
export HZN_ORG_ID ?= myorg
export SERVICE_VERSION ?= 1.0.0
export DOCKER_HUB_ID
ARCH ?= amd64
export ARCH
CONTAINER_CREDS ?=

.PHONY: build push publish remove test check stop clean run

build:
	docker build -t $(DOCKER_HUB_ID)/backend-hello-world:$(SERVICE_VERSION) backend
	docker build -t $(DOCKER_HUB_ID)/frontend-hello-world:$(SERVICE_VERSION) frontend

push: build
	docker push $(DOCKER_HUB_ID)/backend-hello-world:$(SERVICE_VERSION)
	docker push $(DOCKER_HUB_ID)/frontend-hello-world:$(SERVICE_VERSION)

check:
	@for f in backend/service.json frontend/service.json deployment.policy.json node.policy.json; do python3 -m json.tool $$f > /dev/null || exit 1; done
	@python3 -c 'import json; f = json.load(open("frontend/service.json")); assert f["requiredServices"][0]["serviceName"] == "backend-hello-world", "frontend must require backend via serviceName"'
	@echo JSON-OK

test:
	@bash -ec ' \
	  BACKEND_PORT=18000 python3 backend/backend.py & bp=$$!; \
	  BACKEND_URL=http://localhost:18000 FRONTEND_PORT=18080 python3 frontend/frontend.py & fp=$$!; \
	  trap "kill $$bp $$fp 2>/dev/null" EXIT; \
	  sleep 1; \
	  curl -sf http://localhost:18000/api/hello | grep -q "Hello World from backend"; \
	  curl -sf http://localhost:18080/ | grep -q "Hello World from backend"; \
	  echo TEST-OK'

publish:
	hzn exchange service publish -O $(CONTAINER_CREDS) --json-file=backend/service.json --pull-image
	hzn exchange service publish -O $(CONTAINER_CREDS) --json-file=frontend/service.json --pull-image
	hzn exchange deployment addpolicy -f deployment.policy.json $(HZN_ORG_ID)/policy-frontend-hello-world_$(SERVICE_VERSION)

remove:
	-hzn exchange deployment removepolicy -f $(HZN_ORG_ID)/policy-frontend-hello-world_$(SERVICE_VERSION)
	-hzn exchange service remove -f $(HZN_ORG_ID)/frontend-hello-world_$(SERVICE_VERSION)_$(ARCH)
	-hzn exchange service remove -f $(HZN_ORG_ID)/backend-hello-world_$(SERVICE_VERSION)_$(ARCH)

stop:
	-docker rm -f frontend-hello-world backend-hello-world 2>/dev/null || true
	-docker network rm hw-net 2>/dev/null || true

clean: stop
	-docker rmi -f $(DOCKER_HUB_ID)/backend-hello-world:$(SERVICE_VERSION) $(DOCKER_HUB_ID)/frontend-hello-world:$(SERVICE_VERSION) 2>/dev/null || true

run: build
	-docker network rm hw-net 2>/dev/null || true
	docker network create hw-net
	docker run -d --name backend-hello-world --network hw-net -p 8000:8000 $(DOCKER_HUB_ID)/backend-hello-world:$(SERVICE_VERSION)
	docker run -d --name frontend-hello-world --network hw-net -e BACKEND_URL=http://backend-hello-world:8000 -p 8080:8080 $(DOCKER_HUB_ID)/frontend-hello-world:$(SERVICE_VERSION)
	@echo "frontend: http://localhost:8080/ (make stop to remove)"
