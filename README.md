# Backend Development (CSFS3008P)

Devansh Purohit, SAP ID 590017030

**Website:** https://devanshpurohit17.github.io/BackendLab/

![The website on a desktop](<assets/screenshots/site.png>)


## Lab experiments

| Work | Aim |
|---|---|
| [Experiment 1: HTML5 elements](<lab/Exp 1>) | Build pages with HTML5 elements, plus five practice tasks: blog, form, table, gallery and interactive elements. |
| [Experiment 5: JavaScript arrays, objects and functions](<lab/Experiment 5>) | Use arrays, objects and functions, and build a small library manager. |
| [Experiment 7: ES6 and DOM](<lab/Experiment07_DOM>) | Use ES6 features and change a page through the DOM. |
| [Experiment 8: Event handling](<lab/Experiment08>) | Build a to-do list using events, delegation and bubbling. |
| [Experiment 12: Node, Express and EJS](<lab/Exp 12>) | Create routes, a calculator API, student management, and EJS pages and forms. |
| [Experiment 12B: State management](<lab/Exp 12B>) | Build a login system and a to-do list using sessions and cookies. |
| [Experiment 13A: MongoDB and Mongoose](<lab/Experiment13A>) | Register and log in users stored in MongoDB. Passwords are hashed with bcrypt. |
| [Experiment 15: Django Task Tracker](<lab/Experiment15_Django_Todo_App>) | Build a Django to-do app with templates, static files and admin. |
| [Lab Exam 01 A: My Notes (re-implementation)](<lab/BackendLabExam>) | Add, view, filter and delete notes using Express, EJS and MongoDB. This is a later re-implementation for practice, not the code submitted in the exam. |

## Theory lectures

| Work | Aim |
|---|---|
| [Lecture 3: Express and Flask servers](<theory/lecture 3>) | Create first servers in Express and Flask. |
| [Lecture 4: HTTP requests](<theory/lecture 4>) | Send requests with curl and fetch to the lecture 3 server. |
| [Lecture 5: REST API with FastAPI](<theory/lecture 5>) | Create a course CRUD API with a department filter. |
| [Lecture 6: Sessions, cookies and query strings](<theory/lecture 6>) | Compare three ways to keep state. |
| [Lecture 7: Web storage and JSON](<theory/lecture 7>) | Save objects in localStorage and sessionStorage. |
| [Lecture 8: Server-side rendering](<theory/lecture 8>) | Render pages with EJS and Jinja2 and serve static files. |
| [Lecture 13: SQL and MongoDB](<theory/lecture 13>) | Do the same student queries in PostgreSQL and MongoDB. |
| [Lecture 14: Schema design and normalization](<theory/lecture 14>) | Design a library schema and normalize an order table to 3NF. See er-diagram.md. |
| [Lecture 15: Data modeling](<theory/Lecture15>) | Create SQLAlchemy and Mongoose models with validation. See ecommerce-model.md. |
| [Lecture 19: Implementing REST APIs](<theory/Lecture19_RESTful_APIs>) | Build a student API with filters, pagination, enrollments and error handling. |
| [Lecture 26: Django framework](<theory/Lecture26_Django_Framework>) | Create a Django project that returns JSON. |
| [Lecture 29: Django testing and debugging](<theory/Lecture29_Django_Testing_Debugging>) | Test views, a model and a mocked external service. |
| [Lecture 37: Deployment environments](<theory/Lecture_37_Deployment_Environments>) | Read settings and secrets from environment variables. |
| [Lecture 39: Docker practical](<theory/Lecture_39_Docker_Practical>) | Containerize the same Student API in FastAPI and Express. |
| [Docker Express practical](<theory/Docker_Express_Practical>) | Run an Express app using a Dockerfile and Docker Compose. |
| [Docker basic commands](<theory/Docker_Basic_Commands>) | Run containers, map ports, use networks and volumes, then build, save, load and commit an nginx image. |

## Assignments

| Work | Aim |
|---|---|
| [Assignment 1: Notes App](<theory/Assignment/NotesApp>) | Create, edit, delete and search notes saved in localStorage. |
| [Assignment 2: PostgreSQL JSONB](<theory/Assignment/Assignment2>) | Use JSONB in PostgreSQL and compare with MongoDB. |

## PBL Assignment

[PBL Assignment: Student Management API, from Docker to CI/CD](https://github.com/Devanshpurohit17/Backend-PBL) is in its own repository, because the course asks for a new repository to test GitHub Actions.

## Interface design

Every page uses **Workbench**, one design system written for this repository: a charcoal-navy dark theme and a light theme, mint, amber and coral accents, a system font with a monospace font for code, cards, forms, tables, badges and short transitions. It follows the system light/dark setting, has a theme switch, works on phones, and turns motion off when the system asks for reduced motion.

- `tools/design/workbench.css` and `workbench.js` are the source. `python tools/design/sync.py` copies them into each project, so each project still runs on its own.
- Express apps without a static folder get `views/partials/workbench.ejs`, so their server code did not change.
- Only HTML, CSS, client-side JavaScript and templates were changed. Routes, APIs, databases, sessions and Docker files are unchanged.

## Rebuilding the site and screenshots

```text
python tools/site/build.py      # index.html, items/*.html and every README
node tools/screens/shoot.mjs    # screenshots (start the apps first, see tools/screens/README.md)
```

## AI use disclosure

The code and written answers in this repository were generated with the help of an AI tool, as disclosed under the course AI policy.
