<div dir="rtl">

# RAG ساده با فایل PDF

یک فایل PDF یا CSV بارگذاری می‌کنید و از محتوای آن سؤال می‌پرسید.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| مقدماتی | ۹ | OpenAI |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Upload your file here"]
  n1["Embeddings OpenAI"]
  n2["Default Data Loader"]
  n3["Insert Data to Store"]
  n4["Query Data Tool"]
  n5["AI Agent"]
  n6["When chat message received"]
  n7["OpenAI Chat Model"]
  n8["Simple Memory"]
  n0 --> n3
  n1 -.-> n3
  n1 -.-> n4
  n2 -.-> n3
  n4 -.-> n5
  n6 --> n5
  n7 -.-> n5
  n8 -.-> n5
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
3. Embedding ورود سند و Embedding پرسش باید یکی باشند؛ مدل یکی را بدون دیگری عوض نکنید.

## تست

اول از فرم یک فایل بارگذاری کنید و بعد در چت از محتوای همان فایل بپرسید.

## تمرین

سؤالی بپرسید که جوابش در فایل نیست، بعد System Message را طوری بنویسید که مدل بگوید «در سند نیامده». حافظهٔ این نمونه با خاموش شدن n8n پاک می‌شود.

</div>
