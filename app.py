from Flask import flask

app = flask()

@app.get('/'):
def Students():
  return "Hello Students"
