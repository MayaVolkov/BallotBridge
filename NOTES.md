# BallotBridge Notes

## What we did (Dec 1, 2026)

**Git**
- Set my Git name and email (using GitHub's private noreply address) so commits work from the terminal.
- `fatal:` in Git output means the command stopped and nothing happened. Always read the output.

**Flask**
- `if __name__ == "__main__":` only runs `app.run()` when I run the file directly. Render imports the app instead, so debug mode never runs live.
- `render_template("index.html")` sends an HTML file as the page. Flask looks in `templates/` by **convention**. If the file isn't there, I get `TemplateNotFound`.
- Flask labels responses `Content-Type: text/html` by default.

**HTML**
- Tags open `<p>` and close `</p>`. Only what's between them is inside.
- Full page skeleton: `<!DOCTYPE html>`, `<html lang="en">`, `<head>` (info *about* the page: title, charset, CSS link), `<body>` (what people see).
- `lang` helps screen readers, which is part of **accessibility**.

**CSS + Jinja**
- `<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">` goes inside `<head>`.
- `{{ }}` is Jinja. It runs **on the server**, so the browser only ever sees `/static/style.css`.
- `url_for` builds the URL for me, so links don't break if things get renamed or moved.
- CSS rule = selector (`h1`) + property (`color`) + value (`navy`).

**How a page loads**
1. I type `http://127.0.0.1:5001/` (protocol, host, port, path `/`).
2. Flask matches the `/` route, runs `home()`, and renders `index.html` (Jinja fills in `{{ }}`).
3. The browser gets the HTML, reads the `<link>`, and makes a **second request** for `style.css`.
4. The browser never sees `app.py`. Python runs only on the server.

**Status codes:** 200 OK · 403 Forbidden · 404 Not Found · 500 Server crashed

## Gotchas
- **Save the file** (Cmd+S) before refreshing.
- **Port 5000 is taken by macOS AirPlay** (that caused the 403 / blank page). The app now runs on **port 5001**.
- If the page says "failed to load," check whether the server is still running.
- DevTools: two-finger click → Inspect → Network tab.

## Where we are
- `/` renders a full HTML template with a linked stylesheet (navy heading, gray paragraph).
- `/about` still returns a plain string.
- All work is committed and pushed.

## Next steps
1. Make a template for `/about`. Notice how much HTML gets copied from `index.html`.
2. Learn Jinja **template inheritance** (`base.html`) to stop that copying.
3. Pass data from Python into templates with variables.
4. Add JSON demo data for ballot measures.
