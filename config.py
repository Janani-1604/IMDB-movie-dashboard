import os

# Configuration loaded from environment variables
class Config:
    PORT = int(os.getenv('FLASK_RUN_PORT', 5000))
    FRONTEND_URL = os.getenv('FRONTEND_URL', 'http://localhost:3000')
