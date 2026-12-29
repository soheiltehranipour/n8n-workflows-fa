<div dir="rtl">

# Agent تحلیلگر داده

سؤال را در چت می‌پرسید، Agent داده را از Google Sheets می‌خواند و گزارش را با سه نمودار ایمیل می‌کند.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۹ | Gmail OAuth2، Google Sheets OAuth2، OpenAI |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Simple Memory"]
  n1["Send a message"]
  n2["Data Analyst"]
  n3["Clean Data"]
  n4["Write Report"]
  n5["Write HTML"]
  n6["When chat message received"]
  n7["Get row(s) in sheet in Google Sheets"]
  n8["AI Data Analyst"]
  n0 -.-> n2
  n2 --> n3
  n3 --> n4
  n4 --> n5
  n5 --> n1
  n6 --> n2
  n7 -.-> n2
  n8 -.-> n2
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. فایل [call-center.csv](../../sample-data/call-center.csv) را در یک Google Sheet تازه وارد کنید.
3. مقدار `YOUR_SPREADSHEET_ID` را با شناسهٔ فایل Google Sheets خودتان عوض کنید.
4. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
5. در نود Gmail، گیرنده را عوض کنید.

## تست

در چت بپرسید: «بیشترین تعداد تماس از دست رفته چقدر است؟» با دادهٔ نمونه، جواب درست ۶۸ است.

## تمرین

به‌جای ایمیل، جواب و نمودار را در خود چت برگردانید. نمودارها با سرویس عمومی QuickChart ساخته می‌شوند؛ دادهٔ محرمانه به آن ندهید.

</div>
