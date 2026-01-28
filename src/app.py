from flask import Flask, jsonify, Blueprint
from dotenv import load_dotenv
from function_jwt import write_token
from routes.auth import routes_auth
from routes.users_github import users_github

load_dotenv()

app = Flask(__name__)

app.register_blueprint(routes_auth, url_prefix='/api')
app.register_blueprint(users_github)

@app.route('/', methods=['GET'])
def index():
    token = write_token({'nombre': 'Luis', 'edad': 22})
    return jsonify({
        'message': 'Welcome to FLASK JWT API',
        'token': token
    })
    

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
