# Configuration file for Flask application

# Flask Configuration
DEBUG = True
TESTING = False
PROPAGATE_EXCEPTIONS = None
PRESERVE_CONTEXT_ON_EXCEPTION = None
TRAP_HTTP_EXCEPTIONS = False
TRAP_BAD_REQUEST_ERRORS = None
PREFERRED_URL_SCHEME = 'http'
JSON_SORT_KEYS = True
JSONIFY_PRETTYPRINT_REGULAR = True

# Application Settings
SECRET_KEY = 'your-secret-key-change-in-production'
SESSION_COOKIE_SECURE = False  # Set to True for HTTPS
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'

# Max content length (10 MB)
MAX_CONTENT_LENGTH = 10 * 1024 * 1024
