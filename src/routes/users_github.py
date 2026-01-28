from flask import Blueprint, jsonify, request
from function_jwt import validate_token
from requests import get

users_github = Blueprint('users_github', __name__)

@users_github.before_request
def verify_token_middelware():
    token = request.headers['Authorization'].split()[1]
    return validate_token(token, output=False)
    

@users_github.route('/github/users', methods=['POST'])
def get_users_github():
    data = request.get_json()
    country = data['country']
    
    response = get('https://api.github.com/search/users?q=location:{}'.format(country))
    print(response)
    return response.json()
