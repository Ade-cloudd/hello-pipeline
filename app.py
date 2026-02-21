from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Hello from Elijah DevOps Pipeline!</h1>'

@app.route('/health')
def health():
    return {'status': 'healthy', 'version': '1.0'}

@app.route('/about')
def about():
    return '<h1>Simple Python Flask App - Deployed via Pipeline</h1>'

if __name__ == '__main__':
    app.run()