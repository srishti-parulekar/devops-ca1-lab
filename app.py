from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    print("Accessing home page - User authentication feature coming soon!")  # Added line
    print("Home page accessed - Basic Flask application running")  # Different modification
    return '<h1>Hello, World!</h1><p>Welcome to our Flask application!</p>'

@app.route('/login')
def login():
    return '<h1>Login Page</h1><p>User authentication will be implemented here.</p>'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)