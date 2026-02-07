# Design Documentation - Fitness Club Management System

## Task 1: Application & Algorithm Design (LO1)

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Main Application (main.py)               │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                  User Interface Layer (ui.py)                │
│  - Authentication                                             │
│  - Menu Display                                               │
│  - User Input Handling                                        │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              Business Logic Layer (models.py)                │
│  - User (Abstract Base Class)                                │
│  - Admin, Trainer, Member (Inheritance)                      │
│  - Attendance, Performance Classes                           │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│           Data Access Layer (storage.py)                     │
│  - JSON File Operations                                      │
│  - CRUD Operations                                           │
│  - Report Generation                                         │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              Cross-Cutting Concerns (decorators.py)          │
│  - Access Control (@require_role)                            │
│  - Logging (@log_action)                                     │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow Diagram

```
User Input → Authentication → Role Verification → Menu Display
                                                        │
                                                        ▼
                                              Action Selection
                                                        │
                                                        ▼
                                              Decorator Check
                                              (Access Control)
                                                        │
                                                        ▼
                                              Business Logic
                                                        │
                                                        ▼
                                              Data Storage
                                              (JSON Files)
                                                        │
                                                        ▼
                                              System Logging
                                                        │
                                                        ▼
                                              Response to User
```

## Core Algorithms

### Algorithm 1: Performance Score Calculation

**Purpose**: Calculate member's workout performance score based on exercise metrics.

**Pseudocode**:
```
FUNCTION calculate_performance_score(workout_type, metrics):
    score = 0
    
    IF workout_type == "Strength Training":
        IF metrics contains "weight":
            score = score + (weight × 0.5)
        IF metrics contains "reps":
            score = score + (reps × 2)
        IF metrics contains "sets":
            score = score + (sets × 5)
    
    ELSE IF workout_type == "Cardio":
        IF metrics contains "duration":
            score = score + (duration × 0.3)
        IF metrics contains "distance":
            score = score + (distance × 10)
    
    ELSE:
        IF metrics contains "duration":
            score = score + (duration × 0.3)
    
    RETURN round(score, 2)
END FUNCTION
```

**Implementation Mapping**:
- Located in: `models.py` → `Performance.calculate_score()`
- Called by: `ui.py` → `trainer_input_workout()`
- Weights chosen based on exercise difficulty and impact

**Complexity**: O(1) - Constant time, fixed number of operations

---

### Algorithm 2: At-Risk Member Detection

**Purpose**: Identify members with low activity who may need intervention.

**Pseudocode**:
```
FUNCTION detect_at_risk_members(members):
    at_risk_list = []
    THRESHOLD = 3
    
    FOR each member IN members:
        IF member.status == "active":
            IF member.total_workouts < THRESHOLD:
                at_risk_list.append(member)
    
    RETURN at_risk_list
END FUNCTION
```

**Flowchart**:
```
START
  │
  ▼
Get all active members
  │
  ▼
Initialize empty at_risk_list
  │
  ▼
For each member ──────┐
  │                   │
  ▼                   │
Is total_workouts < 3?│
  │                   │
  ├─YES→ Add to list  │
  │                   │
  └─NO ───────────────┘
  │
  ▼
Return at_risk_list
  │
  ▼
END
```

**Implementation Mapping**:
- Located in: `ui.py` → `trainer_view_analytics()`
- Uses: List comprehension for efficiency
- Threshold: 3 workouts (configurable)

**Complexity**: O(n) - Linear time, where n = number of members

---

### Algorithm 3: Attendance Duration Calculation

**Purpose**: Calculate workout session duration from check-in and check-out times.

**Pseudocode**:
```
FUNCTION calculate_duration(check_in_time, check_out_time):
    IF check_out_time is NULL:
        RETURN 0
    
    TRY:
        check_in = parse_time(check_in_time, format="HH:MM")
        check_out = parse_time(check_out_time, format="HH:MM")
        
        duration_seconds = check_out - check_in
        duration_minutes = duration_seconds / 60
        
        RETURN duration_minutes
    
    CATCH error:
        RETURN 0
END FUNCTION
```

**Implementation Mapping**:
- Located in: `models.py` → `Attendance.calculate_duration()`
- Uses: Python datetime module
- Error handling: Returns 0 if parsing fails

**Complexity**: O(1) - Constant time

---

### Algorithm 4: User Authentication

**Purpose**: Verify user credentials and grant access based on role.

**Flowchart**:
```
START
  │
  ▼
Display Login Screen
  │
  ▼
Get username & password
  │
  ▼
Search user in database
  │
  ├─────────────┬─────────────┐
  │             │             │
  ▼             ▼             ▼
User Found?   NO → Display   END
  │              Error
  YES
  │
  ▼
Check password match?
  │
  ├─────────────┬─────────────┐
  │             │             │
  ▼             ▼             ▼
Match?        NO → Display   END
  │              Error
  YES
  │
  ▼
Check account status
  │
  ├─────────────┬─────────────┐
  │             │             │
  ▼             ▼             ▼
Active?       NO → Display   END
  │              Suspended
  YES
  │
  ▼
Log successful login
  │
  ▼
Return user object
  │
  ▼
Display role-specific menu
  │
  ▼
END
```

**Pseudocode**:
```
FUNCTION authenticate_user():
    username = INPUT("Username: ")
    password = INPUT("Password: ")
    
    user = find_user_by_username(username)
    
    IF user is NULL:
        DISPLAY "Invalid credentials"
        LOG "Failed login attempt: " + username
        RETURN NULL
    
    IF NOT user.check_password(password):
        DISPLAY "Invalid credentials"
        LOG "Failed login attempt: " + username
        RETURN NULL
    
    IF user.status != "active":
        DISPLAY "Account suspended"
        LOG "Login attempt by suspended user: " + username
        RETURN NULL
    
    DISPLAY "Welcome, " + username
    LOG "User logged in: " + username + " (" + user.role + ")"
    
    RETURN user
END FUNCTION
```

**Implementation Mapping**:
- Located in: `ui.py` → `authenticate_user()`
- Security: Password stored as plain text (educational purpose only)
- Logging: All login attempts logged to system.log

**Complexity**: O(n) - Linear search through users

---

### Algorithm 5: Performance Trend Analysis

**Purpose**: Calculate improvement percentage comparing recent vs. old performance.

**Pseudocode**:
```
FUNCTION calculate_performance_trend(performances):
    IF length(performances) < 2:
        RETURN 0
    
    recent_count = min(3, length(performances))
    recent_performances = last N performances
    old_performances = first N performances
    
    recent_avg = sum(recent_performances.scores) / recent_count
    old_avg = sum(old_performances.scores) / recent_count
    
    IF old_avg == 0:
        RETURN 0
    
    improvement = ((recent_avg - old_avg) / old_avg) × 100
    
    RETURN round(improvement, 1)
END FUNCTION
```

**Implementation Mapping**:
- Located in: `ui.py` → `member_track_progress()`
- Compares: Last 3 workouts vs. first 3 workouts
- Output: Percentage improvement (positive or negative)

**Complexity**: O(n) - Linear time to calculate averages

---

## Class Diagram

```
┌─────────────────────────────────────┐
│         <<abstract>>                │
│            User                     │
├─────────────────────────────────────┤
│ - _user_id: int                     │
│ - _username: string                 │
│ - _password: string                 │
│ - _role: string                     │
│ - _status: string                   │
│ - _created_at: string               │
├─────────────────────────────────────┤
│ + user_id: property                 │
│ + username: property                │
│ + role: property                    │
│ + status: property                  │
│ + check_password(password): bool    │
│ + get_menu_options(): list          │◄─── Abstract Method
│ + to_dict(): dict                   │
└─────────────────────────────────────┘
           △
           │ Inheritance
           │
    ┌──────┴──────┬──────────────┐
    │             │              │
┌───▼────┐   ┌───▼────┐   ┌────▼─────┐
│ Admin  │   │Trainer │   │  Member  │
├────────┤   ├────────┤   ├──────────┤
│        │   │        │   │- _member │
│        │   │        │   │  ship    │
│        │   │        │   │- _perfor │
│        │   │        │   │  mance   │
│        │   │        │   │- _total  │
│        │   │        │   │  workouts│
│        │   │        │   │- _warnings│
├────────┤   ├────────┤   ├──────────┤
│+ get_  │   │+ get_  │   │+ get_    │
│  menu_ │   │  menu_ │   │  menu_   │
│  options│  │  options│  │  options │
└────────┘   └────────┘   └──────────┘

┌─────────────────────────────────────┐
│         Attendance                  │
├─────────────────────────────────────┤
│ + attendance_id: int                │
│ + member_id: int                    │
│ + date: string                      │
│ + check_in_time: string             │
│ + check_out_time: string            │
│ + duration: int                     │
├─────────────────────────────────────┤
│ + calculate_duration(): int         │
│ + to_dict(): dict                   │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│         Performance                 │
├─────────────────────────────────────┤
│ + performance_id: int               │
│ + member_id: int                    │
│ + date: string                      │
│ + workout_type: string              │
│ + metrics: dict                     │
│ + score: float                      │
├─────────────────────────────────────┤
│ + calculate_score(): float          │
│ + to_dict(): dict                   │
└─────────────────────────────────────┘
```

## Design Decisions & Justifications

### 1. Abstract Base Class (User)
**Decision**: Use ABC module for abstract User class
**Justification**: 
- Enforces consistent interface across all user types
- Prevents instantiation of base User class
- Ensures all subclasses implement required methods

### 2. JSON File Storage
**Decision**: Use JSON instead of CSV or TXT
**Justification**:
- Hierarchical data structure support
- Easy to read and debug
- Native Python support (json module)
- Supports nested objects (user warnings, metrics)

### 3. Decorator Pattern
**Decision**: Use decorators for cross-cutting concerns
**Justification**:
- Separates access control from business logic
- Reusable across multiple functions
- Clean, readable code
- Easy to add/remove functionality

### 4. Modular File Structure
**Decision**: Separate concerns into multiple files
**Justification**:
- Single Responsibility Principle
- Easier maintenance and testing
- Better code organization
- Scalable for future expansion

### 5. Property Decorators
**Decision**: Use @property for attribute access
**Justification**:
- Encapsulation of private attributes
- Controlled access to data
- Can add validation in setters
- Pythonic approach to getters/setters

## System Scalability

### Current Design Supports:
- Multiple gyms (add gym_id to models)
- Additional user roles (inherit from User)
- New workout types (extend metrics dictionary)
- Additional reports (add functions to storage.py)

### Future Migration Path:
1. Replace JSON with database (SQLite → PostgreSQL)
2. Add REST API layer (Flask/FastAPI)
3. Implement web frontend (React/Vue)
4. Add mobile app (React Native)
5. Implement real-time notifications

## Security Considerations

### Current Implementation:
- Role-based access control
- Activity logging
- Account suspension capability

### Production Requirements:
- Password hashing (bcrypt)
- Session management
- Input sanitization
- SQL injection prevention (when using DB)
- HTTPS encryption
- Two-factor authentication

## Performance Optimization

### Current Optimizations:
- O(1) score calculations
- Efficient list comprehensions
- Minimal file I/O operations

### Future Optimizations:
- Database indexing
- Caching frequently accessed data
- Pagination for large datasets
- Asynchronous operations
- Load balancing for multiple gyms
