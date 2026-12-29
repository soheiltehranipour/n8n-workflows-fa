<div dir="rtl">

# خلاصهٔ سفارش‌های فروش با ایمیل

با اضافه شدن هر سفارش به Google Sheets، مدل زبانی یک ایمیل خلاصه می‌نویسد و Gmail آن را برای تیم می‌فرستد.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| مقدماتی | ۳ | Gmail OAuth2، Google Sheets Trigger OAuth2، OpenAI |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Summarize"]
  n1["Send a message"]
  n2["Google Sheets Trigger"]
  n0 --> n1
  n2 --> n0
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. فایل [sales-list.csv](../../sample-data/sales-list.csv) را در یک Google Sheet تازه وارد کنید.
3. مقدار `YOUR_SPREADSHEET_ID` را با شناسهٔ فایل Google Sheets خودتان عوض کنید.
4. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
5. در نود Gmail، گیرنده را از `YOUR_EMAIL@gmail.com` به ایمیل خودتان تغییر دهید.

## تست

ورک‌فلو را دستی اجرا کنید یا یک ردیف تازه به شیت اضافه کنید. باید یک ایمیل با شمارهٔ سفارش و نام محصول برسد.

## تمرین

فقط برای سفارش‌های `Pending` ایمیل بفرستید.

</div>
