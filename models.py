from datetime import datetime, date, time
from app import db
from flask_dance.consumer.storage.sqla import OAuthConsumerMixin
from flask_login import UserMixin
from sqlalchemy import UniqueConstraint
from werkzeug.security import generate_password_hash, check_password_hash

# (IMPORTANT) This table is mandatory for Replit Auth, don't drop it.
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.String, primary_key=True)
    email = db.Column(db.String, unique=True, nullable=True)
    first_name = db.Column(db.String, nullable=True)
    last_name = db.Column(db.String, nullable=True)
    profile_image_url = db.Column(db.String, nullable=True)
    
    # Additional fields for dog training business
    title = db.Column(db.String(10), nullable=True)  # Mr, Mrs, Ms, Dr, etc.
    phone_number = db.Column(db.String(20), nullable=True)
    home_address = db.Column(db.Text, nullable=True)  # Optional UK address
    profile_completed = db.Column(db.Boolean, default=False)
    is_admin = db.Column(db.Boolean, default=False)  # System admin flag
    password_hash = db.Column(db.String(256), nullable=True)  # For custom authentication

    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Relationship to appointments
    appointments = db.relationship('Appointment', backref='user', lazy=True, cascade='all, delete-orphan')

# (IMPORTANT) This table is mandatory for Replit Auth, don't drop it.
class OAuth(OAuthConsumerMixin, db.Model):
    user_id = db.Column(db.String, db.ForeignKey(User.id))
    browser_session_key = db.Column(db.String, nullable=False)
    user = db.relationship(User)

    __table_args__ = (UniqueConstraint(
        'user_id',
        'browser_session_key',
        'provider',
        name='uq_user_browser_session_key_provider',
    ),)

class Appointment(db.Model):
    __tablename__ = 'appointments'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String, db.ForeignKey('users.id'), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.Time, nullable=False)
    appointment_type = db.Column(db.String(20), default='training')  # consultation, training
    duration_minutes = db.Column(db.Integer, default=30)  # 15 for consultation, 30 for training
    status = db.Column(db.String(20), default='booked')  # booked, cancelled
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Unique constraint to prevent double booking
    __table_args__ = (UniqueConstraint('appointment_date', 'appointment_time', name='uq_appointment_datetime'),)
    
    def __repr__(self):
        return f'<Appointment {self.appointment_date} {self.appointment_time} ({self.appointment_type})>'

# Add password methods to User model
def set_password(self, password):
    """Set password hash for the user"""
    self.password_hash = generate_password_hash(password)

def check_password(self, password):
    """Check if provided password matches the hash"""
    if not self.password_hash:
        return False
    return check_password_hash(self.password_hash, password)

# Monkey patch the methods to User class
User.set_password = set_password
User.check_password = check_password
