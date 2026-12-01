// The screenshots to take. Each entry: file (from the repo root), url, optional steps
// (JavaScript run in the page, one navigation per step at most), size and theme.
// Base URLs can be changed with environment variables if you run the apps on other ports.
const env = (k, d) => process.env[k] || d;
const STATIC = env("STATIC_URL", "http://localhost:8765");
const EXP12 = env("EXP12_URL", "http://localhost:3012");
const LOGIN = env("LOGIN_URL", "http://localhost:3021");
const TODO = env("TODO_URL", "http://localhost:3022");
const EXP13 = env("EXP13_URL", "http://localhost:3013");
const NOTES = env("NOTES_URL", "http://localhost:3015");
const DJ = env("DJANGO_URL", "http://127.0.0.1:8015");
const L3 = env("L3_URL", "http://localhost:3031");
const L8 = env("L8_URL", "http://localhost:3081");
const FJ = env("FASTAPI_URL", "http://localhost:8008");

const fill = (sel, obj) => `const f=document.querySelector(${JSON.stringify(sel)});${Object.entries(obj).map(([k, v]) => `f.elements[${JSON.stringify(k)}].value=${JSON.stringify(v)};`).join("")}f.requestSubmit();`;
const MOBILE = [390, 844];

export default [
  { file: "lab/Exp 1/screenshots/elements.png", url: `${STATIC}/lab/Exp%201/index.html` },
  { file: "lab/Exp 1/screenshots/registration.png", url: `${STATIC}/lab/Exp%201/task2-registration.html`,
    steps: [`${fill("#form", { name: "Devansh", email: "devansh@example.com", phone: "9876543210", age: "20", event: "Backend Workshop" })} window.scrollTo(0, document.body.scrollHeight);`] },
  { file: "lab/Experiment 5/screenshots/console.png", url: `${STATIC}/lab/Experiment%205/index.html` },
  { file: "lab/Experiment07_DOM/screenshots/playground.png", url: `${STATIC}/lab/Experiment07_DOM/index.html`,
    steps: [`["add","add","add","color","traverse"].forEach((id) => document.getElementById(id).click());`] },
  { file: "lab/Experiment08/screenshots/dashboard.png", url: `${STATIC}/lab/Experiment08/index.html`,
    steps: [`const i=document.getElementById("taskInput"),f=document.getElementById("form");for (const t of ["Revise event delegation","Practise keyboard events","Submit lab record"]) { i.value=t; f.requestSubmit(); } document.querySelector("#taskList li span").click(); document.getElementById("inner").click();`] },
  { file: "lab/Experiment08/screenshots/mobile.png", url: `${STATIC}/lab/Experiment08/index.html`, size: MOBILE, theme: "light",
    steps: [`const i=document.getElementById("taskInput"),f=document.getElementById("form");for (const t of ["Revise event delegation","Submit lab record"]) { i.value=t; f.requestSubmit(); }`] },
  { file: "theory/Assignment/NotesApp/screenshots/workspace.png", url: `${STATIC}/theory/Assignment/NotesApp/index.html`,
    steps: [
      `localStorage.removeItem("notes"); localStorage.setItem("theme","dark"); location.reload();`,
      `const t=document.getElementById("text"),f=document.getElementById("form");for (const v of ["Lab record: finish Exp 13A output screenshots","Viva: sessions vs cookies, bcrypt, event delegation","Buy A4 sheets","Assignment 2: check the GIN index answer"]) { t.value=v; f.requestSubmit(); } [...document.querySelectorAll("#list li")][2].querySelector("button").click();`,
    ] },
  { file: "theory/lecture 7/screenshots/storage.png", url: `${STATIC}/theory/lecture%207/index.html`,
    steps: [`document.getElementById("name").value="Devansh"; document.getElementById("saveLocal").click(); document.getElementById("saveSession").click();`] },
  { file: "lab/Exp 12/screenshots/routes.png", url: `${EXP12}/` },
  { file: "lab/Exp 12/screenshots/timetable.png", url: `${EXP12}/timetable` },
  { file: "lab/Exp 12/screenshots/result.png", url: `${EXP12}/register`,
    steps: [fill("form", { name: "Devansh Purohit", email: "devansh@example.com", course: "B.Tech CSE", semester: "5" })] },
  { file: "lab/Exp 12B/screenshots/login.png", url: `${LOGIN}/login` },
  { file: "lab/Exp 12B/screenshots/dashboard.png", url: `${LOGIN}/register`,
    // register (this fails harmlessly if the user already exists), then log in
    steps: [fill("form", { username: "devansh", password: "demo-pass-1" }), `if (location.pathname !== "/login") location.href = "/login";`, fill("form", { username: "devansh", password: "demo-pass-1" })] },
  { file: "lab/Exp 12B/screenshots/todo.png", url: `${TODO}/`,
    steps: [fill("form[action='/add']", { todoItem: "Revise express-session" }), fill("form[action='/add']", { todoItem: "Test the theme cookie" }), fill("form[action='/add']", { todoItem: "Prepare viva answers" })] },
  { file: "lab/Experiment13A/screenshots/home.png", url: `${EXP13}/` },
  { file: "lab/Experiment13A/screenshots/users.png", url: `${EXP13}/users` },
  { file: "lab/BackendLabExam/screenshots/notes.png", url: `${NOTES}/notes` },
  { file: "lab/BackendLabExam/screenshots/new-note.png", url: `${NOTES}/notes/new` },
  { file: "lab/Experiment15_Django_Todo_App/screenshots/home.png", url: `${DJ}/` },
  { file: "lab/Experiment15_Django_Todo_App/screenshots/add-task.png", url: `${DJ}/add/`,
    steps: [`const t=document.getElementById("title"); t.value="Write the Experiment 15 report"; t.dispatchEvent(new Event("input"));`] },
  { file: "theory/lecture 3/express-demo/screenshots/page.png", url: `${L3}/page` },
  { file: "theory/lecture 8/express-ejs/screenshots/students.png", url: `${L8}/` },
  { file: "theory/lecture 8/fastapi-jinja/screenshots/time.png", url: `${FJ}/` },
  { file: "assets/screenshots/site.png", url: `${STATIC}/` },
  // the Notes app shot saves theme=dark on the same origin, so clear it for the light shot
  { file: "assets/screenshots/site-mobile.png", url: `${STATIC}/`, size: MOBILE, theme: "light", steps: [`localStorage.removeItem("theme"); location.reload();`] },
];
