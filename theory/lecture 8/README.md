# Lecture 8: Server-side rendering

## Aim

Render pages with EJS and Jinja2 and serve static files.

## Files

- `express-ejs/package.json`
- `express-ejs/public/style.css`
- `express-ejs/server.js`
- `express-ejs/views/about.ejs`
- `express-ejs/views/students.ejs`
- `fastapi-jinja/main.py`
- `fastapi-jinja/requirements.txt`
- `fastapi-jinja/static/images/server.svg`
- `fastapi-jinja/templates/index.html`

## How to run

```text
cd express-ejs
npm install
npm start   # http://localhost:3000
# FastAPI
cd fastapi-jinja
pip install -r requirements.txt
uvicorn main:app --reload   # http://127.0.0.1:8000
```

## Screenshots

![students](<express-ejs/screenshots/students.png>)

![time](<fastapi-jinja/screenshots/time.png>)

The interface uses Workbench, the shared design system in `tools/design/` (light and dark themes, mobile layout, reduced motion).

## Output

```text
GET / -> 200 (HTML page)
GET /about -> 200 (HTML page)
GET /style.css -> 200 (HTML page)
GET / -> 200 (HTML page)
GET /static/images/server.svg -> 200 (HTML page)
```
