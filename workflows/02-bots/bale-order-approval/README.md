<div dir="rtl">

# تأیید سفارش در بله

سفارش تازه با دو دکمهٔ «تأیید» و «رد» به مدیر در بله می‌رسد و نتیجه روی همان پیام ثبت می‌شود.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۵ | Header Auth، توکن ربات بله |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["New order"]
  n1["Bale updates"]
  n2["Config"]
  n3["Decide"]
  n4["Call Bale"]
  n0 --> n2
  n1 --> n2
  n2 --> n3
  n3 --> n4
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. در نود Config، توکن ربات بله و Chat ID مدیر را بگذارید.
3. روی Webhook سفارش، Credential از نوع Header Auth بسازید تا هر کسی نتواند سفارش بفرستد.
4. عبارت `CHANGE-ME` را در مسیر Webhook بله با متنی تصادفی عوض و آن را در بله ثبت کنید.

## تست

این دستور را در Git Bash، macOS یا Linux اجرا کنید:

</div>

```bash
curl -X POST http://localhost:5678/webhook/new-order -H "Content-Type: application/json" -H "YOUR_HEADER_NAME: YOUR_HEADER_VALUE" -d '{"order_id":"1001","customer":"Sara","total":"250000"}'
```

<div dir="rtl">

باید پیام سفارش در بله برسد.

## تمرین

نتیجهٔ تأیید یا رد را در Google Sheets ذخیره کنید.

</div>
