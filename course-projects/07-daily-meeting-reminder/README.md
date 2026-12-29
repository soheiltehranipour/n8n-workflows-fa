<div dir="rtl">

# یادآور روزانهٔ جلسه‌ها

هر روز ساعت ۶ صبح، جلسه‌های امروز از Google Calendar خوانده و خلاصهٔ فارسی آن به تلگرام فرستاده می‌شود.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| مقدماتی | ۸ | Google Calendar OAuth2، OpenAI، Telegram |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Get meetings for today"]
  n1["Every morning @ 6"]
  n2["Set"]
  n3["Format Meetings"]
  n4["Send a text message"]
  n5["AI Agent"]
  n6["OpenAI Chat Model"]
  n7["Simple Memory"]
  n2 --> n3
  n1 --> n0
  n0 --> n2
  n5 --> n4
  n6 -.-> n5
  n7 -.-> n5
  n3 --> n5
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. روی نود Google Calendar، Credential گوگل را انتخاب و تقویم خودتان را تنظیم کنید.
3. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
4. در نودهای تلگرام، Credential ربات خودتان را انتخاب کنید (توکن را از BotFather بگیرید).
5. مقدار `YOUR_TELEGRAM_CHAT_ID` را با Chat ID خودتان عوض کنید.

## تست

یک رویداد ساعت‌دار برای امروز بسازید و ورک‌فلو را دستی اجرا کنید.

## تمرین

رویدادهای تمام‌روز ساعت ندارند. نود Format Meetings را طوری تغییر دهید که آن‌ها را هم درست نشان دهد.

</div>
