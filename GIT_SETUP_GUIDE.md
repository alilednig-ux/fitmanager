# GitHub'ga Push Qilish Yo'riqnomasi

## 1. Git O'rnatish

### Windows uchun:
1. **Git yuklab oling**: https://git-scm.com/download/win
2. O'rnatish paytida barcha default sozlamalarni qoldiring
3. O'rnatgandan keyin terminalni yoping va qayta oching

### Yoki Winget orqali:
```powershell
winget install Git.Git
```

## 2. Git Konfiguratsiya

Terminal/PowerShell'da bajaring:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## 3. Loyihani GitHub'ga Push Qilish

### Qadamlar:

#### 1. Git repositoriyasini initialize qiling:
```bash
git init
```

#### 2. Barcha fayllarni staging'ga qo'shing:
```bash
git add .
```

#### 3. Birinchi commit qiling:
```bash
git commit -m "Initial commit: Fitness Club Management System"
```

#### 4. GitHub remote qo'shing:
```bash
git remote add origin https://github.com/alilednig-ux/fitnesManagement.git
```

#### 5. Branch nomini main ga o'zgartiring (agar kerak bo'lsa):
```bash
git branch -M main
```

#### 6. GitHub'ga push qiling:
```bash
git push -u origin main
```

## 4. To'liq Komandalar Ketma-ketligi

Loyiha papkasida (fitness_club_system) quyidagi komandalarni ketma-ket bajaring:

```bash
# 1. Git initialize
git init

# 2. Barcha fayllarni qo'shish
git add .

# 3. Commit
git commit -m "Initial commit: Fitness Club Management System with booking feature"

# 4. Remote qo'shish
git remote add origin https://github.com/alilednig-ux/fitnesManagement.git

# 5. Branch nomini o'zgartirish
git branch -M main

# 6. Push qilish
git push -u origin main
```

## 5. Agar GitHub'da Repository Mavjud Bo'lsa

Agar repository allaqachon mavjud bo'lsa va ichida fayllar bo'lsa:

```bash
# Force push (ehtiyot bo'ling - mavjud fayllarni o'chiradi)
git push -u origin main --force

# Yoki merge qilish
git pull origin main --allow-unrelated-histories
git push -u origin main
```

## 6. Keyingi O'zgarishlar Uchun

Kelajakda o'zgarishlar qilganingizda:

```bash
# 1. O'zgarishlarni ko'rish
git status

# 2. Fayllarni qo'shish
git add .

# 3. Commit
git commit -m "Description of changes"

# 4. Push
git push
```

## 7. Foydali Git Komandalar

```bash
# Status ko'rish
git status

# Commit history
git log

# Remote ko'rish
git remote -v

# Branch ko'rish
git branch

# O'zgarishlarni ko'rish
git diff
```

## 8. GitHub Authentication

Agar parol so'ralsa:

### Option 1: Personal Access Token (Recommended)
1. GitHub'ga kiring
2. Settings → Developer settings → Personal access tokens → Tokens (classic)
3. "Generate new token" bosing
4. Scope: `repo` ni belgilang
5. Token yarating va saqlang
6. Push qilganda parol o'rniga token kiriting

### Option 2: GitHub CLI
```bash
# GitHub CLI o'rnatish
winget install GitHub.cli

# Login qilish
gh auth login
```

## 9. .gitignore Fayli

`.gitignore` fayli allaqachon yaratilgan. U quyidagi fayllarni ignore qiladi:
- `__pycache__/` - Python cache
- `data.json` - User data (privacy)
- `system.log` - Log files
- `.vscode/` - IDE settings

## 10. Troubleshooting

### Agar "git" command not found:
- Git o'rnatilganligini tekshiring
- Terminal/PowerShell'ni qayta oching
- PATH'ga qo'shilganligini tekshiring

### Agar authentication xatosi:
- Personal Access Token ishlating
- Yoki GitHub CLI orqali login qiling

### Agar "remote already exists":
```bash
git remote remove origin
git remote add origin https://github.com/alilednig-ux/fitnesManagement.git
```

## 11. Loyiha Strukturasi GitHub'da

```
fitnesManagement/
├── main.py
├── models.py
├── storage.py
├── decorators.py
├── ui.py
├── README.md
├── DESIGN_DOCUMENTATION.md
├── PARADIGMS_ANALYSIS.md
├── TESTING_GUIDE.md
├── NEW_FEATURES_GUIDE.md
├── .gitignore
├── performance_report.txt
└── financial_report.txt
```

## 12. README.md GitHub'da

README.md fayli GitHub'da avtomatik ko'rsatiladi va loyihangizni professional ko'rinishga keltiradi!

---

## Qisqa Yo'l (Copy-Paste)

```bash
git init
git add .
git commit -m "Initial commit: Fitness Club Management System"
git remote add origin https://github.com/alilednig-ux/fitnesManagement.git
git branch -M main
git push -u origin main
```

---

Omad! 🚀
