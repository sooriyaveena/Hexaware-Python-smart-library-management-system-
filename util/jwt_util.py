import jwt
from datetime import datetime, timedelta
from util.logger_config import get_logger

logger = get_logger(__name__)

SECRET_KEY = "smart_library_management_system_secret_key_2026"
ALGORITHM = "HS256"
TOKEN_EXPIRY_MINUTES = 30


def generate_token(user_id, username, role):
    try:
        payload = {
            "user_id": user_id,
            "username": username,
            "role": role,
            "exp": datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRY_MINUTES)
        }
        token = jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
        logger.info(f"Token generated for user: {username}")
        return token
    except Exception as jwt_generation_error:
        logger.error(f"Token generation failed: {jwt_generation_error}")
        print(f"Token Generation Error: {jwt_generation_error}")
        raise

def verify_token(token):
    try:
        jwt.decode( token, SECRET_KEY, algorithms=[ALGORITHM])
        logger.info("Token verified successfully")
        return True
    except jwt.ExpiredSignatureError as token_expired_error:
        logger.warning(f"Token has expired: {token_expired_error}")
        print("Session expired. Please login again.")
        return False
    except jwt.InvalidTokenError as token_invalid_error:
        logger.error(f"Invalid token detected: {token_invalid_error}")
        print("Invalid token. Access denied.")
        return False


def decode_token(token):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        logger.info(f"Token decoded for user: {payload['username']}")
        return payload
    except jwt.ExpiredSignatureError as token_expired_error:
        logger.warning(f"Cannot decode - token expired: {token_expired_error}")
        print("Session expired. Please login again.")
        return None
    except jwt.InvalidTokenError as token_invalid_error:
        logger.error(f"Cannot decode - invalid token: {token_invalid_error}")
        print("Invalid token. Cannot decode.")
        return None