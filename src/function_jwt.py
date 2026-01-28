from jwt import encode, decode, exceptions
from flask import jsonify
from os import getenv
from datetime import datetime, timedelta, timezone

def write_token(data: dict) -> str:
    token = encode(
        payload={
            **data,
            'exp': datetime.now(tz=timezone.utc) + timedelta(days=1)
        },
        key=getenv('SECRET'),
        algorithm='HS256'
    )
    return token

def validate_token(token, output = False):
    try:
        if output:
            return decode(token, key=getenv('SECRET'), algorithms=['HS256'])
        decode(token, key=getenv('SECRET'), algorithms=['HS256'])
        
    except exceptions.DecodeError as e:
        response = jsonify({ 'message': "Invalid Token"})
        response.status_code = 401
        return response
    
    except exceptions.ExpiredSignatureError as e:
        response = jsonify({ 'message': 'Token Expired'})
        response.status_code = 401
        return response
