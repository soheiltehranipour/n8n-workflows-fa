<div dir="rtl">

# استخراج محصول و قیمت از سایت

هر ۳۰ دقیقه صفحهٔ محصولات خوانده می‌شود و نام، تخفیف و قیمت در Google Sheets می‌نشیند.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۶ | Google Sheets OAuth2، توکن Browserless |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Schedule Trigger"]
  n1["HTTP Request"]
  n2["HTML"]
  n3["Code"]
  n4["Remove Duplicates"]
  n5["Append or update row in sheet"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
  n4 --> n5
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. از Browserless یک توکن بگیرید و در آدرس نود HTTP Request به‌جای `YOUR_API_TOKEN` بگذارید.
3. یک شیت با ستون‌های `Product Name`، `Percentage Off`، `Price Before`، `Price After` و `URL` بسازید.
4. مقدار `YOUR_SPREADSHEET_ID` را با شناسهٔ فایل Google Sheets خودتان عوض کنید.

## تست

ورک‌فلو را دستی اجرا کنید و خروجی نود Code را ببینید. اگر خالی بود، ساختار صفحهٔ سایت عوض شده و باید selectorها را به‌روز کنید.

## تمرین

ورک‌فلو را برای سایتی که اجازهٔ آن را دارید تغییر دهید. قوانین سایت و `robots.txt` را رعایت کنید و فاصلهٔ اجراها را کم نکنید.

</div>
