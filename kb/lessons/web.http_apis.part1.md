---
id: lesson.web_http_apis.part1
topic: web.http_apis
part: 1
title: "HTTP and REST APIs: requests, responses, status codes and JSON"
est_minutes: 40
sources:
  - https://www.rfc-editor.org/rfc/rfc9110.html
  - https://www.rfc-editor.org/rfc/rfc8259.html
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS
---

## Learn
**HTTP** (HyperText Transfer Protocol) is the conversation between a **client** (a browser, `curl`, an app)
and a **server**. You know from A+ that it runs on TCP port 80, and HTTPS (HTTP inside TLS encryption) on 443.
This lesson is about what's *inside* the conversation. The current definition of HTTP's meaning is RFC 9110.

### A request and a response
Every exchange is one **request** and one **response**, both plain structured text (in HTTP/1.1):

```http
POST /api/courses/course.assimil_spanish_en/lessons HTTP/1.1
Host: 127.0.0.1:8000
Content-Type: application/json
Accept: application/json

{"lesson": 12, "wave": "passive"}
```

```http
HTTP/1.1 201 Created
content-type: application/json
x-content-type-options: nosniff

{"id": "course.assimil_spanish_en", ...}
```

- **Method** (`POST`): what you want done.
- **Path** (`/api/courses/...`): which thing (the **resource**).
- **Headers**: `Name: value` lines of metadata, such as the body's format (`Content-Type`) or the format you
  want back (`Accept`).
- **Body**: the data, if any, after a blank line.
- **Status code** (`201 Created`): how it went.

**Analogy (banking):** a request is a transaction slip: the type (deposit, withdrawal), the account number
(path), notes in the margin (headers) and the amount (body). The response is the receipt with a result code.

### Methods
| Method | Meaning | Safe? | Idempotent? |
| --- | --- | --- | --- |
| `GET` | Read a resource | Yes | Yes |
| `POST` | Create something or trigger an action | No | No |
| `PUT` | Replace a resource with this version | No | Yes |
| `PATCH` | Change part of a resource | No | Not guaranteed |
| `DELETE` | Remove a resource | No | Yes |

**Safe** means it shouldn't change anything on the server (reading only). **Idempotent** means sending it
twice has the same effect as sending it once: `PUT` "set my weekly hours to 8" twice still leaves 8, but
`POST` "add a payment" twice may make two payments. That's why a browser warns before re-sending a form.

### Status codes
The first digit gives the class:

| Class | Meaning | Common codes |
| --- | --- | --- |
| 1xx | Informational, keep going | rare in daily work |
| 2xx | Success | `200 OK`, `201 Created`, `204 No Content` |
| 3xx | Redirection, look elsewhere | `301`, `302`, `304 Not Modified` |
| 4xx | **Client** error: the request was wrong | `400 Bad Request`, `401 Unauthorized` (not logged in), `403 Forbidden` (logged in or not, not allowed), `404 Not Found`, `409 Conflict`, `413 Content Too Large`, `415 Unsupported Media Type`, `422 Unprocessable Content` |
| 5xx | **Server** error: the server failed | `500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable` |

Troubleshooting rule: **4xx, look at what you sent; 5xx, look at the server's logs.**

### REST and JSON
An **API** (application programming interface) is a way for programs to talk to each other. A **REST**-style
web API uses HTTP the way it was designed: nouns in the path, verbs as methods.

| Request | Means |
| --- | --- |
| `GET /api/topics` | List the topics |
| `GET /api/topics/net.subnetting` | Get one topic |
| `PUT /api/progress/net.subnetting` | Set my progress on that topic |
| `DELETE /api/courses/{id}/lessons/{wave}/{lesson}` | Untick one lesson |

The bodies are usually **JSON** (JavaScript Object Notation, RFC 8259): objects in `{}` with `"key": value`
pairs, arrays in `[]`, plus strings, numbers, `true`, `false` and `null`.

```json
{"id": "net.subnetting", "title": "Subnetting and CIDR", "prereqs": ["net.osi_tcpip"], "retired": false}
```

### HTTP is stateless
Each request stands alone: the server doesn't remember the previous one. Anything that must carry over (who
you are, your session) travels in every request, usually as a **cookie** or an `Authorization` header. Kindling
has no login because it only listens on 127.0.0.1 for one user.

## Example: Kindling's own API
Kindling is a **React front end** (in the browser) talking to a **FastAPI back end** (Python) over HTTP. Start
the app (`make serve`) and try, from another terminal:

```bash
curl -i http://127.0.0.1:8000/api/health
```

`-i` shows the status line and headers. You get `200 OK`, a JSON body `{"status":"ok"}` (that route is in
`backend/app/main.py`), and security headers that `backend/app/security.py` adds to *every* response, such as
`Content-Security-Policy` (which sources the browser may load scripts from) and `X-Frame-Options: DENY`.

Now see the status codes Kindling chose:
- `backend/app/api/kb.py`: `GET /api/topics/{topic_id}` returns the topic, or `404 Not Found` with
  `{"detail": "Topic not found"}`.
- `backend/app/api/courses.py`: ticking a course lesson is `POST /api/courses/{id}/lessons` with
  `status_code=201` (Created); unticking is `DELETE` on the lesson's own path; showing or hiding a course on
  Today is a `PUT` (set to on or off, idempotent).
- A body that fails validation (wrong type, unknown field) gets `422` with a list of errors.
- `backend/app/security.py` refuses writes that aren't JSON with `415`, writes from another website's
  **Origin** header with `403`, and oversized bodies with `413`.

Why the JSON-only rule? A malicious web page you visit can make your browser send a form to
`http://127.0.0.1:8000`. That's **cross-site request forgery** (CSRF). A plain HTML form can't send
`Content-Type: application/json`, and a script on another site that tries must first ask permission through
**CORS** (cross-origin resource sharing) with a "preflight" request, which Kindling never grants. The
browser-side helper, `frontend/src/api/client.ts`, therefore always sets `Content-Type: application/json` and
checks `response.ok` (true for any 2xx) before reading the body, turning anything else into an `ApiError`.

## Practice
1. Which method fits "set my weekly study budget to 10 hours": `POST` or `PUT`? Why?
2. You get `404` from `/api/topic/net.wireless`. Look at the client or the server first?
3. You get `500`. Where do you look?
4. What does `201` mean, and when does Kindling send it?
5. A script on another site POSTs `Content-Type: text/plain` to Kindling. What status comes back?
6. Is this valid JSON: `{name: 'Kindling', parts: 3}`? If not, fix it.

*Answers:* 1. `PUT`: it sets a value, and repeating it changes nothing (idempotent) · 2. the client: it's a 4xx, and the path is wrong (Kindling's route is `/api/topics/...`) · 3. the server's logs (5xx is a server-side failure) · 4. Created; when you tick a course lesson (`POST /api/courses/{id}/lessons`) · 5. `415 Unsupported Media Type` · 6. no: keys and strings need double quotes, `{"name": "Kindling", "parts": 3}`.

## Apply it
With Kindling running (`make serve`), run each of these and write down the status code and one header you notice:

```bash
curl -i http://127.0.0.1:8000/api/health
curl -i http://127.0.0.1:8000/api/topics/web.http_apis
curl -i http://127.0.0.1:8000/api/topics/does.not_exist
curl -i -X PUT http://127.0.0.1:8000/api/settings -H 'Content-Type: text/plain' -d 'hi'
```

You should see `200`, `200`, `404`, and `415` (the last one is refused before it reaches any route, so nothing
changes). Then open Firefox dev tools (F12), Network tab, click around Kindling, and pick one request: find its
method, path, status, `Content-Type` and the JSON response.

## Bridges
HTTP sits on top of what net.ports_protocols and net.osi_tcpip teach (TCP, ports 80/443, the application layer).
Reading status codes and headers is daily work in sec.appsec_owasp and sec.incident_response (web server logs are
lists of methods, paths and status codes), and web.fastapi is the next step: building these endpoints yourself.
Payment APIs in fin.payments_rails use exactly this pattern, with idempotency keys so a retried `POST` can't charge twice.

## Summary
- A request has a method, path, headers and an optional body; a response has a status code, headers and a body.
- GET reads (safe); POST creates or acts; PUT replaces (idempotent); DELETE removes (idempotent).
- 2xx success, 3xx redirect, 4xx the client's fault, 5xx the server's fault.
- REST: nouns in paths, verbs as methods, JSON bodies with double-quoted keys.
- Kindling refuses non-JSON writes (415) and foreign origins (403) to block cross-site request forgery.
