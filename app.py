from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '<h1>Hello, World! Lab CI/CD</h1>'

@app.route('/health')
def health():
    return {'status': 'OK'}
@app.route('/new')
def new_route():
    return '<h1>This is a NEW feature!</h1>'

if __name__ == '__main__':
    app.run(debug=True)