<div dir="rtl">

# ورک‌فلوهای فارسی n8n

۲۹ ورک‌فلوی آموزشی n8n برای شاگردان دوره‌های هوش مصنوعی و اتوماسیون. هر پوشه یک فایل آمادهٔ Import و یک راهنمای کوتاه دارد: هدف، نمودار جریان، راه‌اندازی، تست و تمرین.

## شروع سریع

1. فایل `workflow.json` ورک‌فلوی دلخواه را دانلود کنید.
2. آن را در n8n وارد کنید: [راهنمای Import](docs/import.md)
3. Credentialهای خودتان را روی نودها انتخاب کنید.
4. مقدارهایی را که با `YOUR_` شروع می‌شوند عوض کنید.
5. قبل از فعال کردن، یک بار دستی اجرا کنید.

اگر تازه‌کار هستید، از [Webhook فرم تماس](workflows/01-basics/contact-form-webhook/) شروع کنید؛ به هیچ کلیدی نیاز ندارد.

## فهرست ورک‌فلوها

### پروژه‌های دوره

| ورک‌فلو | سطح | Credential و کلید |
|---|---|---|
| [خلاصهٔ سفارش‌های فروش با ایمیل](course-projects/01-sales-summary/) | مقدماتی | Gmail OAuth2، Google Sheets Trigger OAuth2، OpenAI |
| [دستیار تقویم در تلگرام](course-projects/02-calendar-telegram-assistant/) | متوسط | Google Calendar OAuth2، OpenAI، Telegram |
| [ساخت تصویر تبلیغاتی محصول](course-projects/03-product-image-generator/) | متوسط | OpenRouter |
| [Agent تحلیلگر داده](course-projects/04-data-analyst-agent/) | متوسط | Gmail OAuth2، Google Sheets OAuth2، OpenAI |
| [RAG ساده با فایل PDF](course-projects/05-simple-rag/) | مقدماتی | OpenAI |
| [تحقیق دربارهٔ شرکت پیش از تماس](course-projects/06-company-research-audio/) | متوسط | OpenAI، Tavily، Telegram |
| [یادآور روزانهٔ جلسه‌ها](course-projects/07-daily-meeting-reminder/) | مقدماتی | Google Calendar OAuth2، OpenAI، Telegram |
| [استخراج محصول و قیمت از سایت](course-projects/08-website-extractor/) | متوسط | Google Sheets OAuth2، توکن Browserless |
| [خلاصهٔ روزانهٔ خبر در تلگرام](course-projects/09-daily-news/) | مقدماتی | OpenAI، Telegram، کلید GNews، کلید NewsAPI |

### مبانی

| ورک‌فلو | سطح | Credential و کلید |
|---|---|---|
| [گزارش هواشناسی با HTTP Request](workflows/01-basics/http-weather-report/) | مقدماتی | SMTP |
| [Webhook فرم تماس](workflows/01-basics/contact-form-webhook/) | مقدماتی | ندارد |
| [تلاش دوباره و توقف با خطای روشن](workflows/01-basics/retry-and-stop/) | مقدماتی | ندارد |
| [هشدار ایمیلی خطا](workflows/01-basics/error-alert/) | مقدماتی | SMTP |
| [دفترچهٔ سافت‌لانچ با Data Table](workflows/01-basics/soft-launch-logbook/) | متوسط | ندارد |

### ربات‌ها

| ورک‌فلو | سطح | Credential و کلید |
|---|---|---|
| [ربات پشتیبانی تلگرام](workflows/02-bots/telegram-support-bot/) | متوسط | Telegram |
| [ربات متن، صدا و عکس](workflows/02-bots/telegram-voice-photo-bot/) | متوسط | OpenAI، Telegram |
| [ربات منودار روبیکا](workflows/02-bots/rubika-menu-bot/) | متوسط | توکن ربات روبیکا |
| [تأیید سفارش در بله](workflows/02-bots/bale-order-approval/) | متوسط | Header Auth، توکن ربات بله |

### AI و Agent

| ورک‌فلو | سطح | Credential و کلید |
|---|---|---|
| [LLM Router: انتخاب مدل بر اساس سختی سؤال](workflows/03-ai-agents/llm-router/) | پیشرفته | OpenRouter، Telegram |
| [ساخت MCP Server با n8n](workflows/03-ai-agents/mcp-server/) | پیشرفته | Bearer Auth |
| [Agent با MCP بیرونی](workflows/03-ai-agents/mcp-github-agent/) | متوسط | OpenAI |
| [API تحلیل رزومه](workflows/03-ai-agents/resume-analyzer-api/) | متوسط | OpenAI |
| [تخمین کالری از روی عکس](workflows/03-ai-agents/food-calorie-estimator/) | مقدماتی | OpenAI |
| [گفت‌وگو با فایل Excel و CSV](workflows/03-ai-agents/chat-with-data-file/) | متوسط | OpenAI، OpenRouter |
| [مقالهٔ روزانهٔ خبر AI همراه تصویر](workflows/03-ai-agents/daily-ai-article/) | پیشرفته | OpenAI |

### رصد و داشبورد

| ورک‌فلو | سطح | Credential و کلید |
|---|---|---|
| [هشدار کاهش قیمت](workflows/04-monitoring/price-drop-detector/) | متوسط | Gmail OAuth2، Google Docs OAuth2، Google Sheets OAuth2، OpenAI، Telegram |
| [رصد برند و رقبا در خبرها](workflows/04-monitoring/brand-monitoring/) | پیشرفته | OpenAI، Telegram |
| [داشبورد زندهٔ دلار و طلا](workflows/04-monitoring/gold-dollar-dashboard/) | پیشرفته | OpenAI |

### RAG

| ورک‌فلو | سطح | Credential و کلید |
|---|---|---|
| [RAG فارسی با ارجاع به سند و ماده](workflows/05-rag/persian-rag-citations/) | پیشرفته | OpenAI |

## دادهٔ نمونه

فایل‌های پوشهٔ [sample-data](sample-data/) ساختگی‌اند و برای تمرین ساخته شده‌اند.

## نکته‌های مهم

- هیچ کلید یا رمزی در این ریپو نیست. کلید خودتان را هم در فایل JSON ننویسید: [راهنمای امنیت](SECURITY.md)
- مدل‌های AI و بعضی APIها هزینه دارند. اول با دادهٔ کم تست کنید.
- نام مدل‌ها و ساختار سایت‌ها عوض می‌شود. اگر نودی خطا داد، اول همین دو را بررسی کنید.

## مشارکت

ایراد یا پیشنهاد را در Issues بنویسید. برای فرستادن ورک‌فلو، [راهنمای مشارکت](CONTRIBUTING.md) را بخوانید.

## مجوز

این ریپو با مجوز [MIT](LICENSE) منتشر شده است. منبع قالب‌های اقتباسی در [CREDITS](CREDITS.md) آمده است.

</div>
