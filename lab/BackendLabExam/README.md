# Lab Exam 01 A: My Notes (re-implementation)

## Aim

Add, view, filter and delete notes using Express, EJS and MongoDB. This is a later re-implementation for practice, not the code submitted in the exam.

## Files

- `package.json`
- `public/style.css`
- `server.js`
- `views/index.ejs`
- `views/new.ejs`

## How to run

```text
# MongoDB must be running
npm install
npm start
# open http://localhost:3000/notes
```

## Screenshots

![new note](<screenshots/new-note.png>)

![notes](<screenshots/notes.png>)

The interface uses Workbench, the shared design system in `tools/design/` (light and dark themes, mobile layout, reduced motion).

## Output

```text
GET /notes -> 200 (HTML page)
POST /notes -> 400 (HTML page)
POST /notes -> 302 Found. Redirecting to /notes
GET /notes?category=Study -> 200 (HTML page)
GET /notes?category=Nope -> 200 (HTML page)
POST /notes/bad/delete -> 400 (HTML page)
POST /notes/6b054ec0d8c41d6abc806376/delete -> 302 Found. Redirecting to /notes
GET /notes -> 200 (HTML page)
```
