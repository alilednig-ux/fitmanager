
from abc import ABC, abstractmethod
from datetime import datetime

class User(ABC):
    """Abstract base class for all users"""
    def __init__(self, user_id, username, password, role, status="active"):
        self._user_id = user_id
        self._username = username
        self._password = password
        self._role = role
        self._status = status
        self._created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def user_id(self):
        return self._user_id
    
    @property
    def username(self):
        return self._username
    
    @property
    def role(self):
        return self._role
    
    @property
    def status(self):
        return self._status
    
    @status.setter
    def status(self, value):
        self._status = value

    def check_password(self, password):
        return self._password == password

    @abstractmethod
    def get_menu_options(self):
        """Returns role-specific menu options"""
        pass

    def to_dict(self):
        """Convert user to dictionary for storage"""
        return {
            "user_id": self._user_id,
            "username": self._username,
            "password": self._password,
            "role": self._role,
            "status": self._status,
            "created_at": self._created_at
        }


class Admin(User):
    """Admin user with management privileges"""
    def __init__(self, user_id, username, password, status="active"):
        super().__init__(user_id, username, password, "admin", status)

    def get_menu_options(self):
        return [
            "1. Manage Users",
            "2. View System Logs",
            "3. Generate Reports",
            "4. View All Members",
            "5. Suspend/Activate User",
            "6. Logout"
        ]


class Trainer(User):
    """Trainer user with attendance and performance tracking"""
    def __init__(self, user_id, username, password, status="active"):
        super().__init__(user_id, username, password, "trainer", status)

    def get_menu_options(self):
        return [
            "1. Record Member Attendance",
            "2. Input Workout Results",
            "3. View Member Progress",
            "4. View Performance Analytics",
            "5. Create Training Session",
            "6. View My Sessions",
            "7. Logout"
        ]


class Member(User):
    """Member user with personal tracking"""
    def __init__(self, user_id, username, password, membership_type="basic", status="active"):
        super().__init__(user_id, username, password, "member", status)
        self._membership_type = membership_type
        self._performance_score = 0.0
        self._total_workouts = 0
        self._warnings = []

    @property
    def membership_type(self):
        return self._membership_type
    
    @property
    def performance_score(self):
        return self._performance_score
    
    @performance_score.setter
    def performance_score(self, value):
        self._performance_score = value

    @property
    def total_workouts(self):
        return self._total_workouts
    
    @total_workouts.setter
    def total_workouts(self, value):
        self._total_workouts = value

    def add_warning(self, warning):
        self._warnings.append({
            "message": warning,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    def get_warnings(self):
        return self._warnings

    def get_menu_options(self):
        return [
            "1. View Attendance History",
            "2. Track Fitness Progress",
            "3. Check Membership Status",
            "4. View Warnings",
            "5. Book Training Session",
            "6. View My Bookings",
            "7. Cancel Booking",
            "8. Logout"
        ]

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "membership_type": self._membership_type,
            "performance_score": self._performance_score,
            "total_workouts": self._total_workouts,
            "warnings": self._warnings
        })
        return data


class Attendance:
    """Attendance record for members"""
    def __init__(self, attendance_id, member_id, date, check_in_time, check_out_time=None):
        self.attendance_id = attendance_id
        self.member_id = member_id
        self.date = date
        self.check_in_time = check_in_time
        self.check_out_time = check_out_time
        self.duration = 0

    def calculate_duration(self):
        """Calculate workout duration in minutes"""
        if self.check_out_time:
            try:
                check_in = datetime.strptime(self.check_in_time, "%H:%M")
                check_out = datetime.strptime(self.check_out_time, "%H:%M")
                self.duration = (check_out - check_in).seconds // 60
            except:
                self.duration = 0
        return self.duration

    def to_dict(self):
        return {
            "attendance_id": self.attendance_id,
            "member_id": self.member_id,
            "date": self.date,
            "check_in_time": self.check_in_time,
            "check_out_time": self.check_out_time,
            "duration": self.duration
        }


class Performance:
    """Performance record for workout results"""
    def __init__(self, performance_id, member_id, date, workout_type, metrics):
        self.performance_id = performance_id
        self.member_id = member_id
        self.date = date
        self.workout_type = workout_type
        self.metrics = metrics  # Dictionary: {"weight": 50, "reps": 10, "sets": 3}
        self.score = 0

    def calculate_score(self):
        """Calculate performance score based on workout metrics"""
        # Simple scoring algorithm
        score = 0
        if "weight" in self.metrics:
            score += self.metrics["weight"] * 0.5
        if "reps" in self.metrics:
            score += self.metrics["reps"] * 2
        if "sets" in self.metrics:
            score += self.metrics["sets"] * 5
        if "duration" in self.metrics:
            score += self.metrics["duration"] * 0.3
        
        self.score = round(score, 2)
        return self.score

    def to_dict(self):
        return {
            "performance_id": self.performance_id,
            "member_id": self.member_id,
            "date": self.date,
            "workout_type": self.workout_type,
            "metrics": self.metrics,
            "score": self.score
        }


class TrainingSession:
    """Training session/class that members can book"""
    def __init__(self, session_id, trainer_id, session_name, date, time, capacity, description=""):
        self.session_id = session_id
        self.trainer_id = trainer_id
        self.session_name = session_name
        self.date = date
        self.time = time
        self.capacity = capacity
        self.description = description
        self.booked_members = []

    def add_booking(self, member_id):
        """Add member to session"""
        if len(self.booked_members) < self.capacity:
            if member_id not in self.booked_members:
                self.booked_members.append(member_id)
                return True
        return False

    def remove_booking(self, member_id):
        """Remove member from session"""
        if member_id in self.booked_members:
            self.booked_members.remove(member_id)
            return True
        return False

    def is_full(self):
        """Check if session is full"""
        return len(self.booked_members) >= self.capacity

    def available_spots(self):
        """Get number of available spots"""
        return self.capacity - len(self.booked_members)

    def to_dict(self):
        return {
            "session_id": self.session_id,
            "trainer_id": self.trainer_id,
            "session_name": self.session_name,
            "date": self.date,
            "time": self.time,
            "capacity": self.capacity,
            "description": self.description,
            "booked_members": self.booked_members
        }
