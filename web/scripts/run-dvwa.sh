
#!/bin/bash

set -euo pipefail

CONTAINER_NAME="anhdung"
IMAGE="vulnerables/web-dvwa"
HOST_PORT="60"

echo "========== DVWA LAB =========="

# Check Docker
if ! command -v docker >/dev/null 2>&1; then
    echo "Docker is not installed!"
    exit 1
fi

# Check Docker service
if ! docker info >/dev/null 2>&1; then
    echo "Docker service is not running!"
    exit 1
fi

# Check existing container
if docker container inspect "$CONTAINER_NAME" >/dev/null 2>&1; then

    echo "Container already exists."

    STATUS=$(docker inspect -f '{{.State.Running}}' "$CONTAINER_NAME")

    if [ "$STATUS" != "true" ]; then
        docker start "$CONTAINER_NAME"
    fi

else

    echo "Pulling DVWA image..."
    docker pull "$IMAGE"

    echo "Starting DVWA..."

    docker run -d \
        --name "$CONTAINER_NAME" \
        --restart unless-stopped \
        -p "$HOST_PORT:80" \
        "$IMAGE"

fi

echo "========== RESULT =========="

docker ps --filter "name=$CONTAINER_NAME"

echo "DVWA is ready!"
echo "Access: http://IP_UBUNTU:60"
