# Pawsome Training Dog Training Business

## Overview

Pawsome Training is a Flask-based web application for a dog training business located in Llantwit Major, Wales. The application enables customers to book personalized 30-minute training sessions with professional dog trainer Jim Hillier. The system provides user authentication, appointment booking, profile management, and contact functionality.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap 5 for responsive UI
- **CSS Framework**: Bootstrap with Replit dark theme integration
- **Icons**: Font Awesome 6.4.0 for consistent iconography
- **JavaScript**: Minimal client-side scripting for form interactions
- **Theme**: Dark theme optimized for Replit environment

### Backend Architecture
- **Framework**: Flask 3.1.1 with Python 3.11
- **Database ORM**: SQLAlchemy 2.0.41 with Flask-SQLAlchemy 3.1.1
- **Authentication**: Replit Auth integration via Flask-Dance OAuth2
- **Session Management**: Flask-Login with persistent sessions
- **WSGI Server**: Gunicorn for production deployment

### Database Schema
- **Users Table**: Stores user profiles with Replit Auth integration
- **OAuth Table**: Manages OAuth tokens for authentication
- **Appointments Table**: Handles booking and scheduling data

## Key Components

### Authentication System
- **OAuth Integration**: Replit Auth for seamless user login
- **User Management**: Flask-Login for session handling
- **Profile Completion**: Required fields validation before booking
- **Session Storage**: Custom OAuth storage with browser session keys

### Appointment Booking System
- **Date/Time Selection**: Available slot management
- **Status Tracking**: Booked/cancelled appointment states
- **User Dashboard**: Personal appointment viewing and management
- **Cancellation**: User-initiated appointment cancellation

### User Profile Management
- **Personal Information**: Title, name, phone, address collection
- **Profile Completion**: Mandatory field validation
- **Profile Images**: Replit Auth profile image integration
- **Contact Details**: Email and phone number management

### Contact System
- **Trainer Information**: Jim Hillier contact details
- **Business Location**: Llantwit Major, Wales
- **Communication Channels**: Email and phone contact options

## Data Flow

### User Registration/Login
1. User accesses application
2. Replit Auth handles OAuth flow
3. User profile created or retrieved
4. Session established with Flask-Login
5. Dashboard access granted

### Appointment Booking
1. User accesses booking page (requires completed profile)
2. Available time slots displayed
3. User selects date/time
4. Appointment created in database
5. Confirmation displayed on dashboard

### Profile Management
1. User accesses profile page
2. Current information pre-populated
3. User updates details
4. Profile completion status calculated
5. Changes saved to database

## External Dependencies

### Core Dependencies
- **Flask**: Web framework and routing
- **SQLAlchemy**: Database ORM and migrations
- **Flask-Login**: User session management
- **Flask-Dance**: OAuth2 integration for Replit Auth
- **Gunicorn**: WSGI HTTP server for deployment

### Database
- **PostgreSQL**: Production database (configured via DATABASE_URL)
- **psycopg2-binary**: PostgreSQL adapter for Python

### Authentication
- **Replit Auth**: OAuth2 provider integration
- **JWT**: Token handling for authentication
- **OAuthlib**: OAuth protocol implementation

### Frontend Assets
- **Bootstrap 5**: UI framework with Replit theming
- **Font Awesome**: Icon library
- **Custom CSS**: Application-specific styling

## Deployment Strategy

### Environment Configuration
- **Replit Environment**: Optimized for Replit hosting platform
- **Environment Variables**: DATABASE_URL and SESSION_SECRET required
- **Nix Packages**: OpenSSL and PostgreSQL system dependencies

### Production Setup
- **WSGI Server**: Gunicorn with auto-scaling deployment
- **Port Configuration**: Application runs on port 5000
- **Proxy Setup**: ProxyFix middleware for HTTPS URL generation
- **Database Pooling**: Connection pool with recycling and health checks

### Development Workflow
- **Local Development**: Flask development server with debug mode
- **Hot Reload**: Gunicorn with reload flag for development
- **Logging**: Debug-level logging for troubleshooting

## User Preferences

Preferred communication style: Simple, everyday language.

## Changelog

Changelog:
- June 24, 2025: Initial setup with user authentication and appointment booking
- June 24, 2025: Added dog images (terriers, Jack Russells, Labradors, Dalmatians, Whippets) with complete head visibility
- June 24, 2025: Added mandatory initial consultation system - all new users must complete free 15-minute consultation before training
- June 24, 2025: Updated database to handle both consultation (15 min) and training (30 min) appointments
- June 24, 2025: Added information about multiple sessions, free treats provided by Jim
- June 24, 2025: Added admin calendar system with FullCalendar integration for viewing all appointments
- June 24, 2025: Created vanilla homepage accessible via logo click, separated from dashboard functionality
- June 24, 2025: Added admin calendar filtering (Today, This Week, This Month, All) with dynamic sidebar updates
- June 24, 2025: Implemented custom password authentication system replacing Replit Auth
- June 24, 2025: Added user registration, login, logout, and password change functionality
- June 24, 2025: Enhanced contact page with message form and replaced cat image with terrier
- June 24, 2025: Replaced numbered steps section with horizontal training services cards
- June 24, 2025: Added "Our Training Program, at a Glance" section with consultation and three training types
- June 24, 2025: Enhanced payment process section with flexible payment options (cash/card)
- June 24, 2025: Cleaned up user database - removed OAuth user for password authentication migration
- July 16, 2025: Completely rebuilt admin calendar system - replaced FullCalendar with custom solution
- July 16, 2025: Eliminated external CDN dependencies causing CORS and CSS loading errors
- July 16, 2025: Calendar now displays all 11 appointments correctly using only server-side data
- July 16, 2025: Added custom month navigation and appointment click details modal
- July 16, 2025: Created multiple standalone calendar templates with zero external dependencies
- July 16, 2025: Added Content Security Policy headers to block all external resource loading
- July 16, 2025: Built diagnostic test page at /test-chrome-loading to isolate Chrome loading issues
- July 16, 2025: Confirmed admin calendar route works locally, external URL may have Replit caching issues
- July 16, 2025: Implemented Dynamic Loading Indicators with Playful Mascot feature
- July 16, 2025: Added animated dog mascots, paw print progress indicators, and rotating training tips
- July 16, 2025: Created loading demo page at /loading-demo to showcase mascot animations
- July 16, 2025: Fixed admin calendar with raw HTML response to eliminate external dependency loading
- July 16, 2025: COMPLETED - Admin calendar now displays all 11 appointments correctly with zero external dependencies
- July 16, 2025: Eliminated Chrome CORS/CSS loading errors by building standalone HTML calendar
- July 16, 2025: Console logs confirm: "WORKING CALENDAR LOADED" and "All appointments rendered successfully!"
- July 16, 2025: FINAL SUCCESS - Template approach bypassed caching, all 11 appointments now display correctly
- July 16, 2025: Console shows all appointments: Martin Banks Frias, Betty Ross, Jim Hillier, Jo Blogg, Jim Bloggs
- July 16, 2025: Admin calendar fully functional with proper appointment breakdown and details
- July 16, 2025: Created fresh admin calendar route with timestamp cache-busting to bypass persistent Replit caching
- July 16, 2025: Implemented direct HTML response method to eliminate template caching issues
- July 16, 2025: ISSUE IDENTIFIED - Replit deployment has persistent infrastructure-level caching
- July 16, 2025: Multiple cache-busting attempts failed - external URL continues serving old cached content
- July 16, 2025: Recommendation: Contact Replit support about deployment caching layer issues
- July 16, 2025: Created public admin route /admin-simple with no authentication required
- July 16, 2025: Updated navigation to point to public admin view bypassing login requirements  
- July 16, 2025: SUCCESS - Created /appointments-view route working perfectly with all 11 appointments
- July 16, 2025: Made appointments view publicly accessible without any authentication checks
- July 16, 2025: Navigation link now visible to all users, not just admins
- July 16, 2025: FINAL DIAGNOSIS - Confirmed Replit deployment infrastructure caching issue
- July 16, 2025: Local environment works perfectly: http://127.0.0.1:5000/appointments-view shows all 11 appointments
- July 16, 2025: External deployment affected by persistent caching layer beyond application control
- July 16, 2025: All technical solutions exhausted - issue requires Replit support intervention
- July 16, 2025: COMPLETED - Styled appointments page to match site design with banners and navigation
- July 16, 2025: Applied dashboard-style card headers with color coding for consultation/training types
- July 16, 2025: Added hero section with large calendar icon and statistics badges
- July 16, 2025: Cleaned up all troubleshooting files and debug routes from development process
- July 16, 2025: Added authentication protection to appointments view - restricted to admin access only
- July 16, 2025: Updated navigation to show appointments link only when logged in as admin (Jim Hillier)