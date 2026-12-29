<div dir="rtl">

# Webhook فرم تماس

اطلاعات فرم سایت را می‌گیرد، اعتبارسنجی می‌کند و پاسخ ۲۰۰ یا ۴۰۰ برمی‌گرداند.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| مقدماتی | ۵ | ندارد |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Webhook"]
  n1["Validate"]
  n2["Is valid?"]
  n3["Respond OK"]
  n4["Respond 400"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n2 --> n4
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. ورک‌فلو را فعال کنید. Credential لازم نیست.

## تست

این دستور را در Git Bash، macOS یا Linux اجرا کنید:

</div>

```bash
curl -X POST http://localhost:5678/webhook/contact-form -H "Content-Type: application/json" -d '{"name":"Sara","email":"sara@example.com","message":"Hello from class","submission_id":"1"}'
```

<div dir="rtl">

پاسخ باید `{"ok":true,"id":"1"}` باشد.

## تمرین

بعد از شاخهٔ درست، ذخیره در Google Sheets را اضافه کنید.

</div>
