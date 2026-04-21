"""
Authentication utilities for password hashing and verification
"""
import bcrypt
from models import User
from database import db

def hash_password(password):
    """
    Hash a password using bcrypt
    
    Args:
        password (str): Plain text password
        
    Returns:
        str: Hashed password
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password, password_hash):
    """
    Verify a password against its hash
    
    Args:
        password (str): Plain text password to verify
        password_hash (str): Hashed password from database
        
    Returns:
        bool: True if password matches, False otherwise
    """
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

def create_user(username, email, password):
    """
    Create a new user with hashed password
    
    Args:
        username (str): Username
        email (str): Email address
        password (str): Plain text password
        
    Returns:
        User: Created user object, or None if user already exists
    """
    # Check if user already exists
    if User.query.filter_by(username=username).first():
        return None
    if User.query.filter_by(email=email).first():
        return None
    
    # Hash password
    password_hash = hash_password(password)
    
    # Create user
    user = User(username=username, email=email, password_hash=password_hash)
    db.session.add(user)
    db.session.commit()
    return user

def authenticate_user(username, password):
    """
    Authenticate a user by username and password
    
    Args:
        username (str): Username
        password (str): Plain text password
        
    Returns:
        User: User object if authentication successful, None otherwise
    """
    user = User.query.filter_by(username=username).first()
    if user and verify_password(password, user.password_hash):
        return user
    return None

