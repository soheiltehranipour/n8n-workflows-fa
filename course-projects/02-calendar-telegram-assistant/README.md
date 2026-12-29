<div dir="rtl">

# دستیار تقویم در تلگرام

با پیام متنی یا صوتی در تلگرام، رویداد تقویم گوگل را بسازید، ببینید، تغییر دهید یا حذف کنید.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۱۳ | Google Calendar OAuth2، OpenAI، Telegram |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Telegram Trigger1"]
  n1["Edit Fields1"]
  n2["Update calendar"]
  n3["Create event"]
  n4["Delete event"]
  n5["GetAll events"]
  n6["Transcribe"]
  n7["Text or Audio"]
  n8["Window Buffer Memory"]
  n9["AI Agent"]
  n10["Telegram"]
  n11["Telegram1"]
  n12["OpenAI"]
  n0 --> n7
  n1 --> n9
  n2 -.-> n9
  n3 -.-> n9
  n4 -.-> n9
  n5 -.-> n9
  n6 --> n9
  n7 --> n11
  n7 --> n1
  n8 -.-> n9
  n9 --> n10
  n11 --> n6
  n12 -.-> n9
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. در نودهای تلگرام، Credential ربات خودتان را انتخاب کنید (توکن را از BotFather بگیرید).
3. روی چهار نود Google Calendar، Credential گوگل را انتخاب کنید و `YOUR_EMAIL@gmail.com` را با شناسهٔ تقویم خودتان عوض کنید.
4. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
5. ورک‌فلو را فعال (Active / Publish) کنید. Trigger تلگرام به آدرس HTTPS عمومی نیاز دارد؛ روی `localhost` پیام نمی‌گیرد.

## تست

به ربات بنویسید: «فردا ساعت ۱۰ یک جلسهٔ نیم‌ساعته بگذار» و تقویم را نگاه کنید.

## تمرین

کاری کنید که Agent قبل از حذف رویداد، از کاربر تأیید بگیرد.

</div>
