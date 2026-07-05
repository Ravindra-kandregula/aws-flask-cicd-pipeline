#!/bin/bash
set -e

docker pull ravindrakandregula/flask-app:latest
docker run -d -p 80:5000 --name my-flask-app ravindrakandregula/flask-app:latest
