<div dir="rtl">

# Agent با MCP بیرونی

Agent با ابزارهای عمومی DeepWiki به سؤال دربارهٔ ریپوهای عمومی GitHub جواب می‌دهد.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۴ | OpenAI |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["When chat message received"]
  n1["AI Agent"]
  n2["MCP Client"]
  n3["OpenAI Chat Model"]
  n0 --> n1
  n2 -.-> n1
  n3 -.-> n1
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
3. MCP Client به کلید نیاز ندارد.

## تست

در چت بپرسید: «ریپوی n8n-io/n8n چه ساختاری دارد؟»

## تمرین

بخش System Message را حذف کنید و ببینید Agent چند بار از ابزار استفاده می‌کند.

</div>
