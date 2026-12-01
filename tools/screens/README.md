# Screenshots

`shoot.mjs` opens every interface in headless Microsoft Edge (or Chrome), fills in sample data where needed, and saves the screenshots into each project's `screenshots/` folder. It needs Node.js 22 or later and installs nothing.

## 1. Start the apps on these ports

| App | Command (run inside the folder) | URL |
|---|---|---|
| Static pages and the site | `python -m http.server 8765` in the repository root | http://localhost:8765 |
| Experiment 12 | `PORT=3012 npm start` | http://localhost:3012 |
| Experiment 12B login | `PORT=3021 node login-app.js` | http://localhost:3021 |
| Experiment 12B to-do | `PORT=3022 node todo-app.js` | http://localhost:3022 |
| Experiment 13A | `PORT=3013 npm start` (MongoDB running) | http://localhost:3013 |
| Lab Exam | `PORT=3015 npm start` (MongoDB running) | http://localhost:3015 |
| Experiment 15 | `python manage.py runserver 8015` | http://127.0.0.1:8015 |
| Lecture 3 | `PORT=3031 npm start` | http://localhost:3031 |
| Lecture 8 Express | `PORT=3081 npm start` | http://localhost:3081 |
| Lecture 8 FastAPI | `uvicorn main:app --port 8008` | http://localhost:8008 |

On Windows PowerShell, set the port with `$env:PORT=3012; npm start`. Each URL can also be changed with an environment variable such as `EXP12_URL` (see `shots.mjs`).

## 2. Take the screenshots

```text
node tools/screens/shoot.mjs            # all of them
node tools/screens/shoot.mjs Exp 12     # only files whose path contains "Exp 12"
```

Then run `python tools/site/build.py` so the READMEs and item pages list the new files.
