<div dir="rtl">

# ربات پشتیبانی تلگرام

ربات منوی دکمه‌ای دارد: پیگیری سفارش، ساعت کاری و رساندن پیام کاربر به پشتیبان.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۱۳ | Telegram |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Telegram Trigger"]
  n1["Decide"]
  n2["Route"]
  n3["Send menu"]
  n4["Ask order number"]
  n5["Find order"]
  n6["Send status"]
  n7["Send hours"]
  n8["Ask message"]
  n9["Notify support"]
  n10["Confirm to user"]
  n11["Is button?"]
  n12["Answer button"]
  n0 --> n1
  n1 --> n2
  n1 --> n11
  n11 --> n12
  n2 --> n3
  n2 --> n4
  n2 --> n5
  n2 --> n7
  n2 --> n8
  n2 --> n9
  n5 --> n6
  n9 --> n10
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. در نودهای تلگرام، Credential ربات خودتان را انتخاب کنید (توکن را از BotFather بگیرید).
3. در نود Notify support، مقدار `YOUR_ADMIN_CHAT_ID` را با Chat ID پشتیبان عوض کنید.
4. ورک‌فلو را فعال (Active / Publish) کنید. Trigger تلگرام به آدرس HTTPS عمومی نیاز دارد؛ روی `localhost` پیام نمی‌گیرد.

## تست

به ربات `/start` بدهید، پیگیری سفارش را بزنید و `10245` را بفرستید.

## تمرین

دادهٔ نمونهٔ نود Find order را با Google Sheets جایگزین کنید.

</div>
