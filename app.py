from flask import Flask

app = Flask(__name__)
app.config.from_object('config.Config')

@app.route('/')
def index():
    return 'SIMAGUS SD - Welcome (placeholder)'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
