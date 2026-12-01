# Docker Express practical

## Aim

Run an Express app using a Dockerfile and Docker Compose.

## Files

- `.dockerignore`
- `Dockerfile`
- `compose.yaml`
- `package.json`
- `server.js`

## How to run

```text
docker compose up --build
```

## Output

```text
$ docker compose up -d --build
exit code 0

$ docker compose ps
NAME                             STATUS                    PORTS
docker_express_practical-web-1   Up 12 seconds (healthy)   0.0.0.0:3000->3000/tcp, [::]:3000->3000/tcp

$ curl http://localhost:3000/
{"message":"Hello from Express in Docker","container":"4e7efefaeed1","visits":1}

$ curl http://localhost:3000/health
{"status":"healthy"}

$ docker compose down
 Network docker_express_practical_default Removed
```
