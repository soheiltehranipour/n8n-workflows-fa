<div dir="rtl">

# تحقیق دربارهٔ شرکت پیش از تماس

نام شرکت را می‌دهید، Agent در وب جست‌وجو می‌کند و خلاصه را به‌صورت فایل صوتی به تلگرام می‌فرستد.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۷ | OpenAI، Tavily، Telegram |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["When chat message received"]
  n1["AI Agent"]
  n2["OpenAI Chat Model"]
  n3["Search in Tavily"]
  n4["Generate audio"]
  n5["Send an audio file"]
  n6["Simple Memory"]
  n0 --> n1
  n1 --> n4
  n2 -.-> n1
  n3 -.-> n1
  n4 --> n5
  n6 -.-> n1
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. نود Tavily جزو نودهای پیش‌فرض n8n نیست. از Settings و بخش Community Nodes، بستهٔ `@tavily/n8n-nodes-tavily` را نصب کنید.
3. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
4. روی نود Tavily، Credential آن را انتخاب کنید.
5. در نودهای تلگرام، Credential ربات خودتان را انتخاب کنید (توکن را از BotFather بگیرید).
6. مقدار `YOUR_TELEGRAM_CHAT_ID` را با Chat ID خودتان عوض کنید.

## تست

در چت نام یک شرکت شناخته‌شده را بنویسید. باید یک فایل صوتی در تلگرام بگیرید.

## تمرین

متن خلاصه و لینک منابع را هم همراه صدا بفرستید.

</div>
