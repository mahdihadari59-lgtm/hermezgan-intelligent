# هرمزگان هوشمند (Hermezgan Intelligent / HDP)

سیستم دانش‌گراف هوشمند شهر بندرعباس — پلتفرم هوشمند شهری برای استان هرمزگان، شامل موتور جستجوی دانش، گراف دانش، سیستم مسیریابی و ترافیک، تشخیص گویش بندری، و دستیار هوش مصنوعی مکالمه‌ای.

> **مرجع واحد پروژه:** اجرای فعال از `backend/` و `frontend/` انجام
> می‌شود؛ موتور چت مرجع `backend/hdp_ai_v6_dual.py` است. پوشه‌های نسخه‌ای،
> بکاپ و `hdp-local-rag/` آرشیوی و خارج از مسیر اجرا هستند. جزئیات در
> [`docs/SOURCE_OF_TRUTH.md`](docs/SOURCE_OF_TRUTH.md).

## ⚙️ ویژگی‌های اصلی

- **Copilot Gateway** — پردازش هوشمند پیام با تشخیص نیت (Intent Detection) و جستجو در ۱۰۵+ جدول پایگاه‌داده (بیش از ۵۶۰ هزار رکورد)
- **موتور دانش‌گراف** — جستجوی ترکیبی (Knowledge + Graph + Vector) با پشتیبانی از FTS5
- **پردازش بندری** — پردازش و جستجوی واژگان بندری از پایگاه داده محلی در مسیر چت
- **تشخیص گفتار (Voice/STT)** — تبدیل گفتار به متن آفلاین با Vosk، ترکیب‌شده با پردازش گویش بندری
- **دستیار هوش مصنوعی** — یکپارچه با Gemini API برای پاسخ‌گویی مکالمه‌ای
- **سیستم مسیریابی و ترافیک** — اطلاعات جاده‌ها، نقاط حادثه‌خیز، دوربین‌ها، و وضعیت ترافیک زنده
- **گردشگری و POI** — جستجوی جاذبه‌های گردشگری، غذا، هتل، و نقاط مورد علاقه
- **TTS** — تبدیل متن به گفتار با ElevenLabs

## 🏗️ معماری و پشته‌ی فناوری

- **بک‌اند:** Python (FastAPI) + Pydantic v2
- **پایگاه‌داده:** SQLite (معماری چند-دیتابیسی: core, graph, knowledge, geo, media, events, search, vector)
- **فرانت‌اند:** React + Vite؛ Zustand و Redux Toolkit
- **محیط اجرا:** Termux (Android/aarch64) — offline-first، بدون وابستگی اجباری به سرویس‌های ابری
- **هوش مصنوعی:** Google Gemini API (مدل: `gemini-flash-latest`)
- **تشخیص گفتار:** Vosk (آفلاین)
- **تبدیل متن به گفتار:** ElevenLabs API

## 📂 ساختار مرجع پروژه

```
hermezgan-intelligent/
├── backend/app/main.py          # تنها ورودی FastAPI
├── backend/app/api/chat.py      # POST /api/v1/chat
├── backend/hdp_ai_v6_dual.py    # موتور مرجع دانش و پردازش بندری
├── backend/app/services/        # منطق سرویس و یکپارچه‌سازی دانش
├── frontend/                    # برنامه وب React
├── database/                    # طرح‌ها و مهاجرت‌های پایگاه داده
├── scripts/                     # ابزارهای ورود داده و نگهداری
└── docs/SOURCE_OF_TRUTH.md      # مالکیت مسیرها و آرشیوها
```

## 🚀 نصب و راه‌اندازی

### پیش‌نیازها

#### روی Linux/macOS/Windows (WSL):
```bash
# Python 3.10+
python --version

# Node.js 18+
node --version

# Git
git --version
```

#### روی Termux (Android):
```bash
pkg install python nodejs git

# اختیاری برای تکمیل‌تر:
pkg install build-essential
```

### گام‌های نصب

#### 1️⃣ کلون مخزن
```bash
cd ~
git clone https://github.com/mahdihadari59-lgtm/hermezgan-intelligent.git
cd hermezgan-intelligent
```

#### 2️⃣ تنظیم متغیرهای محیطی
```bash
# کپی فایل نمونه
cp .env.example .env

# ویرایش با ویرایشگر دلخواه
nano .env
```

**متغیرهای ضروری:**
```env
# Database
HDP_DB_PATH=~/hormozgan_geo_project/hormozgan_data/hormozgan_master_final.db

# Gemini AI
GEMINI_API_KEY=your_gemini_api_key_here

# ElevenLabs TTS
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here

# API Configuration
API_PORT=8000
PYTHONPATH=.
```

مسیر واحد پایگاه دانش SQLite برابر با
`~/hormozgan_geo_project/hormozgan_data/hormozgan_master_final.db` است.
متغیر `HDP_DB_PATH` برای محیط‌های دیگر قابل override است؛ مقدار `~` هنگام
بارگذاری تنظیمات به مسیر home کاربر گسترش می‌یابد. برای بازکردن همان فایل:

```bash
sqlite3 ~/hormozgan_geo_project/hormozgan_data/hormozgan_master_final.db
```

⚠️ **هرگز کلیدهای API را در چت یا کامیت‌های گیت به اشتراک نگذارید!**

#### 3️⃣ نصب مستقیم وابستگی‌ها

```bash
bash install.sh
```

این فرمان محیط مجازی Python را در `backend/.venv` می‌سازد، وابستگی‌های
قفل‌شدهٔ فرانت‌اند را نصب می‌کند و از مسیرهای آرشیوی عبور نمی‌کند.

#### 4️⃣ اجرای API (مسیر مرجع)

```bash
npm start
```

API روی `http://localhost:8000` بالا می‌آید.
مستندات تعاملی API در `http://localhost:8000/docs` قابل مشاهده است.

#### 5️⃣ اجرای فرانت‌اند (در ترمینال دوم)
```bash
npm start --prefix frontend
```

فرانت‌اند روی `http://localhost:3000` بالا می‌آید.

## 🐳 راه‌اندازی با Docker

فایل‌های Compose باقی‌مانده برای توپولوژی‌های قدیمی/جایگزین هستند و با
profile برابر `retired` غیرفعال شده‌اند؛ از مسیر مرجع بالا استفاده کنید.

## 📡 اندپوینت‌های کلیدی

| مسیر | توضیح |
|------|--------|
| `GET /api/v1/health/` | بررسی سلامت سرویس |
| `GET /api/v1/traffic/` | وضعیت ترافیک |
| `POST /api/v1/chat` | مسیر مرجع پردازش پیام |
| `GET /api/v1/copilot/health` | سلامت دیتابیس Copilot |
| `POST /api/v1/ai/chat` | چت با دستیار Gemini |
| `GET /api/v1/ai/status` | وضعیت سرویس Gemini |
| `GET /api/v1/tts/status` | وضعیت سرویس TTS |
| `POST /api/v1/voice/recognize` | تبدیل گفتار به متن (Vosk) |
| `GET /api/v1/voice/status` | وضعیت تشخیص گفتار |

## 🧪 تست و اعتبارسنجی

گردش‌کار CI در هر `push` و `pull request` به شاخهٔ `main` اجرا می‌شود:
تست‌های smoke بک‌اند، کامپایل کد Python و build تولیدی فرانت‌اند اصلی و
برنامهٔ Neshan را بررسی می‌کند. نتیجهٔ هر اجرا در تب **Actions** و خلاصهٔ
موفقیت buildها در Summary همان اجرا ثبت می‌شود.

```bash
# بررسی بک‌اند (از ریشهٔ مخزن)
PYTHONPATH=backend python -m pytest \
  backend/tests/api/test_auth_api.py \
  backend/tests/api/test_cameras_api.py \
  backend/tests/api/test_chat_api.py \
  backend/tests/api/test_locations_api.py \
  backend/tests/integration/test_chat_flow.py \
  backend/tests/integration/test_database_path.py \
  backend/tests/test_bandari_url.py \
  -q --tb=short

# build فرانت‌اند
npm ci --prefix frontend
npm run build --prefix frontend

# build برنامهٔ Neshan
npm ci --prefix neshan-business-finder
npm run build --prefix neshan-business-finder
```

### آخرین نتیجهٔ ثبت‌شده

| بررسی | نتیجه |
|---|---|
| تست‌های smoke بک‌اند منتخب | موفق — ۸ تست |
| Build تولیدی فرانت‌اند | موفق |
| Build تولیدی Neshan | موفق |
| کامپایل کد بک‌اند با `compileall` | موفق |

این نتایج محلی در ۲۰۲۶-۱۲-۲۹ اجرا شده‌اند؛ نتیجهٔ CI پس از push یا pull request
در GitHub Actions ثبت می‌شود. کل مجموعهٔ قدیمی `pytest tests/` هنوز موفق اعلام
نشده است و چند تست آن به دیتابیس/وابستگی‌های خارج از محیط و مسیرهای قدیمی وابسته‌اند.

## 🐞 عیب‌یابی رایج

### ❌ خطا: `ModuleNotFoundError: No module named 'app'`
**راه‌حل:** از ریشه مخزن، مسیر مرجع را اجرا کنید:
```bash
npm start
```

### ❌ خطا: `SyntaxError` در ابتدای فایل
**راه‌حل:** معمولاً خط جداکننده ناقص است. خط اول فایل را بررسی و حذف کنید.

### ❌ خطا: نشانه‌های `<<<<<<<`, `=======`, `>>>>>>>`
**راه‌حل:** تعارض‌های `git stash` حل‌نشده:
```bash
# پیدا کردن فایل‌های آلوده
git diff --name-only --diff-filter=U

# حل دستی و commit
git add .
git commit -m "resolve merge conflicts"
```

### ❌ خطا: `models/gemini-1.5-flash is not found`
**راه‌حل:** مدل‌های قدیمی Gemini توسط Google از رده خارج می‌شوند:
```bash
# بررسی مدل‌های فعال
export GOOGLE_API_KEY=your_key
curl -s "https://generativelanguage.googleapis.com/v1beta/models?key=${GOOGLE_API_KEY}" | jq '.models[].name'
```
سپس در `backend/app/api/v1/gemini.py` نام مدل را به‌روزرسانی کنید (پیشنهاد: `gemini-flash-latest`).

### ❌ خطا: `Port 8000 already in use`
**راه‌حل:**
```bash
# پیدا کردن فرایند اشغال‌کننده
lsof -i :8000
# یا در Termux:
netstat -tulpn | grep 8000

# کشتن فرایند
kill -9 <PID>
```

### ❌ خطا: `Database locked`
**راه‌حل:**
```bash
# حذف lock file
rm hermozgan_master_final.db-journal

# یا بازراه‌اندازی سرویس با Ctrl+C و:
npm start
```

### ❌ خطا: `npm ci` lock file ناسازگار
**راه‌حل:**
```bash
cd frontend
npm install
```

## 📊 پایگاه‌داده

### جداول اصلی
- `users` — اطلاعات کاربران
- `entities` — نهادهای دانش‌گراف (مکان، شخص، سازمان، ...)
- `relations` — روابط بین نهادها
- `knowledge_items` — موارد دانشی
- `traffic_events` — رویدادهای ترافیکی
- `pois` — نقاط مورد علاقه (Places of Interest)

### بکاپ‌گیری
```bash
# بکاپ دیتابیس
sqlite3 hermozgan_master_final.db ".dump" > backup_$(date +%Y%m%d_%H%M%S).sql

# بازگردانی بکاپ
sqlite3 hermozgan_master_final.db < backup_20260826_120000.sql
```

## 🔐 امنیت

- ✅ استفاده از `.env` برای متغیرهای حساس
- ✅ سرویس CORS محدود
- ✅ Validation تمام Input‌ها با Pydantic v2
- ✅ Hash Password با bcrypt
- ✅ استفاده از HTTPS برای ارتباطات تولیدی

## 📝 CHANGELOG

مشاهده تغییرات در: [CHANGELOG.md](docs/CHANGELOG.md)

### نسخه‌های اخیر
- **v2.1.3** (2026-08-06) — Docker، CI/CD، مستندات کامل
- **v2.1.1** (2026-08-25) — Pre-release
- **v1.0.1** (2026-08-03) — LFS support، بکاپ اطلاعات بندرعباس
- **v1.0.0** (2026-08-03) — اولین انتشار پایدار

## 🤝 مشارکت

برای مشارکت:
1. Fork کنید
2. Branch جدید بسازید: `git checkout -b feature/amazing-feature`
3. تغییرات ��ود را Commit کنید: `git commit -m 'feat: add amazing feature'`
4. Push کنید: `git push origin feature/amazing-feature`
5. Pull Request باز کنید

## 📄 لیسانس

این پروژه تحت لیسانس MIT منتشر شده است.
برای جزئیات: [LICENSE](LICENSE)

## 📧 تماس

- **نویسنده:** mahdihadari59-lgtm
- **ایمیل:** mahdihadari59@gmail.com
- **GitHub:** [@mahdihadari59-lgtm](https://github.com/mahdihadari59-lgtm)
- **Issues:** [گزارش مشکل](https://github.com/mahdihadari59-lgtm/hermezgan-intelligent/issues)

## 🎯 راه‌پیمایی آینده

- [ ] پوشش تست 85%+
- [ ] اپلیکیشن موبایل کامل (React Native)
- [ ] داشبورد مدیریتی
- [ ] Monitoring و Logging سطح تولید
- [ ] پشتیبانی از چند زبان اضافی

---

**ساخته‌شده با ❤️ برای استان هرمزگان**
