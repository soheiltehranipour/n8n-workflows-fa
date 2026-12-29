<div dir="rtl">

# ربات متن، صدا و عکس

متن، پیام صوتی و عکس به یک قالب مشترک تبدیل می‌شوند و یک Agent با حافظه جواب می‌دهد.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۱۳ | OpenAI، Telegram |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Telegram Trigger"]
  n1["Route by Type"]
  n2["Download Voice"]
  n3["Transcribe Voice"]
  n4["Voice To Text"]
  n5["Download Photo"]
  n6["Analyze Photo"]
  n7["Photo To Text"]
  n8["Text Passthrough"]
  n9["AI Agent"]
  n10["Chat Model"]
  n11["Window Memory"]
  n12["Send Reply"]
  n0 --> n1
  n1 --> n2
  n1 --> n5
  n1 --> n8
  n2 --> n3
  n3 --> n4
  n4 --> n9
  n5 --> n6
  n6 --> n7
  n7 --> n9
  n8 --> n9
  n10 -.-> n9
  n11 -.-> n9
  n9 --> n12
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. در نودهای تلگرام، Credential ربات خودتان را انتخاب کنید (توکن را از BotFather بگیرید).
3. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
4. ورک‌فلو را فعال (Active / Publish) کنید. Trigger تلگرام به آدرس HTTPS عمومی نیاز دارد؛ روی `localhost` پیام نمی‌گیرد.

## تست

یک پیام صوتی و بعد یک عکس بفرستید و دربارهٔ همان عکس سؤال کنید.

## تمرین

برای فایل PDF هم یک شاخهٔ تازه بسازید.

</div>
