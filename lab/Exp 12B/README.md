# Experiment 12B: State management

## Aim

Build a login system and a to-do list using sessions and cookies.

## Files

- `login-app.js`
- `package.json`
- `session.js`
- `todo-app.js`
- `views/auth.ejs`
- `views/dashboard.ejs`
- `views/todo.ejs`

## How to run

```text
npm install
npm run login   # http://localhost:3000/login
# or
npm run todo    # http://localhost:3000
```

## Screenshots

![dashboard](<screenshots/dashboard.png>)

![login](<screenshots/login.png>)

![todo](<screenshots/todo.png>)

The interface uses Workbench, the shared design system in `tools/design/` (light and dark themes, mobile layout, reduced motion).

## Output

```text
GET /dashboard -> 302 Found. Redirecting to /login
POST /register -> 302 Found. Redirecting to /login
POST /register -> 400 (HTML page)
POST /login -> 401 (HTML page)
POST /login -> 401 (HTML page)
POST /login -> 302 Found. Redirecting to /dashboard
GET /dashboard -> 200 (HTML page)
POST /logout -> 302 Found. Redirecting to /login
GET /dashboard -> 302 Found. Redirecting to /login
POST /add -> 302 Found. Redirecting to /
GET / -> 200 (HTML page)
POST /theme -> 302 Found. Redirecting to /
GET / -> 200 (HTML page)
POST /delete/0 -> 302 Found. Redirecting to /
GET / -> 200 (HTML page)
```
