<div dir="rtl">

# گزارش هواشناسی با HTTP Request

هر روز ساعت ۷ پیش‌بینی هوا از Open-Meteo گرفته و ایمیل می‌شود. این API کلید نمی‌خواهد.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| مقدماتی | ۵ | SMTP |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Schedule Trigger"]
  n1["HTTP Request"]
  n2["Edit Fields"]
  n3["Code"]
  n4["Send Email"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. روی نود Send Email، Credential از نوع SMTP را انتخاب و فرستنده و گیرنده را عوض کنید.
3. برای شهر خودتان، `latitude`، `longitude` و مقدار `city` را تغییر دهید.

## تست

نودها را تا Code اجرا کنید. متن گزارش بدون هیچ Credential ساخته می‌شود.

## تمرین

اگر احتمال بارش بالای ۵۰ درصد بود، یک هشدار جدا بفرستید.

</div>
