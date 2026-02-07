
import os
from datetime import datetime
from models import Admin, Trainer, Member, Attendance, Performance, TrainingSession
from storage import (
    get_user_by_username, get_user_by_id, add_user, update_user, delete_user,
    get_all_users, get_users_by_role, add_attendance, get_attendance_by_member,
    add_performance, get_performance_by_member, get_next_id, load_data,
    generate_performance_report, generate_financial_report, log_system_action,
    add_session, get_all_sessions, get_sessions_by_trainer, get_available_sessions,
    get_session_by_id, book_session, cancel_booking, get_member_bookings
)
from decorators import require_role, log_action

def clear_screen():
    """Clear console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def print_menu(options):
    """Print menu options"""
    print()
    for option in options:
        print(f"  {option}")
    print()

@log_action("User Login")
def authenticate_user():
    """Authenticate user login"""
    print_header("FITNESS CLUB MANAGEMENT SYSTEM - LOGIN")
    
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    
    user = get_user_by_username(username)
    
    if user and user.check_password(password):
        if user.status != "active":
            print("\n❌ Your account has been suspended. Contact admin.")
            log_system_action(f"Login attempt by suspended user: {username}")
            return None
        
        print(f"\n✓ Welcome, {username}!")
        log_system_action(f"User logged in: {username} ({user.role})")
        return user
    else:
        print("\n❌ Invalid username or password!")
        log_system_action(f"Failed login attempt: {username}")
        return None

# ============= ADMIN FUNCTIONS =============

@require_role("admin")
@log_action("Manage Users")
def admin_manage_users(admin):
    """Admin: Manage users"""
    while True:
        print_header("MANAGE USERS")
        print_menu([
            "1. Create New User",
            "2. View All Users",
            "3. Delete User",
            "4. Back to Main Menu"
        ])
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            admin_create_user(admin)
        elif choice == "2":
            admin_view_all_users(admin)
        elif choice == "3":
            admin_delete_user(admin)
        elif choice == "4":
            break
        else:
            print("❌ Invalid option!")

@require_role("admin")
def admin_create_user(admin):
    """Admin: Create new user"""
    print_header("CREATE NEW USER")
    
    username = input("Username: ").strip()
    if get_user_by_username(username):
        print("❌ Username already exists!")
        return
    
    password = input("Password: ").strip()
    print("\nRoles: 1. Admin  2. Trainer  3. Member")
    role_choice = input("Select role: ").strip()
    
    user_id = get_next_id("user")
    
    if role_choice == "1":
        user = Admin(user_id, username, password)
    elif role_choice == "2":
        user = Trainer(user_id, username, password)
    elif role_choice == "3":
        print("\nMembership Types: 1. Basic  2. Premium  3. VIP")
        membership_choice = input("Select membership: ").strip()
        membership_types = {"1": "basic", "2": "premium", "3": "vip"}
        membership = membership_types.get(membership_choice, "basic")
        user = Member(user_id, username, password, membership)
    else:
        print("❌ Invalid role!")
        return
    
    add_user(user)
    print(f"\n✓ User '{username}' created successfully!")

@require_role("admin")
def admin_view_all_users(admin):
    """Admin: View all users"""
    print_header("ALL USERS")
    
    users = get_all_users()
    if not users:
        print("No users found.")
        return
    
    print(f"\n{'ID':<5} {'Username':<15} {'Role':<10} {'Status':<10}")
    print("-" * 50)
    for user in users:
        print(f"{user.user_id:<5} {user.username:<15} {user.role:<10} {user.status:<10}")
    
    input("\nPress Enter to continue...")

@require_role("admin")
def admin_delete_user(admin):
    """Admin: Delete user"""
    print_header("DELETE USER")
    
    user_id = input("Enter user ID to delete: ").strip()
    try:
        user_id = int(user_id)
        if user_id == admin.user_id:
            print("❌ Cannot delete your own account!")
            return
        
        user = get_user_by_id(user_id)
        if user:
            confirm = input(f"Delete user '{user.username}'? (yes/no): ").strip().lower()
            if confirm == "yes":
                delete_user(user_id)
                print("✓ User deleted successfully!")
            else:
                print("Deletion cancelled.")
        else:
            print("❌ User not found!")
    except ValueError:
        print("❌ Invalid user ID!")

@require_role("admin")
def admin_suspend_activate_user(admin):
    """Admin: Suspend or activate user"""
    print_header("SUSPEND/ACTIVATE USER")
    
    user_id = input("Enter user ID: ").strip()
    try:
        user_id = int(user_id)
        user = get_user_by_id(user_id)
        
        if not user:
            print("❌ User not found!")
            return
        
        if user_id == admin.user_id:
            print("❌ Cannot modify your own account!")
            return
        
        print(f"\nUser: {user.username}")
        print(f"Current Status: {user.status}")
        print("\n1. Suspend")
        print("2. Activate")
        
        choice = input("\nSelect action: ").strip()
        
        if choice == "1":
            user.status = "suspended"
            update_user(user)
            print("✓ User suspended!")
        elif choice == "2":
            user.status = "active"
            update_user(user)
            print("✓ User activated!")
        else:
            print("❌ Invalid option!")
    except ValueError:
        print("❌ Invalid user ID!")

@require_role("admin")
def admin_view_logs(admin):
    """Admin: View system logs"""
    print_header("SYSTEM LOGS")
    
    try:
        with open("system.log", "r", encoding="utf-8") as f:
            logs = f.readlines()
        
        if not logs:
            print("No logs found.")
            return
        
        print("\nShowing last 20 log entries:\n")
        for log in logs[-20:]:
            print(log.strip())
    except FileNotFoundError:
        print("No log file found.")
    
    input("\nPress Enter to continue...")

@require_role("admin")
def admin_generate_reports(admin):
    """Admin: Generate reports"""
    print_header("GENERATE REPORTS")
    print_menu([
        "1. Performance Report",
        "2. Financial Report",
        "3. Back"
    ])
    
    choice = input("Select report type: ").strip()
    
    if choice == "1":
        file = generate_performance_report()
        print(f"\n✓ Performance report generated: {file}")
    elif choice == "2":
        file = generate_financial_report()
        print(f"\n✓ Financial report generated: {file}")
    elif choice == "3":
        return
    else:
        print("❌ Invalid option!")
    
    input("\nPress Enter to continue...")

# ============= TRAINER FUNCTIONS =============

@require_role("trainer")
@log_action("Record Attendance")
def trainer_record_attendance(trainer):
    """Trainer: Record member attendance"""
    print_header("RECORD MEMBER ATTENDANCE")
    
    members = get_users_by_role("member")
    if not members:
        print("No members found.")
        return
    
    print("\nActive Members:")
    for member in members:
        if member.status == "active":
            print(f"  ID: {member.user_id} - {member.username}")
    
    member_id = input("\nEnter member ID: ").strip()
    try:
        member_id = int(member_id)
        member = get_user_by_id(member_id)
        
        if not member or member.role != "member":
            print("❌ Invalid member ID!")
            return
        
        date = datetime.now().strftime("%Y-%m-%d")
        check_in = input("Check-in time (HH:MM): ").strip()
        check_out = input("Check-out time (HH:MM, or press Enter to skip): ").strip()
        
        attendance_id = get_next_id("attendance")
        attendance = Attendance(attendance_id, member_id, date, check_in, 
                               check_out if check_out else None)
        attendance.calculate_duration()
        
        add_attendance(attendance)
        print(f"\n✓ Attendance recorded for {member.username}!")
        
        if attendance.duration > 0:
            print(f"  Duration: {attendance.duration} minutes")
    except ValueError:
        print("❌ Invalid input!")

@require_role("trainer")
@log_action("Input Workout Results")
def trainer_input_workout(trainer):
    """Trainer: Input workout results"""
    print_header("INPUT WORKOUT RESULTS")
    
    members = get_users_by_role("member")
    if not members:
        print("No members found.")
        return
    
    print("\nActive Members:")
    for member in members:
        if member.status == "active":
            print(f"  ID: {member.user_id} - {member.username}")
    
    member_id = input("\nEnter member ID: ").strip()
    try:
        member_id = int(member_id)
        member = get_user_by_id(member_id)
        
        if not member or member.role != "member":
            print("❌ Invalid member ID!")
            return
        
        print("\nWorkout Types:")
        print("1. Strength Training")
        print("2. Cardio")
        print("3. Yoga/Flexibility")
        
        workout_choice = input("Select workout type: ").strip()
        workout_types = {
            "1": "Strength Training",
            "2": "Cardio",
            "3": "Yoga/Flexibility"
        }
        workout_type = workout_types.get(workout_choice, "General")
        
        metrics = {}
        
        if workout_choice == "1":
            metrics["weight"] = float(input("Weight lifted (kg): ").strip())
            metrics["reps"] = int(input("Repetitions: ").strip())
            metrics["sets"] = int(input("Sets: ").strip())
        elif workout_choice == "2":
            metrics["duration"] = float(input("Duration (minutes): ").strip())
            metrics["distance"] = float(input("Distance (km): ").strip())
        else:
            metrics["duration"] = float(input("Duration (minutes): ").strip())
        
        date = datetime.now().strftime("%Y-%m-%d")
        performance_id = get_next_id("performance")
        performance = Performance(performance_id, member_id, date, workout_type, metrics)
        score = performance.calculate_score()
        
        add_performance(performance)
        
        # Update member's total workouts and performance score
        member.total_workouts += 1
        performances = get_performance_by_member(member_id)
        avg_score = sum(p.score for p in performances) / len(performances)
        member.performance_score = round(avg_score, 2)
        update_user(member)
        
        print(f"\n✓ Workout recorded for {member.username}!")
        print(f"  Performance Score: {score}")
        print(f"  Average Score: {member.performance_score}")
    except ValueError:
        print("❌ Invalid input!")

@require_role("trainer")
def trainer_view_member_progress(trainer):
    """Trainer: View member progress"""
    print_header("VIEW MEMBER PROGRESS")
    
    member_id = input("Enter member ID: ").strip()
    try:
        member_id = int(member_id)
        member = get_user_by_id(member_id)
        
        if not member or member.role != "member":
            print("❌ Invalid member ID!")
            return
        
        print(f"\nMember: {member.username}")
        print(f"Performance Score: {member.performance_score}")
        print(f"Total Workouts: {member.total_workouts}")
        
        performances = get_performance_by_member(member_id)
        if performances:
            print(f"\nRecent Workouts ({len(performances)} total):")
            for p in performances[-5:]:
                print(f"  {p.date} - {p.workout_type} (Score: {p.score})")
        else:
            print("\nNo workout records found.")
        
        attendance = get_attendance_by_member(member_id)
        print(f"\nTotal Attendance: {len(attendance)} sessions")
    except ValueError:
        print("❌ Invalid member ID!")
    
    input("\nPress Enter to continue...")

@require_role("trainer")
def trainer_view_analytics(trainer):
    """Trainer: View performance analytics"""
    print_header("PERFORMANCE ANALYTICS")
    
    members = get_users_by_role("member")
    active_members = [m for m in members if m.status == "active"]
    
    print(f"\nTotal Active Members: {len(active_members)}")
    
    if active_members:
        avg_score = sum(m.performance_score for m in active_members) / len(active_members)
        print(f"Average Performance Score: {avg_score:.2f}")
        
        # Find top performers
        top_members = sorted(active_members, key=lambda m: m.performance_score, reverse=True)[:5]
        print("\nTop 5 Performers:")
        for i, member in enumerate(top_members, 1):
            print(f"  {i}. {member.username} - Score: {member.performance_score}")
        
        # Detect at-risk members (low activity)
        at_risk = [m for m in active_members if m.total_workouts < 3]
        if at_risk:
            print(f"\n⚠ At-Risk Members (< 3 workouts): {len(at_risk)}")
            for member in at_risk:
                print(f"  - {member.username} ({member.total_workouts} workouts)")
    
    input("\nPress Enter to continue...")

@require_role("trainer")
@log_action("Create Training Session")
def trainer_create_session(trainer):
    """Trainer: Create new training session"""
    print_header("CREATE TRAINING SESSION")
    
    session_name = input("Session Name (e.g., Morning Yoga, HIIT Training): ").strip()
    if not session_name:
        print("❌ Session name cannot be empty!")
        return
    
    date = input("Date (YYYY-MM-DD): ").strip()
    time = input("Time (HH:MM): ").strip()
    
    try:
        capacity = int(input("Maximum Capacity: ").strip())
        if capacity <= 0:
            print("❌ Capacity must be positive!")
            return
    except ValueError:
        print("❌ Invalid capacity!")
        return
    
    description = input("Description (optional): ").strip()
    
    session_id = get_next_id("session")
    session = TrainingSession(session_id, trainer.user_id, session_name, 
                             date, time, capacity, description)
    
    add_session(session)
    print(f"\n✓ Training session '{session_name}' created successfully!")
    print(f"  Date: {date} at {time}")
    print(f"  Capacity: {capacity} members")

@require_role("trainer")
def trainer_view_sessions(trainer):
    """Trainer: View own training sessions"""
    print_header("MY TRAINING SESSIONS")
    
    sessions = get_sessions_by_trainer(trainer.user_id)
    
    if not sessions:
        print("You haven't created any sessions yet.")
    else:
        print(f"\nTotal Sessions: {len(sessions)}\n")
        for session in sessions:
            print(f"ID: {session.session_id} | {session.session_name}")
            print(f"  Date: {session.date} at {session.time}")
            print(f"  Booked: {len(session.booked_members)}/{session.capacity}")
            print(f"  Available: {session.available_spots()} spots")
            
            if session.booked_members:
                print(f"  Members booked:")
                for member_id in session.booked_members:
                    member = get_user_by_id(member_id)
                    if member:
                        print(f"    - {member.username}")
            print("-" * 50)
    
    input("\nPress Enter to continue...")

# ============= MEMBER FUNCTIONS =============

@require_role("member")
def member_view_attendance(member):
    """Member: View attendance history"""
    print_header("MY ATTENDANCE HISTORY")
    
    attendance = get_attendance_by_member(member.user_id)
    
    if not attendance:
        print("No attendance records found.")
    else:
        print(f"\nTotal Sessions: {len(attendance)}\n")
        print(f"{'Date':<12} {'Check-In':<10} {'Check-Out':<10} {'Duration (min)':<15}")
        print("-" * 50)
        for record in attendance[-10:]:
            print(f"{record.date:<12} {record.check_in_time:<10} "
                  f"{record.check_out_time or 'N/A':<10} {record.duration:<15}")
    
    input("\nPress Enter to continue...")

@require_role("member")
def member_track_progress(member):
    """Member: Track fitness progress"""
    print_header("MY FITNESS PROGRESS")
    
    print(f"\nPerformance Score: {member.performance_score}")
    print(f"Total Workouts: {member.total_workouts}")
    
    performances = get_performance_by_member(member.user_id)
    
    if performances:
        print(f"\nRecent Workouts ({len(performances)} total):\n")
        print(f"{'Date':<12} {'Workout Type':<20} {'Score':<10}")
        print("-" * 45)
        for p in performances[-10:]:
            print(f"{p.date:<12} {p.workout_type:<20} {p.score:<10}")
        
        # Calculate improvement
        if len(performances) >= 2:
            recent_avg = sum(p.score for p in performances[-3:]) / min(3, len(performances[-3:]))
            old_avg = sum(p.score for p in performances[:3]) / min(3, len(performances[:3]))
            improvement = ((recent_avg - old_avg) / old_avg * 100) if old_avg > 0 else 0
            print(f"\n📈 Performance Trend: {improvement:+.1f}%")
    else:
        print("\nNo workout records found.")
    
    input("\nPress Enter to continue...")

@require_role("member")
def member_check_status(member):
    """Member: Check membership status"""
    print_header("MY MEMBERSHIP STATUS")
    
    print(f"\nUsername: {member.username}")
    print(f"Membership Type: {member.membership_type.capitalize()}")
    print(f"Status: {member.status.capitalize()}")
    print(f"Member Since: {member._created_at}")
    
    input("\nPress Enter to continue...")

@require_role("member")
def member_view_warnings(member):
    """Member: View warnings"""
    print_header("MY WARNINGS")
    
    warnings = member.get_warnings()
    
    if not warnings:
        print("\n✓ No warnings. Keep up the good work!")
    else:
        print(f"\n⚠ You have {len(warnings)} warning(s):\n")
        for i, warning in enumerate(warnings, 1):
            print(f"{i}. [{warning['date']}] {warning['message']}")
    
    input("\nPress Enter to continue...")

@require_role("member")
@log_action("Book Training Session")
def member_book_session(member):
    """Member: Book a training session"""
    print_header("BOOK TRAINING SESSION")
    
    sessions = get_available_sessions()
    
    if not sessions:
        print("No available sessions at the moment.")
        return
    
    print("\nAvailable Training Sessions:\n")
    for session in sessions:
        trainer = get_user_by_id(session.trainer_id)
        trainer_name = trainer.username if trainer else "Unknown"
        
        print(f"ID: {session.session_id} | {session.session_name}")
        print(f"  Trainer: {trainer_name}")
        print(f"  Date: {session.date} at {session.time}")
        print(f"  Available: {session.available_spots()}/{session.capacity} spots")
        if session.description:
            print(f"  Description: {session.description}")
        print("-" * 50)
    
    session_id = input("\nEnter session ID to book (or 0 to cancel): ").strip()
    try:
        session_id = int(session_id)
        if session_id == 0:
            return
        
        session = get_session_by_id(session_id)
        if not session:
            print("❌ Invalid session ID!")
            return
        
        if session.is_full():
            print("❌ This session is full!")
            return
        
        if member.user_id in session.booked_members:
            print("❌ You have already booked this session!")
            return
        
        if book_session(session_id, member.user_id):
            print(f"\n✓ Successfully booked '{session.session_name}'!")
            print(f"  Date: {session.date} at {session.time}")
            trainer = get_user_by_id(session.trainer_id)
            if trainer:
                print(f"  Trainer: {trainer.username}")
        else:
            print("❌ Failed to book session!")
    except ValueError:
        print("❌ Invalid input!")

@require_role("member")
def member_view_bookings(member):
    """Member: View booked sessions"""
    print_header("MY BOOKINGS")
    
    bookings = get_member_bookings(member.user_id)
    
    if not bookings:
        print("You haven't booked any sessions yet.")
    else:
        print(f"\nTotal Bookings: {len(bookings)}\n")
        for session in bookings:
            trainer = get_user_by_id(session.trainer_id)
            trainer_name = trainer.username if trainer else "Unknown"
            
            print(f"ID: {session.session_id} | {session.session_name}")
            print(f"  Trainer: {trainer_name}")
            print(f"  Date: {session.date} at {session.time}")
            if session.description:
                print(f"  Description: {session.description}")
            print("-" * 50)
    
    input("\nPress Enter to continue...")

@require_role("member")
@log_action("Cancel Booking")
def member_cancel_booking(member):
    """Member: Cancel a booking"""
    print_header("CANCEL BOOKING")
    
    bookings = get_member_bookings(member.user_id)
    
    if not bookings:
        print("You don't have any bookings to cancel.")
        return
    
    print("\nYour Bookings:\n")
    for session in bookings:
        trainer = get_user_by_id(session.trainer_id)
        trainer_name = trainer.username if trainer else "Unknown"
        
        print(f"ID: {session.session_id} | {session.session_name}")
        print(f"  Trainer: {trainer_name}")
        print(f"  Date: {session.date} at {session.time}")
        print("-" * 50)
    
    session_id = input("\nEnter session ID to cancel (or 0 to go back): ").strip()
    try:
        session_id = int(session_id)
        if session_id == 0:
            return
        
        session = get_session_by_id(session_id)
        if not session:
            print("❌ Invalid session ID!")
            return
        
        if member.user_id not in session.booked_members:
            print("❌ You haven't booked this session!")
            return
        
        confirm = input(f"Cancel booking for '{session.session_name}'? (yes/no): ").strip().lower()
        if confirm == "yes":
            if cancel_booking(session_id, member.user_id):
                print("\n✓ Booking cancelled successfully!")
            else:
                print("❌ Failed to cancel booking!")
        else:
            print("Cancellation aborted.")
    except ValueError:
        print("❌ Invalid input!")

# ============= MAIN MENU HANDLERS =============

def admin_menu(admin):
    """Display admin menu"""
    while True:
        print_header(f"ADMIN MENU - Welcome, {admin.username}")
        print_menu(admin.get_menu_options())
        
        choice = input("Select option: ").strip()
        
        try:
            if choice == "1":
                admin_manage_users(admin)
            elif choice == "2":
                admin_view_logs(admin)
            elif choice == "3":
                admin_generate_reports(admin)
            elif choice == "4":
                admin_view_all_users(admin)
            elif choice == "5":
                admin_suspend_activate_user(admin)
            elif choice == "6":
                print("\n👋 Logging out...")
                break
            else:
                print("❌ Invalid option!")
        except PermissionError as e:
            print(f"\n❌ {str(e)}")
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
        
        input("\nPress Enter to continue...")

def trainer_menu(trainer):
    """Display trainer menu"""
    while True:
        print_header(f"TRAINER MENU - Welcome, {trainer.username}")
        print_menu(trainer.get_menu_options())
        
        choice = input("Select option: ").strip()
        
        try:
            if choice == "1":
                trainer_record_attendance(trainer)
            elif choice == "2":
                trainer_input_workout(trainer)
            elif choice == "3":
                trainer_view_member_progress(trainer)
            elif choice == "4":
                trainer_view_analytics(trainer)
            elif choice == "5":
                trainer_create_session(trainer)
            elif choice == "6":
                trainer_view_sessions(trainer)
            elif choice == "7":
                print("\n👋 Logging out...")
                break
            else:
                print("❌ Invalid option!")
        except PermissionError as e:
            print(f"\n❌ {str(e)}")
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
        
        input("\nPress Enter to continue...")

def member_menu(member):
    """Display member menu"""
    while True:
        print_header(f"MEMBER MENU - Welcome, {member.username}")
        print_menu(member.get_menu_options())
        
        choice = input("Select option: ").strip()
        
        try:
            if choice == "1":
                member_view_attendance(member)
            elif choice == "2":
                member_track_progress(member)
            elif choice == "3":
                member_check_status(member)
            elif choice == "4":
                member_view_warnings(member)
            elif choice == "5":
                member_book_session(member)
            elif choice == "6":
                member_view_bookings(member)
            elif choice == "7":
                member_cancel_booking(member)
            elif choice == "8":
                print("\n👋 Logging out...")
                break
            else:
                print("❌ Invalid option!")
        except PermissionError as e:
            print(f"\n❌ {str(e)}")
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
        
        input("\nPress Enter to continue...")

def main_menu():
    """Main application entry point"""
    while True:
        clear_screen()
        user = authenticate_user()
        
        if user:
            if user.role == "admin":
                admin_menu(user)
            elif user.role == "trainer":
                trainer_menu(user)
            elif user.role == "member":
                member_menu(user)
        
        retry = input("\nReturn to login? (yes/no): ").strip().lower()
        if retry != "yes":
            print("\n👋 Thank you for using Fitness Club Management System!")
            break
