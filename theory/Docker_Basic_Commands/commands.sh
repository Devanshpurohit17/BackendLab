#!/usr/bin/env bash
# Docker basic commands hands-on (Unit 4, Docker Handson sheets 1 to 4).
# Run in this folder:  bash commands.sh | tee output.txt
# Every command is printed before it runs, so output.txt reads like a terminal session.
set -u
export MSYS_NO_PATHCONV=1   # Git Bash on Windows: do not rewrite container paths like /usr/share
# print the command with quotes where needed, then run it
run() {
  local line="" a
  for a in "$@"; do
    if [[ "$a" =~ ^[A-Za-z0-9_./:=@%+,-]+$ ]]; then line+="$a "; else line+="\"$a\" "; fi
  done
  echo; echo "\$ ${line% }"; "$@" 2>&1
}

echo "## 1. Docker basics"
run docker --version

echo; echo "## 2. Image management"
run docker pull -q nginx:alpine
run docker pull -q alpine:3.20
run docker images --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}" --filter "reference=nginx" --filter "reference=alpine"

echo; echo "## 3. Container lifecycle"
run docker run --rm alpine:3.20 echo "Hello from a container"
run docker run -d --name web -p 8080:80 nginx:alpine
run docker ps --filter "name=web" --format "table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}"
run docker stop web
run docker start web

echo; echo "## 4. Executing commands inside a container"
run docker exec web nginx -v
run docker exec web ls /usr/share/nginx/html

echo; echo "## 5. Networking and ports"
sleep 1
echo; echo "\$ curl -s http://localhost:8080 | grep -o '<title>.*</title>'"
curl -s http://localhost:8080 | grep -o '<title>.*</title>'
run docker network create mynet
run docker run --rm --network mynet alpine:3.20 sh -c "echo network ok"
run docker network rm mynet

echo; echo "## 6. Volumes and data persistence"
run docker volume create mydata
run docker run --rm -v mydata:/data alpine:3.20 sh -c "echo 'saved in a volume' > /data/note.txt"
run docker run --rm -v mydata:/data:ro alpine:3.20 cat /data/note.txt
run docker volume rm mydata

echo; echo "## 7. Logs and monitoring"
run docker logs --tail 3 web
run docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}" web

echo; echo "## 8. Inspect"
run docker inspect -f "{{.Config.Image}} {{.State.Status}} {{json .NetworkSettings.Ports}}" web

echo; echo "## 9. Build my own image (Dockerfile)"
run cat Dockerfile
run docker build -q -t my-custom-nginx:v1 .
run docker run -d --name custom -p 8081:80 my-custom-nginx:v1
sleep 1
echo; echo "\$ curl -s http://localhost:8081 | grep -o '<h1>.*</h1>'"
curl -s http://localhost:8081 | grep -o '<h1>.*</h1>'

echo; echo "## 10. Save the image to a file and load it back"
run docker save -o my-custom-nginx.tar my-custom-nginx:v1
echo; echo "\$ ls -lh my-custom-nginx.tar"; ls -lh my-custom-nginx.tar | awk '{print $5, $NF}'
run docker rm -f custom
run docker rmi my-custom-nginx:v1
run docker load -i my-custom-nginx.tar
run docker run -d --name custom -p 8081:80 my-custom-nginx:v1
sleep 1
echo; echo "\$ curl -s http://localhost:8081 | grep -o '<h1>.*</h1>'"
curl -s http://localhost:8081 | grep -o '<h1>.*</h1>'

echo; echo "## 11. Keep a change made inside a container (docker commit)"
run docker exec web sh -c "echo '<h1>Changed inside the container</h1>' > /usr/share/nginx/html/index.html"
run docker commit web my-changed-nginx:v1
run docker run --rm my-changed-nginx:v1 cat /usr/share/nginx/html/index.html

echo; echo "## 12. Clean up"
run docker rm -f web custom
run docker rmi my-changed-nginx:v1 my-custom-nginx:v1
rm -f my-custom-nginx.tar
echo; echo "Done."
