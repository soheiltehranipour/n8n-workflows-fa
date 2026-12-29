<div dir="rtl">

# ساخت MCP Server با n8n

n8n دو ابزار «جست‌وجوی مشتری» و «ثبت تیکت» را از راه MCP در اختیار Agentهای دیگر می‌گذارد.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| پیشرفته | ۳ | Bearer Auth |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["MCP Server Trigger"]
  n1["search_customers"]
  n2["create_ticket"]
  n1 -.-> n0
  n2 -.-> n0
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. روی MCP Server Trigger، یک Credential از نوع Bearer Auth با مقدار تصادفی و بلند بسازید.
3. ورک‌فلو را فعال کنید و آدرس Production را در MCP Client وارد کنید.

## تست

از یک MCP Client بخواهید مشتری‌های به نام «سارا» را پیدا کند. باید دو نفر برگردند.

## تمرین

ابزار سومی برای دیدن وضعیت تیکت بسازید. مشتری‌های این نمونه ساختگی‌اند.

</div>
