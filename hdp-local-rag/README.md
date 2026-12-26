# 🧠 HDP Local RAG

> **آرشیو، خارج از سرویس:** این پوشه یک snapshot تاریخی است و دیگر مسیر
> پشتیبانی‌شده یا قابل اجرا نیست. برای توسعه و اجرای پروژه فقط از ریشه مخزن
> استفاده کنید؛ مرجع مسیرها در [`../docs/SOURCE_OF_TRUTH.md`](../docs/SOURCE_OF_TRUTH.md)
> قرار دارد. اسکریپت‌های اجرای قدیمی غیرفعال شده‌اند.

سیستم هوش مصنوعی RAG محلی برای استان هرمزگان — snapshot تاریخی Termux (Android).

## 🏗️ معماری

- **Python (FastAPI)** — Core: Orchestrator, Experts, RAG, AI Tools
- **Deno (Oak)** — Frontend Web UI
- **SQLite3** — پایگاه داده محلی شما
- **Google Gemini + Local LLM (Ollama) + Levels** — هوش مصنوعی

## 📦 پیش‌نیازها

| ابزار | نسخه |
|-------|------|
| Python | 3.11+ |
| Deno | 1.40+ |
| SQLite3 | 3.40+ |
| Node.js | 20+ (optional) |

## وضعیت

محتوای این snapshot صرفاً برای مرجع تاریخی و بازیابی داده نگهداری می‌شود.
تغییرات جدید را اینجا اعمال نکنید و سرویس‌های آن را اجرا نکنید.

## 📊 API Endpoints

| Endpoint | Method | توضیح |
|----------|--------|-------|
| `/ask` | POST | پرسیدن سؤال |
| `/health` | GET | وضعیت سرویس |
| `/stats` | GET | آمار جداول دیتابیس |

## 🗄️ جداول پشتیبانی شده

pois, tourism_poi, markets, roads, traffic_data, fuel_stations, restaurants, hotels, cities, neighborhoods, bandari_vocabulary_master, و ۴۵+ جدول دیگر...

## 📝 مثال استفاده

```bash
curl -X POST http://localhost:8000/ask   -H "Content-Type: application/json"   -d '{"query": "رستوران خوب در بندرعباس کجاست؟"}'
```

## 🏆 توسعه‌دهنده

HDP Team — Hormozgan Data Platform
