# Docker basic commands

## Aim

Run containers, map ports, use networks and volumes, then build, save, load and commit an nginx image.

## Files

- `Dockerfile`
- `commands.sh`
- `index.html`
- `output.txt`

## How to run

```text
bash commands.sh | tee output.txt
# Windows: run it in Git Bash with Docker Desktop running
```

## Screenshots

![build save load](<screenshots/build-save-load.png>)

![custom image page](<screenshots/custom-image-page.png>)

The interface uses Workbench, the shared design system in `tools/design/` (light and dark themes, mobile layout, reduced motion).

## Output

```text
## 1. Docker basics

$ docker --version
Docker version 29.9.2, build a82e528

## 2. Image management

$ docker pull -q nginx:alpine
docker.io/library/nginx:alpine

$ docker pull -q alpine:3.20
docker.io/library/alpine:3.20

$ docker images --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}" --filter reference=nginx --filter reference=alpine
REPOSITORY   TAG       SIZE
nginx        alpine    103MB
alpine       3.20      12.2MB

## 3. Container lifecycle

$ docker run --rm alpine:3.20 echo "Hello from a container"
Hello from a container

$ docker run -d --name web -p 8080:80 nginx:alpine
d6f94d08fd29fe7c6834b0a0d8a3eb3633e475ecabf0642a8a96d9c2f61a473c

$ docker ps --filter name=web --format "table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}"
NAMES     IMAGE          STATUS                  PORTS
web       nginx:alpine   Up Less than a second   0.0.0.0:8080->80/tcp, [::]:8080->80/tcp

$ docker stop web
web

$ docker start web
web

## 4. Executing commands inside a container

$ docker exec web nginx -v
nginx version: nginx/1.31.10

$ docker exec web ls /usr/share/nginx/html
50x.html
index.html

## 5. Networking and ports

$ curl -s http://localhost:8080 | grep -o '<title>.*</title>'
<title>Welcome to nginx!</title>

$ docker network create mynet
f6e268e42eb5e5f1ea0da08a22fe3576823f403ee5d16958a3ceb2b55a096ca7

$ docker run --rm --network mynet alpine:3.20 sh -c "echo network ok"
network ok

$ docker network rm mynet
mynet

## 6. Volumes and data persistence

$ docker volume create mydata
mydata

$ docker run --rm -v mydata:/data alpine:3.20 sh -c "echo 'saved in a volume' > /data/note.txt"

$ docker run --rm -v mydata:/data:ro alpine:3.20 cat /data/note.txt
saved in a volume

$ docker volume rm mydata
mydata

## 7. Logs and monitoring

$ docker logs --tail 3 web
2026/12/01 06:41:34 [notice] 1#1: start worker process 44
2026/12/01 06:41:34 [notice] 1#1: start worker process 45
172.17.0.1 - - [01/Dec/2026:06:41:36 +0000] "GET / HTTP/1.1" 200 896 "-" "curl/8.17.0" "-"

$ docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}" web
NAME      CPU %     MEM USAGE / LIMIT
web       0.00%     18.62MiB / 7.604GiB

## 8. Inspect

$ docker inspect -f "{{.Config.Image}} {{.State.Status}} {{json .NetworkSettings.Ports}}" web
nginx:alpine running {"80/tcp":[{"HostIp":"0.0.0.0","HostPort":"8080"},{"HostIp":"::","HostPort":"8080"}]}

## 9. Build my own image (Dockerfile)

$ cat Dockerfile
# A custom nginx image that serves my own page
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
EXPOSE 80

$ docker build -q -t my-custom-nginx:v1 .
sha256:29ca4bdb4f2cb0852c5aea43a45863865c0bfe58d1c87a3608d70a784232687e

$ docker run -d --name custom -p 8081:80 my-custom-nginx:v1
061a245937eb2b193402da69a8344432c16b562320ca5de5720469823f4424dd

$ curl -s http://localhost:8081 | grep -o '<h1>.*</h1>'
<h1>Served from my own image</h1>

## 10. Save the image to a file and load it back

$ docker save -o my-custom-nginx.tar my-custom-nginx:v1

$ ls -lh my-custom-nginx.tar
28M my-custom-nginx.tar

$ docker rm -f custom
custom

$ docker rmi my-custom-nginx:v1
Untagged: my-custom-nginx:v1
Deleted: sha256:29ca4bdb4f2cb0852c5aea43a45863865c0bfe58d1c87a3608d70a784232687e

$ docker load -i my-custom-nginx.tar
Loaded image: my-custom-nginx:v1

$ docker run -d --name custom -p 8081:80 my-custom-nginx:v1
661cb1c53aaab2ae5dfe2c19a04ed5e0d18038b87ef4bfa23b6d903df73e2030

$ curl -s http://localhost:8081 | grep -o '<h1>.*</h1>'
<h1>Served from my own image</h1>

## 11. Keep a change made inside a container (docker commit)

$ docker exec web sh -c "echo '<h1>Changed inside the container</h1>' > /usr/share/nginx/html/index.html"

$ docker commit web my-changed-nginx:v1
sha256:4567af2bf77eea5a44f5095847301b7e84f63abe07b8acb3a8b2e0cd78ec72a3

$ docker run --rm my-changed-nginx:v1 cat /usr/share/nginx/html/index.html
<h1>Changed inside the container</h1>

## 12. Clean up

$ docker rm -f web custom
web
custom

$ docker rmi my-changed-nginx:v1 my-custom-nginx:v1
Untagged: my-changed-nginx:v1
Deleted: sha256:4567af2bf77eea5a44f5095847301b7e84f63abe07b8acb3a8b2e0cd78ec72a3
Untagged: my-custom-nginx:v1
Deleted: sha256:29ca4bdb4f2cb0852c5aea43a45863865c0bfe58d1c87a3608d70a784232687e

Done.
```
