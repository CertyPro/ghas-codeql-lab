// Training only - do not deploy.
const express = require('express')

const app = express()

// VULNERABLE (training): user input reflected into HTML with no escaping.
// CodeQL flags js/reflected-xss. Fix: escape output or send plain text.
app.get('/search', (req, res) => {
  const q = req.query.q || ''
  res.send('<h1>Results for ' + q + '</h1>')
})

module.exports = app
