---
id: lesson.web_javascript.part4
topic: web.javascript
part: 4
title: "The page, events and talking to a server"
est_minutes: 40
sources:
  - https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction
  - https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules
---

## Learn
Parts 1–3 were plain JavaScript that could run anywhere. This part is what makes it a *web* language:
changing the page, reacting to the user, and fetching data from a server without reloading.

### The DOM: the page as objects
When the browser loads HTML, it builds the **DOM** (Document Object Model): a tree of objects, one per
element, that JavaScript can read and change. The global `document` is the root.
```javascript
const button = document.querySelector('#refresh');   // first element matching a CSS selector
const status = document.querySelector('.status');
status.textContent = 'Loading…';                     // change its text
button.disabled = true;                              // change a property
```
`querySelector` uses the same selectors as CSS (`#id`, `.class`, `button`), and returns `null` when
nothing matches.

**`textContent` vs `innerHTML`:** `textContent` puts in plain text. `innerHTML` parses the string as HTML,
so if that string came from a user or a feed, an attacker's `script` or `img onerror=` tag can run. That is
**cross-site scripting (XSS)**. Use `textContent` for anything you didn't write yourself. (React, which
Kindling uses, escapes text for you, and Kindling's strict Content-Security-Policy header blocks inline
scripts as a second lock.)

### Events
The browser fires **events** when things happen: a click, a key press, a form submit. You attach a
function (a *listener* or *handler*) to run when one fires:
```javascript
button.addEventListener('click', () => {
  status.textContent = 'Clicked!';
});
```
You pass the function *itself*; the browser calls it later, every time the event happens. A function
handed over to be called later is called a **callback**.

### Asynchronous code: promises, `async` and `await`
Asking a server for data takes time (milliseconds to seconds). JavaScript doesn't freeze the page while
it waits. A slow operation returns a **promise**: an IOU for a value that will arrive later (or fail).

`async`/`await` lets you write code that waits for promises as if it were step-by-step:
```javascript
async function loadHealth() {
  const response = await fetch('/api/health');   // pause here until the server answers
  const data = await response.json();            // pause again while the body is read and parsed
  return data;                                   // an async function always returns a promise
}
```
`await` only works inside an `async` function (or at the top level of a module). While one function
is paused at `await`, the browser keeps handling clicks and drawing the page.

The same "later" rule applies to timers: `setTimeout(callback, 0)` doesn't run the callback right away.
It is queued until the code that is running now has finished, even with a 0 ms delay.

**Analogy (kitchen):** a promise is a ticket on the rail. The cook fires the steak (starts the request),
then works other tickets instead of staring at the grill. `await` is "when the steak's ready, plate it."
The kitchen never stops.

### Errors: `throw`, `try`, `catch`
`throw new Error('message')` stops the current function and hands an error up to whoever called it.
`try { ... } catch (err) { ... }` catches it so you can recover:
```javascript
try {
  const data = await loadHealth();
  status.textContent = `Backend says: ${data.status}`;
} catch (err) {
  status.textContent = 'Backend not reachable';
}
```
A gotcha: `fetch` only throws when the network fails (server down, no route). A **404 or 500 still
"succeeds"**, so you must check `response.ok` (true for status 200–299) yourself.

### Modules: `import` and `export`
Each file is a **module**. `export` makes a function or value available; `import` pulls it into another
file: `import { getJson } from './client';`. That's how Kindling splits its code into small files like
`src/lib/news.ts` and `src/api/client.ts`.

## Example: Kindling's fetch wrapper
Every screen in Kindling gets its data through one helper in `frontend/src/api/client.ts`. Here it is
with the type notes removed (the TypeScript topic covers `<T>` and `as T`):
```javascript
export class ApiError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

export async function getJson(path) {
  const response = await fetch(`/api${path}`, { headers: { Accept: 'application/json' } });
  if (!response.ok) {
    throw new ApiError(response.status, `Request failed (${response.status})`);
  }
  if (response.status === 204) return undefined; // "done, nothing to send back"
  return await response.json();
}
```
Step by step, for `getJson('/news/sources')`:
1. A template literal builds `/api/news/sources`; the `Accept` header asks for JSON.
2. `await fetch(...)` waits for the reply without freezing the page.
3. If the status isn't 2xx, it throws an `ApiError` that remembers the status, so a screen can show
   "not found" differently from "server broke". Without this check a 500 would sail through.
4. Status 204 (No Content) has no body to parse, so it returns `undefined` early.
5. Otherwise `response.json()` parses the JSON body into objects and arrays (part 3).

`ApiError extends Error` makes a *class*: a template for objects. `extends` means "an `Error`, plus a
`status` field", so it still works with `try`/`catch`.

## Practice
1. Which is safe for showing a news headline from an outside feed: `el.textContent = title` or `el.innerHTML = title`? Why?
2. What does `document.querySelector('#nope')` return if no element has that id?
3. The server answers 404. Does `await fetch(url)` throw?
4. What does an `async` function always return?
5. In `button.addEventListener('click', save)`, why is it `save` and not `save()`?
6. What runs in what order? `console.log('A'); setTimeout(() => console.log('B'), 0); console.log('C');`

*Answers:* `textContent`, because `innerHTML` would run any HTML or script hidden in the title (XSS) · `null` · no: it resolves with `response.ok === false`, so you check `ok` yourself · a promise · `save()` would call it immediately and pass its result; `save` hands over the function for the browser to call on each click · A, C, B (the timer's callback waits until the current code finishes)

## Apply it
Build a one-file page with a button that checks Kindling's backend.
1. Start the app with `make serve` in `~/Projects/kindling` and open http://127.0.0.1:8000.
2. Press F12, open the **Console**, and type
   `const r = await fetch('/api/health'); r.status` then `await r.json()`. You should see 200 and
   `{ status: "ok" }`. Try `await fetch('/api/nope')` and look at `ok` and `status`.
3. In the console, change the page: `document.querySelector('h1').textContent = 'Hello from JS'`.
   Reload to see it was only your browser's copy.
4. Stretch: write a `check()` async function in the console that fetches `/api/health`, checks
   `response.ok`, and logs either the status or `'Backend not reachable'` from a `catch`. Stop the
   server (Ctrl+C) and run it again to see the `catch` path.

## Bridges
`fetch` is the browser side of everything in web.http_apis (methods, status codes, headers). XSS through
`innerHTML` is a top web vulnerability in sec.appsec_owasp, and Content-Security-Policy is one of the
headers you'd check in a security review. Next, web.typescript adds types to this same code, and
web.react builds whole screens from it.

## Summary
- The DOM is the page as a tree of objects; `querySelector` finds elements, `textContent` changes text safely.
- `innerHTML` with untrusted text is an XSS hole: use `textContent`.
- `addEventListener` runs a callback each time an event fires.
- `fetch` returns a promise; `async`/`await` waits without freezing the page; check `response.ok` because 404/500 don't throw.
- `throw`/`try`/`catch` handle errors; `import`/`export` split code into modules.
