# Testing Guide - Fitness Club Management System

## Quick Start Testing

### Step 1: Login as Admin
```
Username: admin
Password: admin123
```

### Step 2: Create Test Users

#### Create a Trainer:
1. Select "1. Manage Users"
2. Select "1. Create New User"
3. Username: `trainer1`
4. Password: `trainer123`
5. Role: `2` (Trainer)

#### Create Members:
1. Select "1. Manage Users"
2. Select "1. Create New User"
3. Username: `member1`
4. Password: `member123`
5. Role: `3` (Member)
6. Membership: `1` (Basic)

Repeat for `member2` with Premium membership.

### Step 3: Test Trainer Functions

Login as trainer1:
```
Username: trainer1
Password: trainer123
```

#### Record Attendance:
1. Select "1. Record Member Attendance"
2. Enter member ID (check from admin view)
3. Check-in time: `09:00`
4. Check-out time: `10:30`

#### Input Workout Results:
1. Select "2. Input Workout Results"
2. Enter member ID
3. Select workout type: `1` (Strength Training)
4. Weight: `50`
5. Reps: `10`
6. Sets: `3`

### Step 4: Test Member Functions

Login as member1:
```
Username: member1
Password: member123
```

1. View Attendance History
2. Track Fitness Progress
3. Check Membership Status

### Step 5: Test Admin Reports

Login as admin again:
1. Select "3. Generate Reports"
2. Generate Performance Report
3. Generate Financial Report
4. Check generated files in project folder

## Testing Checklist

### OOP Features:
- [x] Abstract base class (User)
- [x] Inheritance (Admin, Trainer, Member)
- [x] Encapsulation (private attributes)
- [x] Polymorphism (role-specific menus)

### Decorators:
- [x] @require_role - Access control
- [x] @log_action - System logging

### Algorithms:
- [x] Performance score calculation
- [x] At-risk member detection
- [x] Attendance duration calculation
- [x] Performance trend analysis

### Error Handling:
- [x] Invalid login credentials
- [x] Invalid menu options
- [x] Invalid user IDs
- [x] Permission violations
- [x] File operations

### Data Persistence:
- [x] JSON file storage
- [x] System logs
- [x] Generated reports

## Expected Outputs

### Files Created:
1. `data.json` - System data
2. `system.log` - Activity logs
3. `performance_report.txt` - Performance report
4. `financial_report.txt` - Financial report

### Console Outputs:
- Formatted menus
- Success/error messages
- Data tables
- Progress indicators

## Common Test Scenarios

### Scenario 1: New Member Onboarding
1. Admin creates member account
2. Trainer records first attendance
3. Trainer inputs first workout
4. Member views their progress

### Scenario 2: Performance Tracking
1. Trainer inputs multiple workouts for a member
2. System calculates performance score
3. Member views progress trend
4. Trainer views analytics

### Scenario 3: Access Control
1. Try accessing admin functions as member (should fail)
2. Try accessing trainer functions as member (should fail)
3. Check system logs for access violations

### Scenario 4: Report Generation
1. Admin generates performance report
2. Admin generates financial report
3. Verify report files are created
4. Check report content accuracy

## Debugging Tips

### If login fails:
- Check `data.json` exists
- Verify default admin account is present
- Check password spelling

### If data doesn't save:
- Check file permissions
- Verify JSON format in `data.json`
- Check system logs for errors

### If decorators don't work:
- Verify user role matches required role
- Check system logs for access violations
- Ensure user object is passed correctly

## Performance Metrics to Verify

### Performance Score Calculation:
```
Example: Strength Training
Weight: 50kg, Reps: 10, Sets: 3
Score = (50 × 0.5) + (10 × 2) + (3 × 5) = 25 + 20 + 15 = 60
```

### At-Risk Detection:
- Members with < 3 workouts should appear in analytics
- Check trainer analytics view

### Attendance Duration:
```
Check-in: 09:00, Check-out: 10:30
Duration: 90 minutes
```

## System Log Verification

Check `system.log` for:
- User login events
- Action executions
- Access violations
- Data modifications
- Report generations

## Report Content Verification

### Performance Report Should Include:
- Member username and ID
- Performance score
- Total workouts
- Attendance count

### Financial Report Should Include:
- Total active members
- Estimated monthly revenue
- Breakdown by membership type

## Edge Cases to Test

1. **Empty Data**: Fresh system with only admin
2. **Suspended User**: Try logging in with suspended account
3. **Invalid Input**: Enter text where numbers expected
4. **Self-Modification**: Admin trying to delete own account
5. **Missing Files**: Delete data.json and restart

## Success Criteria

✓ All three roles can login and access their menus
✓ Decorators enforce access control
✓ Data persists across sessions
✓ Reports generate correctly
✓ System logs all activities
✓ Performance scores calculate accurately
✓ At-risk members are detected
✓ Error handling works properly
