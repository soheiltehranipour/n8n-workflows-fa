<div dir="rtl">

# LLM Router: انتخاب مدل بر اساس سختی سؤال

یک مدل ارزان سختی سؤال را تشخیص می‌دهد و سؤال به مدل ساده، متوسط یا قوی فرستاده می‌شود.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| پیشرفته | ۱۲ | OpenRouter، Telegram |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Telegram Trigger"]
  n1["Router Agent"]
  n2["Switch by Difficulty"]
  n3["Simple Agent"]
  n4["Medium Agent"]
  n5["Complex Agent"]
  n6["Format Response"]
  n7["Send to Telegram"]
  n8["Router Model"]
  n9["Simple Model"]
  n10["Medium Model"]
  n11["Complex Model"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n2 --> n4
  n2 --> n5
  n3 --> n6
  n4 --> n6
  n5 --> n6
  n6 --> n7
  n8 -.-> n1
  n9 -.-> n3
  n10 -.-> n4
  n11 -.-> n5
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. در نودهای تلگرام، Credential ربات خودتان را انتخاب کنید (توکن را از BotFather بگیرید).
3. روی چهار مدل زبانی، Credential از نوع OpenRouter را انتخاب کنید.
4. اگر مدل‌ها را عوض کردید، نام‌ها را در نود Format Response هم تغییر دهید.
5. ورک‌فلو را فعال (Active / Publish) کنید. Trigger تلگرام به آدرس HTTPS عمومی نیاز دارد؛ روی `localhost` پیام نمی‌گیرد.

## تست

یک سؤال تعریفی و یک سؤال تخصصی بپرسید و سطح و مدل نوشته‌شده در جواب را مقایسه کنید.

## تمرین

۲۰ سؤال بنویسید، سطح درست هر کدام را مشخص کنید و دقت Router را بسنجید.

</div>
