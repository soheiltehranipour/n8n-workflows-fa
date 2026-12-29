<div dir="rtl">

# هشدار کاهش قیمت

دو قیمت آخر هر محصول مقایسه می‌شود و کاهش ۱۰ درصدی یا بیشتر به تلگرام، ایمیل و Google Docs می‌رود.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۱۰ | Gmail OAuth2، Google Docs OAuth2، Google Sheets OAuth2، OpenAI، Telegram |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Trigger Every 30 Min"]
  n1["Read All Products from Sheets"]
  n2["Compare Prices & Detect Drops"]
  n3["Any Drops >= 10%?"]
  n4["AI: Write Alert Copy"]
  n5["GPT-4.1 Model"]
  n6["Parse AI Output"]
  n7["Send Telegram Alert"]
  n8["Send Gmail Digest"]
  n9["Append to Google Drive Log"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
  n5 -.-> n4
  n4 --> n6
  n6 --> n7
  n6 --> n8
  n6 --> n9
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. فایل [price-history.csv](../../../sample-data/price-history.csv) را در یک Google Sheet تازه وارد کنید.
3. مقدار `YOUR_SPREADSHEET_ID` را با شناسهٔ فایل Google Sheets خودتان عوض کنید.
4. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
5. در نودهای تلگرام، Credential ربات خودتان را انتخاب کنید (توکن را از BotFather بگیرید).
6. مقدار `YOUR_TELEGRAM_CHAT_ID` را با Chat ID خودتان عوض کنید.
7. گیرندهٔ Gmail و `YOUR_GOOGLE_DOC_ID` را تنظیم کنید.

## تست

با دادهٔ نمونه باید فقط «کرم نمونه» با ۲۲ درصد کاهش گزارش شود.

## تمرین

این ورک‌فلو به تاریخچهٔ قیمت نیاز دارد. در [08-website-extractor](../../../course-projects/08-website-extractor/)، عملیات شیت را از Append or Update به Append تغییر دهید و دو ورک‌فلو را به هم وصل کنید.

</div>
