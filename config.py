"""
Configuration settings for the weapon detection system
"""
import os
from datetime import timedelta

# Flask configuration
SECRET_KEY = os.urandom(24)
SESSION_TYPE = 'filesystem'
PERMANENT_SESSION_LIFETIME = timedelta(hours=2)

# Admin credentials (for demo purposes - in production, use a secure database)
ADMIN_CREDENTIALS = {
    'admin': 'admin123',  # Change this in production
    'defence': '162345'  # Change this in production
}