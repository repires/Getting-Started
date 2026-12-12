DOCKER_HUB_ID ?= ibmosquito

export HZN_ORG_ID ?= myorg
export SERVICE_NAME ?= service-hello-world
export SERVICE_VERSION ?= 1.0.0
export SERVICE_CONTAINER := $(DOCKER_HUB_ID)/$(SERVICE_NAME):$(SERVICE_VERSION)
ARCH ?= amd64

.PHONY: default build run stop clean

default: build run

build:
	docker build -t $(SERVICE_CONTAINER) .

run: stop
	docker run -d --name $(SERVICE_NAME) -p 8000:8000 $(SERVICE_CONTAINER)

stop:
	-docker stop $(SERVICE_NAME) 2>/dev/null || true
	-docker rm $(SERVICE_NAME) 2>/dev/null || true

clean: stop
	-docker rmi $(SERVICE_CONTAINER) 2>/dev/null || true