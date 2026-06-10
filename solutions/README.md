# Solutions

## JavaScript reflected XSS (`javascript-app/src/server.js`)
```js
app.get('/search', (req, res) => {
  const q = req.query.q || ''
  res.type('text').send('Results for ' + q) // text, not HTML
})
```

## Python reflected XSS (`python-app/app.py`)
```python
from markupsafe import escape

@app.route("/search")
def search():
    q = request.args.get("q", "")
    return "<h1>Results for " + str(escape(q)) + "</h1>"
```

## Python clear-text logging (`python-app/app.py`)
```python
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    logging.info("login attempt for %s", username)  # never log the password
    return "ok"
```

After fixing, the next CodeQL scan moves each alert to **Fixed**. If you decide an
alert is not real, dismiss it with the correct reason rather than editing code.
