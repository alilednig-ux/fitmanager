# New Features Guide - Training Session Booking System

## 🎉 Yangi Qo'shilgan Funksiyalar

### Trainer uchun yangi imkoniyatlar:

#### 5. Create Training Session
Trener o'z mashg'ulotlarini yaratishi mumkin:
- Session nomi (masalan: "Morning Yoga", "HIIT Training")
- Sana va vaqt
- Maksimal sig'im (necha kishi qatnashishi mumkin)
- Tavsif (optional)

**Misol:**
```
Session Name: Morning Yoga
Date: 2024-12-25
Time: 08:00
Maximum Capacity: 15
Description: Relaxing yoga session for beginners
```

#### 6. View My Sessions
Trener o'z yaratgan barcha sessionlarni ko'rishi mumkin:
- Qancha member yozilgan
- Qancha joy bo'sh
- Qaysi memberlar yozilgan

---

### Member uchun yangi imkoniyatlar:

#### 5. Book Training Session
Member mavjud sessionlarga yozilishi mumkin:
- Barcha mavjud sessionlarni ko'rish
- Trener nomini ko'rish
- Sana va vaqtni ko'rish
- Bo'sh joylar sonini ko'rish
- Session ID orqali yozilish

**Qanday ishlaydi:**
1. "5. Book Training Session" ni tanlang
2. Mavjud sessionlar ro'yxati ko'rsatiladi
3. Session ID ni kiriting
4. Tasdiqlash xabari keladi

#### 6. View My Bookings
Member o'zi yozilgan barcha sessionlarni ko'rishi mumkin:
- Session nomi
- Trener nomi
- Sana va vaqt
- Tavsif

#### 7. Cancel Booking
Member yozilishni bekor qilishi mumkin:
- O'z bookinglarini ko'rish
- Session ID ni tanlash
- Tasdiqlash
- Bekor qilish

---

## Test Qilish Uchun Yo'riqnoma

### 1. Trainer sifatida session yaratish:

```
Login: samish / password
Menu: 5. Create Training Session

Session Name: HIIT Workout
Date: 2024-12-20
Time: 18:00
Maximum Capacity: 10
Description: High intensity interval training
```

### 2. Member sifatida yozilish:

```
Login: user / password
Menu: 5. Book Training Session

Available sessions ko'rsatiladi
Session ID: 1 (masalan)
✓ Successfully booked!
```

### 3. Member bookinglarini ko'rish:

```
Menu: 6. View My Bookings
Barcha yozilgan sessionlar ko'rsatiladi
```

### 4. Booking bekor qilish:

```
Menu: 7. Cancel Booking
Session ID: 1
Confirm: yes
✓ Booking cancelled!
```

### 5. Trainer sessionlarini ko'rish:

```
Login: samish / password
Menu: 6. View My Sessions

Barcha yaratgan sessionlar ko'rsatiladi
Har bir sessionda qaysi memberlar yozilgan ko'rsatiladi
```

---

## Yangi Class va Funksiyalar

### TrainingSession Class (models.py)
```python
class TrainingSession:
    - session_id
    - trainer_id
    - session_name
    - date
    - time
    - capacity
    - description
    - booked_members[]
    
    Methods:
    - add_booking(member_id)
    - remove_booking(member_id)
    - is_full()
    - available_spots()
```

### Storage Functions (storage.py)
- `add_session()` - Session yaratish
- `get_all_sessions()` - Barcha sessionlar
- `get_sessions_by_trainer()` - Trainer sessionlari
- `get_available_sessions()` - Bo'sh sessionlar
- `book_session()` - Yozilish
- `cancel_booking()` - Bekor qilish
- `get_member_bookings()` - Member bookings

### UI Functions (ui.py)

**Trainer:**
- `trainer_create_session()` - Session yaratish
- `trainer_view_sessions()` - Sessionlarni ko'rish

**Member:**
- `member_book_session()` - Yozilish
- `member_view_bookings()` - Bookinglarni ko'rish
- `member_cancel_booking()` - Bekor qilish

---

## Algoritm: Session Booking

```
FUNCTION book_session(session_id, member_id):
    session = get_session_by_id(session_id)
    
    IF session is NULL:
        RETURN False
    
    IF session.is_full():
        RETURN False
    
    IF member_id already in session.booked_members:
        RETURN False
    
    session.add_booking(member_id)
    update_session(session)
    log_action("Member booked session")
    
    RETURN True
END FUNCTION
```

---

## Data Structure

### JSON Format:
```json
{
    "sessions": [
        {
            "session_id": 1,
            "trainer_id": 2,
            "session_name": "Morning Yoga",
            "date": "2024-12-20",
            "time": "08:00",
            "capacity": 15,
            "description": "Relaxing yoga",
            "booked_members": [3, 4, 5]
        }
    ]
}
```

---

## Benefits (Afzalliklar)

### Assignment uchun:
✅ **Bonus Feature** - Qo'shimcha funksionallik
✅ **OOP Principles** - Yangi class (TrainingSession)
✅ **Algorithms** - Booking algorithm, capacity check
✅ **Data Management** - Session storage va retrieval
✅ **User Interaction** - Member-Trainer interaction
✅ **Business Logic** - Capacity management, booking rules

### Real-world Application:
✅ Member o'zi mashg'ulotga yozilishi mumkin
✅ Trainer o'z jadvalini boshqarishi mumkin
✅ Avtomatik capacity tracking
✅ Booking history
✅ Flexible cancellation

---

## Testing Checklist

- [ ] Trainer session yarata oladi
- [ ] Member mavjud sessionlarni ko'ra oladi
- [ ] Member sessionga yozila oladi
- [ ] Full session ga yozilish rad etiladi
- [ ] Member o'z bookinglarini ko'ra oladi
- [ ] Member booking bekor qila oladi
- [ ] Trainer o'z sessionlarini ko'ra oladi
- [ ] Trainer yozilgan memberlarni ko'ra oladi
- [ ] System log barcha actionlarni yozadi
- [ ] Data JSON da to'g'ri saqlanadi

---

## Qo'shimcha Imkoniyatlar (Future Enhancement)

1. **Session Ratings** - Memberlar sessionga baho berishi
2. **Recurring Sessions** - Har hafta takrorlanuvchi sessionlar
3. **Waitlist** - Full sessionlar uchun navbat
4. **Notifications** - Session eslatmalari
5. **Session History** - O'tgan sessionlar tarixi
6. **Trainer Specialization** - Trener mutaxassisligi
7. **Member Preferences** - Member sevimli sessionlari

---

## Xulosa

Bu yangi funksiyalar sizning assignmentingizni yanada professional va to'liq qiladi. Real fitness club dasturlariga o'xshash funksionallik qo'shildi!

**Endi dastur:**
- ✅ Member self-service (o'zi yozilish)
- ✅ Trainer schedule management
- ✅ Automated capacity tracking
- ✅ Complete booking system
- ✅ Professional fitness club features

Omad! 🚀
