
import json
import os
from datetime import datetime
from models import Admin, Trainer, Member, Attendance, Performance, TrainingSession

DATA_FILE = "data.json"
LOG_FILE = "system.log"

def initialize_data():
    """Initialize system with default admin account"""
    if not os.path.exists(DATA_FILE):
        default_data = {
            "users": [
                {
                    "user_id": 1,
                    "username": "admin",
                    "password": "admin123",
                    "role": "admin",
                    "status": "active",
                    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
            ],
            "attendance": [],
            "performance": [],
            "sessions": [],
            "next_user_id": 2,
            "next_attendance_id": 1,
            "next_performance_id": 1,
            "next_session_id": 1
        }
        save_data(default_data)
        log_system_action("System initialized with default admin account")

def load_data():
    """Load all system data from JSON file"""
    if not os.path.exists(DATA_FILE):
        initialize_data()
    
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        
        # Ensure all required keys exist
        if "sessions" not in data:
            data["sessions"] = []
        if "next_session_id" not in data:
            data["next_session_id"] = 1
        if "attendance" not in data:
            data["attendance"] = []
        if "performance" not in data:
            data["performance"] = []
        
        return data
    except json.JSONDecodeError:
        log_system_action("ERROR: Data file corrupted, reinitializing")
        initialize_data()
        with open(DATA_FILE, "r") as f:
            return json.load(f)

def save_data(data):
    """Save all system data to JSON file"""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        log_system_action(f"ERROR: Failed to save data - {str(e)}")
        return False

def log_system_action(message):
    """Log system actions to log file"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] {message}\n")
    except:
        pass

def get_user_by_username(username):
    """Find user by username"""
    data = load_data()
    for user_data in data["users"]:
        if user_data["username"] == username:
            return create_user_object(user_data)
    return None

def get_user_by_id(user_id):
    """Find user by ID"""
    data = load_data()
    for user_data in data["users"]:
        if user_data["user_id"] == user_id:
            return create_user_object(user_data)
    return None

def create_user_object(user_data):
    """Create appropriate user object from dictionary"""
    role = user_data["role"]
    if role == "admin":
        return Admin(user_data["user_id"], user_data["username"], 
                    user_data["password"], user_data["status"])
    elif role == "trainer":
        return Trainer(user_data["user_id"], user_data["username"], 
                      user_data["password"], user_data["status"])
    elif role == "member":
        member = Member(user_data["user_id"], user_data["username"], 
                       user_data["password"], 
                       user_data.get("membership_type", "basic"),
                       user_data["status"])
        member.performance_score = user_data.get("performance_score", 0.0)
        member.total_workouts = user_data.get("total_workouts", 0)
        member._warnings = user_data.get("warnings", [])
        return member
    return None

def add_user(user):
    """Add new user to system"""
    data = load_data()
    data["users"].append(user.to_dict())
    save_data(data)
    log_system_action(f"User created: {user.username} ({user.role})")

def update_user(user):
    """Update existing user"""
    data = load_data()
    for i, user_data in enumerate(data["users"]):
        if user_data["user_id"] == user.user_id:
            data["users"][i] = user.to_dict()
            save_data(data)
            log_system_action(f"User updated: {user.username}")
            return True
    return False

def delete_user(user_id):
    """Delete user from system"""
    data = load_data()
    data["users"] = [u for u in data["users"] if u["user_id"] != user_id]
    save_data(data)
    log_system_action(f"User deleted: ID {user_id}")

def get_all_users():
    """Get all users"""
    data = load_data()
    return [create_user_object(u) for u in data["users"]]

def get_users_by_role(role):
    """Get all users with specific role"""
    data = load_data()
    return [create_user_object(u) for u in data["users"] if u["role"] == role]

def add_attendance(attendance):
    """Add attendance record"""
    data = load_data()
    data["attendance"].append(attendance.to_dict())
    save_data(data)
    log_system_action(f"Attendance recorded: Member ID {attendance.member_id}")

def get_attendance_by_member(member_id):
    """Get all attendance records for a member"""
    data = load_data()
    records = [a for a in data["attendance"] if a["member_id"] == member_id]
    return [Attendance(**r) for r in records]

def add_performance(performance):
    """Add performance record"""
    data = load_data()
    data["performance"].append(performance.to_dict())
    save_data(data)
    log_system_action(f"Performance recorded: Member ID {performance.member_id}")

def get_performance_by_member(member_id):
    """Get all performance records for a member"""
    data = load_data()
    records = [p for p in data["performance"] if p["member_id"] == member_id]
    return [Performance(**r) for r in records]

def get_next_id(id_type):
    """Get next available ID"""
    data = load_data()
    key = f"next_{id_type}_id"
    
    # Ensure the key exists
    if key not in data:
        # Initialize based on existing data
        if id_type == "user":
            existing_ids = [u["user_id"] for u in data.get("users", [])]
            data[key] = max(existing_ids) + 1 if existing_ids else 1
        elif id_type == "attendance":
            existing_ids = [a["attendance_id"] for a in data.get("attendance", [])]
            data[key] = max(existing_ids) + 1 if existing_ids else 1
        elif id_type == "performance":
            existing_ids = [p["performance_id"] for p in data.get("performance", [])]
            data[key] = max(existing_ids) + 1 if existing_ids else 1
        elif id_type == "session":
            existing_ids = [s["session_id"] for s in data.get("sessions", [])]
            data[key] = max(existing_ids) + 1 if existing_ids else 1
        else:
            data[key] = 1
    
    next_id = data[key]
    data[key] = next_id + 1
    save_data(data)
    return next_id

def generate_performance_report(output_file="performance_report.txt"):
    """Generate performance report for all members"""
    data = load_data()
    members = [u for u in data["users"] if u["role"] == "member"]
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("FITNESS CLUB PERFORMANCE REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        
        for member in members:
            f.write(f"Member: {member['username']} (ID: {member['user_id']})\n")
            f.write(f"Status: {member['status']}\n")
            f.write(f"Performance Score: {member.get('performance_score', 0)}\n")
            f.write(f"Total Workouts: {member.get('total_workouts', 0)}\n")
            
            # Get attendance count
            attendance_count = len([a for a in data["attendance"] 
                                   if a["member_id"] == member["user_id"]])
            f.write(f"Attendance Count: {attendance_count}\n")
            f.write("-" * 60 + "\n")
        
        f.write("\n" + "=" * 60 + "\n")
    
    log_system_action(f"Performance report generated: {output_file}")
    return output_file

def generate_financial_report(output_file="financial_report.txt"):
    """Generate financial report"""
    data = load_data()
    members = [u for u in data["users"] if u["role"] == "member" and u["status"] == "active"]
    
    membership_fees = {"basic": 50, "premium": 100, "vip": 200}
    total_revenue = sum(membership_fees.get(m.get("membership_type", "basic"), 50) 
                       for m in members)
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("FITNESS CLUB FINANCIAL REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"Total Active Members: {len(members)}\n")
        f.write(f"Estimated Monthly Revenue: ${total_revenue}\n\n")
        
        for membership_type, fee in membership_fees.items():
            count = len([m for m in members 
                        if m.get("membership_type", "basic") == membership_type])
            f.write(f"{membership_type.capitalize()} Members: {count} (${fee * count})\n")
        
        f.write("\n" + "=" * 60 + "\n")
    
    log_system_action(f"Financial report generated: {output_file}")
    return output_file


# ============= TRAINING SESSION FUNCTIONS =============

def add_session(session):
    """Add training session"""
    data = load_data()
    if "sessions" not in data:
        data["sessions"] = []
    data["sessions"].append(session.to_dict())
    save_data(data)
    log_system_action(f"Training session created: {session.session_name} by Trainer ID {session.trainer_id}")

def get_all_sessions():
    """Get all training sessions"""
    data = load_data()
    if "sessions" not in data:
        return []
    sessions = []
    for s in data["sessions"]:
        session = TrainingSession(
            s["session_id"], s["trainer_id"], s["session_name"],
            s["date"], s["time"], s["capacity"], s.get("description", "")
        )
        session.booked_members = s.get("booked_members", [])
        sessions.append(session)
    return sessions

def get_sessions_by_trainer(trainer_id):
    """Get all sessions for a specific trainer"""
    all_sessions = get_all_sessions()
    return [s for s in all_sessions if s.trainer_id == trainer_id]

def get_available_sessions():
    """Get all sessions that are not full"""
    all_sessions = get_all_sessions()
    return [s for s in all_sessions if not s.is_full()]

def get_session_by_id(session_id):
    """Get session by ID"""
    all_sessions = get_all_sessions()
    for session in all_sessions:
        if session.session_id == session_id:
            return session
    return None

def update_session(session):
    """Update session in storage"""
    data = load_data()
    if "sessions" not in data:
        data["sessions"] = []
    
    for i, s in enumerate(data["sessions"]):
        if s["session_id"] == session.session_id:
            data["sessions"][i] = session.to_dict()
            save_data(data)
            log_system_action(f"Session updated: {session.session_name}")
            return True
    return False

def book_session(session_id, member_id):
    """Book a member into a session"""
    session = get_session_by_id(session_id)
    if session and session.add_booking(member_id):
        update_session(session)
        log_system_action(f"Member ID {member_id} booked session ID {session_id}")
        return True
    return False

def cancel_booking(session_id, member_id):
    """Cancel a member's booking"""
    session = get_session_by_id(session_id)
    if session and session.remove_booking(member_id):
        update_session(session)
        log_system_action(f"Member ID {member_id} cancelled booking for session ID {session_id}")
        return True
    return False

def get_member_bookings(member_id):
    """Get all sessions booked by a member"""
    all_sessions = get_all_sessions()
    return [s for s in all_sessions if member_id in s.booked_members]
