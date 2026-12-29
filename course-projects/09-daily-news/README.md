<div dir="rtl">

# خلاصهٔ روزانهٔ خبر در تلگرام

هر روز ساعت ۱۰ خبرها از GNews و NewsAPI گرفته، خلاصه و به تلگرام فرستاده می‌شود.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| مقدماتی | ۹ | OpenAI، Telegram، کلید GNews، کلید NewsAPI |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Merge GNews & NewsAPI"]
  n1["GPT-4.1 Model"]
  n2["Send summary to Telegram"]
  n3["Map to articles"]
  n4["Map to articles1"]
  n5["AI News Summarizer"]
  n6["Get GNews articles"]
  n7["Get NewsAPI articles"]
  n8["Trigger Every Day at 10am"]
  n1 -.-> n5
  n0 --> n5
  n3 --> n0
  n4 --> n0
  n5 --> n2
  n6 --> n3
  n7 --> n4
  n8 --> n6
  n8 --> n7
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. از GNews و NewsAPI کلید بگیرید و در دو نود HTTP Request به‌جای `YOUR_GNEWS_API_KEY` و `YOUR_NEWSAPI_KEY` بگذارید.
3. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
4. در نودهای تلگرام، Credential ربات خودتان را انتخاب کنید (توکن را از BotFather بگیرید).
5. مقدار `YOUR_TELEGRAM_CHAT_ID` را با Chat ID خودتان عوض کنید.

## تست

ورک‌فلو را دستی اجرا کنید. باید یک خلاصهٔ کوتاه در تلگرام بگیرید.

## تمرین

موضوع را از `finance` به موضوع دلخواه خودتان تغییر دهید و کلیدها را به Credential منتقل کنید.

</div>
