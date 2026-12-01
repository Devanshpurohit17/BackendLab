# Experiment 13A: MongoDB and Mongoose

## Aim

Register and log in users stored in MongoDB. Passwords are hashed with bcrypt.

## Files

- `models/User.js`
- `package.json`
- `server.js`
- `views/home.ejs`
- `views/message.ejs`
- `views/partials/foot.ejs`
- `views/partials/top.ejs`
- `views/users.ejs`

## How to run

```text
# MongoDB must be running
npm install
npm start
# open http://localhost:3000
```

## Screenshots

![home](<screenshots/home.png>)

![users](<screenshots/users.png>)

The interface uses Workbench, the shared design system in `tools/design/` (light and dark themes, mobile layout, reduced motion).

## Output

```text
GET / -> 200 (HTML page)
POST /signup -> 201 (HTML page)
POST /signup -> 409 (HTML page)
POST /signup -> 400 (HTML page)
POST /login -> 200 (HTML page)
POST /login -> 401 (HTML page)
POST /login -> 401 (HTML page)
GET /users -> 200 (HTML page)
```
