# Fitness Club Membership & Performance Management System

## Project Overview
Console-based Fitness Club Management System developed without external frameworks. The system manages memberships, training attendance, performance tracking, and administrative reporting.

## Features

### Three User Roles:
1. **Admin** - Manages users, views logs, generates reports
2. **Trainer** - Records attendance, inputs workout results, reviews member progress
3. **Member** - Views attendance history, tracks fitness progress, checks membership status

## Technical Implementation

### Programming Paradigms Used:
- **Object-Oriented Programming (OOP)**: Abstract base class (User), inheritance (Admin, Trainer, Member), encapsulation, polymorphism
- **Procedural Programming**: Calculation functions, validation logic
- **Event-Driven Programming**: Menu-based user interactions

### Key Algorithms:
1. **Performance Score Calculation**: Based on workout metrics (weight, reps, sets, duration)
2. **At-Risk Member Detection**: Identifies members with low activity (< 3 workouts)
3. **Attendance Tracking**: Records check-in/check-out times and calculates duration
4. **Progress Analysis**: Calculates performance trends and improvements

### Design Patterns:
- **Abstract Factory**: User creation based on role
- **Decorator Pattern**: `@require_role` and `@log_action` decorators
- **Repository Pattern**: Data storage abstraction in `storage.py`

## Project Structure

```
fitness_club_system/
├── main.py           # Application entry point
├── models.py         # User, Attendance, Performance classes
├── storage.py        # Data persistence (JSON)
├── decorators.py     # Access control and logging decorators
├── ui.py             # Console interface and menus
├── data.json         # System data storage
├── system.log        # System activity logs
├── performance_report.txt  # Generated reports
└── financial_report.txt    # Generated reports
```

## Installation & Setup

### Prerequisites:
- Python 3.7 or higher

### Installation:
1. Ensure Python is installed:
   ```bash
   python --version
   ```

2. No external dependencies required (uses only Python standard library)

## Running the Application

```bash
python main.py
```

## Default Login Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

## Usage Guide

### Admin Functions:
1. **Manage Users**: Create, view, delete users
2. **View System Logs**: Monitor all system activities
3. **Generate Reports**: Performance and financial reports
4. **Suspend/Activate Users**: Control user access

### Trainer Functions:
1. **Record Attendance**: Log member check-in/check-out
2. **Input Workout Results**: Record exercise metrics
3. **View Member Progress**: Track individual member performance
4. **Performance Analytics**: View statistics and at-risk members
5. **Create Training Session**: Create new classes/sessions
6. **View My Sessions**: See all created sessions and bookings

### Member Functions:
1. **View Attendance History**: See personal attendance records
2. **Track Fitness Progress**: Monitor performance scores and trends
3. **Check Membership Status**: View account details
4. **View Warnings**: Check any account warnings
5. **Book Training Session**: Register for available classes
6. **View My Bookings**: See all booked sessions
7. **Cancel Booking**: Cancel session registration

## Data Storage

All data is stored in JSON format:
- **data.json**: Users, attendance, performance records
- **system.log**: System activity logs
- **Reports**: Auto-generated TXT files

## Key Features Demonstrated

### OOP Principles:
- **Abstraction**: Abstract User class with abstract methods
- **Inheritance**: Admin, Trainer, Member inherit from User
- **Encapsulation**: Private attributes with property decorators
- **Polymorphism**: Role-specific menu implementations

### Decorators:
- `@require_role`: Access control based on user role
- `@log_action`: Automatic logging of system actions

### Error Handling:
- Invalid input validation
- File operation error handling
- Permission violation checks
- Missing data handling

## Algorithms Explained

### 1. Performance Score Calculation
```
score = (weight × 0.5) + (reps × 2) + (sets × 5) + (duration × 0.3)
```

### 2. At-Risk Member Detection
Members with fewer than 3 workouts are flagged as at-risk.

### 3. Performance Trend Analysis
```
improvement = ((recent_avg - old_avg) / old_avg) × 100%
```

## System Architecture

```
User Input → UI Layer → Business Logic → Data Storage → JSON Files
                ↓
         Decorators (Logging, Access Control)
```

## Development Notes

### IDE Features Used:
- Debugger for testing logic
- Code refactoring tools
- Syntax highlighting
- Code navigation

### Coding Standards:
- PEP 8 compliance
- Docstrings for all functions
- Type hints where applicable
- Modular design
- DRY principle

## Testing

To test the system:
1. Login as admin (admin/admin123)
2. Create trainer and member accounts
3. Login as trainer to record attendance and workouts
4. Login as member to view personal data
5. Generate reports as admin

## Future Enhancements

- Web interface integration
- Mobile app support
- Database migration
- Payment processing
- Email notifications
- Advanced analytics

## Author
Developed as part of academic assignment demonstrating:
- Algorithm design
- OOP principles
- Programming paradigms
- Clean code practices
- System architecture

## License
Educational project - All rights reserved
