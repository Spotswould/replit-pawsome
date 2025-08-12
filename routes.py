from flask import render_template, request, redirect, url_for, flash, session, jsonify, make_response
from flask_login import current_user, login_user, logout_user, login_required
from datetime import datetime, date, time, timedelta
from functools import wraps
from app import app, db
from models import User, Appointment
from replit_auth import require_login, make_replit_blueprint
import uuid

app.register_blueprint(make_replit_blueprint(), url_prefix="/auth")

# Admin decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('Administrator access required.', 'error')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# Make session permanent
@app.before_request
def make_session_permanent():
    session.permanent = True

@app.route('/')
def index():
    """Landing page for logged out users, dashboard for logged in users"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/home')
def home():
    """Vanilla homepage accessible via logo click"""
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration with custom password"""
    if request.method == 'POST':
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if password != confirm_password:
            flash('Passwords do not match.', 'error')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'error')
            return render_template('register.html')
        
        # Check if user already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('An account with this email already exists.', 'error')
            return render_template('register.html')
        
        # Create new user
        new_user = User(
            id=str(uuid.uuid4()),  # Generate unique ID
            email=email,
            first_name=first_name,
            last_name=last_name
        )
        new_user.set_password(password)
        
        # Auto-promote Jim Hillier to admin
        if email == 'hillier.jim@gmail.com':
            new_user.is_admin = True
        
        db.session.add(new_user)
        db.session.commit()
        
        # Log the user in
        login_user(new_user)
        flash('Account created successfully! Welcome to Pawsome Training.', 'success')
        return redirect(url_for('profile'))  # Redirect to profile to complete details
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def auth_login():
    """Custom login with email and password"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash('Welcome back!', 'success')
            
            # Redirect to originally requested page or dashboard
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def auth_logout():
    """Custom logout"""
    logout_user()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard showing their appointments"""
    # Get all appointments for the user
    all_appointments = Appointment.query.filter_by(
        user_id=current_user.id, 
        status='booked'
    ).order_by(Appointment.appointment_date, Appointment.appointment_time).all()
    
    # Separate consultations and training sessions
    consultations = [apt for apt in all_appointments if apt.appointment_type == 'consultation']
    training_sessions = [apt for apt in all_appointments if apt.appointment_type == 'training']
    
    # Check if user has completed consultation
    has_consultation = len(consultations) > 0
    
    return render_template('dashboard.html', 
                         appointments=all_appointments,
                         consultations=consultations,
                         training_sessions=training_sessions,
                         has_consultation=has_consultation)

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """User profile management"""
    if request.method == 'POST':
        # Handle password change
        if 'current_password' in request.form:
            current_password = request.form.get('current_password')
            new_password = request.form.get('new_password')
            confirm_password = request.form.get('confirm_password')
            
            if not current_user.check_password(current_password):
                flash('Current password is incorrect.', 'error')
            elif new_password != confirm_password:
                flash('New passwords do not match.', 'error')
            elif len(new_password) < 6:
                flash('New password must be at least 6 characters long.', 'error')
            else:
                current_user.set_password(new_password)
                db.session.commit()
                flash('Password updated successfully!', 'success')
                return redirect(url_for('profile'))
        else:
            # Handle profile update
            current_user.title = request.form.get('title')
            current_user.first_name = request.form.get('first_name')
            current_user.last_name = request.form.get('last_name')
            current_user.phone_number = request.form.get('phone_number')
            current_user.home_address = request.form.get('home_address')
            
            # Check if required fields are filled
            if (current_user.title and current_user.first_name and 
                current_user.last_name and current_user.phone_number and 
                current_user.email):
                current_user.profile_completed = True
            
            db.session.commit()
            flash('Profile updated successfully!', 'success')
            return redirect(url_for('profile'))
    
    # Auto-promote Jim Hillier to admin
    if current_user.email == 'hillier.jim@gmail.com' and not current_user.is_admin:
        current_user.is_admin = True
        db.session.commit()
        flash('Administrator privileges activated.', 'info')
    
    return render_template('profile.html', user=current_user)

@app.route('/book_appointment', methods=['GET', 'POST'])
@login_required
def book_appointment():
    """Book a new appointment"""
    # Check if profile is completed
    if not current_user.profile_completed:
        flash('Please complete your profile before booking an appointment.', 'warning')
        return redirect(url_for('profile'))
    
    # Check if user has completed a consultation
    completed_consultation = Appointment.query.filter_by(
        user_id=current_user.id,
        appointment_type='consultation',
        status='booked'
    ).first()
    
    if request.method == 'POST':
        appointment_date = datetime.strptime(request.form.get('date'), '%Y-%m-%d').date()
        appointment_time = datetime.strptime(request.form.get('time'), '%H:%M').time()
        appointment_type = request.form.get('type', 'consultation')
        
        # Enforce consultation requirement for training sessions
        if appointment_type == 'training' and not completed_consultation:
            flash('You must complete an initial consultation before booking training sessions.', 'warning')
            return redirect(url_for('book_appointment'))
        
        # Set duration based on type
        duration = 15 if appointment_type == 'consultation' else 30
        
        # Check if slot is available
        existing_appointment = Appointment.query.filter_by(
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            status='booked'
        ).first()
        
        if existing_appointment:
            flash('This time slot is already booked. Please choose another time.', 'error')
        else:
            # Create new appointment
            new_appointment = Appointment(
                user_id=current_user.id,
                appointment_date=appointment_date,
                appointment_time=appointment_time,
                appointment_type=appointment_type,
                duration_minutes=duration
            )
            db.session.add(new_appointment)
            db.session.commit()
            
            if appointment_type == 'consultation':
                flash('Free initial consultation booked successfully! You can book training sessions after this consultation.', 'success')
            else:
                flash('Training session booked successfully!', 'success')
            return redirect(url_for('dashboard'))
    
    # Generate available time slots
    available_slots = generate_available_slots()
    return render_template('book_appointment.html', 
                         available_slots=available_slots, 
                         has_consultation=completed_consultation is not None)

@app.route('/cancel_appointment/<int:appointment_id>')
@login_required
def cancel_appointment(appointment_id):
    """Cancel an existing appointment"""
    appointment = Appointment.query.filter_by(
        id=appointment_id,
        user_id=current_user.id
    ).first()
    
    if appointment:
        appointment.status = 'cancelled'
        db.session.commit()
        flash('Appointment cancelled successfully.', 'success')
    else:
        flash('Appointment not found.', 'error')
    
    return redirect(url_for('dashboard'))

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page with business information and contact form"""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        # For now, just flash a success message
        # In production, you could send an email or save to database
        flash(f'Thank you {name}! Your message has been received. We\'ll get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

def generate_available_slots():
    """Generate available appointment slots for the next 30 days"""
    available_slots = {}
    start_date = date.today()
    end_date = start_date + timedelta(days=30)
    
    # Business hours: Monday-Friday, 9am-4pm, 30-minute slots
    business_start = time(9, 0)  # 9:00 AM
    business_end = time(16, 0)   # 4:00 PM
    
    current_date = start_date
    while current_date <= end_date:
        # Only Monday to Friday (0=Monday, 6=Sunday)
        if current_date.weekday() < 5:
            slots = []
            current_time = business_start
            
            while current_time < business_end:
                # Check if this slot is already booked
                existing_appointment = Appointment.query.filter_by(
                    appointment_date=current_date,
                    appointment_time=current_time,
                    status='booked'
                ).first()
                
                if not existing_appointment:
                    slots.append(current_time.strftime('%H:%M'))
                
                # Add 30 minutes
                current_datetime = datetime.combine(current_date, current_time)
                current_datetime += timedelta(minutes=30)
                current_time = current_datetime.time()
            
            if slots:
                available_slots[current_date.strftime('%Y-%m-%d')] = slots
        
        current_date += timedelta(days=1)
    
    return available_slots

# Cleaned up troubleshooting code

# Removed debug calendar route

# Removed working calendar test route

# Removed debug and disabled calendar routes

# Removed loading demo route

@app.route('/appointments-view')
@login_required
@admin_required
def appointments_view():
    """Styled appointments view with site branding - admin access only"""
    # Get all booked appointments
    appointments = Appointment.query.filter(
        Appointment.status == 'booked'
    ).order_by(Appointment.appointment_date, Appointment.appointment_time).all()
    
    # Format appointments data for template
    formatted_appointments = []
    consultation_count = 0
    training_count = 0
    
    for apt in appointments:
        user = User.query.get(apt.user_id)
        user_name = f"{user.title or ''} {user.first_name or ''} {user.last_name or ''}".strip()
        
        # Count appointment types
        if apt.appointment_type == 'consultation':
            consultation_count += 1
        else:
            training_count += 1
        
        formatted_appointments.append({
            'id': apt.id,
            'user_name': user_name,
            'date_formatted': apt.appointment_date.strftime('%B %d, %Y'),
            'day_name': apt.appointment_date.strftime('%A'),
            'time_formatted': apt.appointment_time.strftime('%I:%M %p'),
            'appointment_type': apt.appointment_type,
            'duration_minutes': apt.duration_minutes,
            'status': apt.status
        })
    
    return render_template('appointments_view.html',
        appointments=formatted_appointments,
        total_appointments=len(appointments),
        consultation_count=consultation_count,
        training_count=training_count,
        current_time=datetime.now().strftime('%B %d, %Y at %I:%M %p')
    )


@app.route('/delete-appointment/<int:appointment_id>', methods=['POST'])
@login_required
@admin_required
def delete_appointment(appointment_id):
    """Delete an appointment - admin only"""
    appointment = Appointment.query.get_or_404(appointment_id)
    
    try:
        db.session.delete(appointment)
        db.session.commit()
        flash(f'Appointment deleted successfully.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting appointment: {str(e)}', 'danger')
    
    return redirect(url_for('appointments_view'))

# Removed CORS test route
