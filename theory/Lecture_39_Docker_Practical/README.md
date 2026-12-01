# Lecture 39: Docker practical

## Aim

Containerize the same Student API in FastAPI and Express.

## Files

- `express-app/.dockerignore`
- `express-app/Dockerfile`
- `express-app/package.json`
- `express-app/server.js`
- `fastapi-app/.dockerignore`
- `fastapi-app/Dockerfile`
- `fastapi-app/main.py`
- `fastapi-app/requirements.txt`

## How to run

```text
docker build -t student-api-fastapi:1.0 fastapi-app
docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
docker build -t student-api-express:1.0 express-app
docker run -d --name student-express -p 3000:3000 student-api-express:1.0
```

## Output

```text
$ docker build -t student-api-fastapi:1.0 fastapi-app
sha256:c892d9d54edc4e1dda13ba7701c7e9f12c4bf86af48573105269c79f73b8fbe6

$ docker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0
25b2b741fa64

$ docker build -t student-api-express:1.0 express-app
sha256:b6aab435ba9228b713f488b67dc067ed6c758ecfd1aec266bb86513f37143be1

$ docker run -d --name student-express -p 3000:3000 student-api-express:1.0
a5e5f2f0ed06

$ docker ps
NAMES             IMAGE                     STATUS          PORTS
student-express   student-api-express:1.0   Up 4 seconds    0.0.0.0:3000->3000/tcp, [::]:3000->3000/tcp
student-fastapi   student-api-fastapi:1.0   Up 26 seconds   0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp

$ curl http://localhost:8000/health
{"status":"healthy"}

$ curl http://localhost:8000/students
[{"id":1,"name":"Aarav","course":"Backend Development"},{"id":2,"name":"Diya","course":"Backend Development"}]

$ curl http://localhost:3000/health
{"status":"healthy"}

$ curl http://localhost:3000/students
[{"id":1,"name":"Aarav","course":"Backend Development"},{"id":2,"name":"Diya","course":"Backend Development"}]
```

## Test commands

```text
curl http://localhost:8000/health
curl http://localhost:8000/students
curl http://localhost:3000/health
curl http://localhost:3000/students
```

## Common problem and solution

If the API is unreachable, the server may be bound to `127.0.0.1`. Inside a container it must listen on `0.0.0.0`.
