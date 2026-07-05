#!/bin/bash
set -e

container_id=$(docker ps -a -q --filter name=my-flask-app)
if [ -n "$container_id" ]; then
    echo "Stopping existing container..."
    docker stop $container_id
    docker rm $container_id
fi
