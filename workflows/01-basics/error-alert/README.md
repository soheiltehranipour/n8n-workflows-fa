<div dir="rtl">

# هشدار ایمیلی خطا

هر ورک‌فلویی که خطا بدهد، نام ورک‌فلو، نود و متن خطا ایمیل می‌شود.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| مقدماتی | ۲ | SMTP |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Error Trigger"]
  n1["Send Alert Email"]
  n0 --> n1
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. روی نود Send Alert Email، Credential از نوع SMTP را انتخاب و گیرنده را عوض کنید.
3. در Settings ورک‌فلوهای دیگر، این ورک‌فلو را به‌عنوان Error Workflow انتخاب کنید.

## تست

ورک‌فلوی [retry-and-stop](../retry-and-stop/) را فعال کنید و منتظر خطا بمانید. Error Trigger فقط برای اجرای خودکار کار می‌کند، نه اجرای دستی.

## تمرین

به‌جای ایمیل، هشدار را به تلگرام بفرستید.

</div>
