# Encrypted Campus Suggestion Box

A secure web application where students and staff can submit campus suggestions with end-to-end encryption protection.

## Features

- **Secure Authentication**: User registration and login with password hashing (bcrypt)
- **Data Encryption**: All suggestions are encrypted using AES encryption before storage
- **Access Control**: Users can only view, edit, and delete their own suggestions
- **CRUD Operations**: Create, Read, Update, and Delete suggestions
- **Modern UI**: Beautiful, responsive web interface

## Security Features

1. **Password Hashing**: Passwords are hashed using bcrypt (one-way hashing, cannot be recovered)
2. **AES Encryption**: Suggestion content is encrypted using Fernet (AES-128 in CBC mode)
3. **Secure Key Storage**: Encryption key is stored securely on the server
4. **Access Control**: Users can only access their own data

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
.
├── app.py              # Main Flask application
├── config.py           # Configuration and encryption setup
├── database.py         # Database initialization
├── models.py           # Database models (User, Suggestion)
├── auth.py             # Authentication utilities (password hashing)
├── encryption.py       # Encryption utilities (AES encryption/decryption)
├── requirements.txt    # Python dependencies
├── schema.sql          # Database schema
├── static/
│   └── style.css      # CSS styling
└── templates/
    ├── base.html      # Base template
    ├── index.html     # Login page
    ├── register.html  # Registration page
    └── dashboard.html # User dashboard
```

## Usage

1. **Register**: Create a new account with username, email, and password
2. **Login**: Authenticate with your credentials
3. **Create Suggestions**: Submit campus suggestions (automatically encrypted)
4. **View Suggestions**: See all your suggestions (automatically decrypted)
5. **Edit Suggestions**: Update your existing suggestions
6. **Delete Suggestions**: Remove suggestions you no longer need

## Security Notes

- The encryption key is generated automatically on first run
- In production, set the `ENCRYPTION_KEY` environment variable
- Change the `SECRET_KEY` in production
- The database uses SQLite for simplicity; consider PostgreSQL for production

## Technologies Used

- **Backend**: Python, Flask, SQLAlchemy
- **Database**: SQLite
- **Security**: bcrypt (password hashing), cryptography (AES encryption)
- **Frontend**: HTML, CSS

