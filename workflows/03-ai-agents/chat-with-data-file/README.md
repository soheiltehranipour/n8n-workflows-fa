<div dir="rtl">

# گفت‌وگو با فایل Excel و CSV

فایل را در چت بارگذاری می‌کنید، سؤال می‌پرسید و خلاصه را همراه سه نمودار می‌گیرید.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۱۱ | OpenAI، OpenRouter |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["When chat message received"]
  n1["File Uploaded?"]
  n2["Extract From File"]
  n3["Build Dataset"]
  n4["No File - Follow Up"]
  n5["Data Analyst"]
  n6["Simple Memory"]
  n7["Clean Data"]
  n8["Write Report"]
  n9["Format Chat Reply"]
  n10["LLM Model"]
  n0 --> n1
  n1 --> n2
  n1 --> n4
  n2 --> n3
  n3 --> n5
  n4 --> n5
  n6 -.-> n5
  n5 --> n7
  n7 --> n8
  n8 --> n9
  n10 -.-> n5
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. روی نود LLM Model، Credential از نوع OpenRouter را انتخاب کنید.
3. روی نود Write Report، Credential از نوع OpenAI را انتخاب کنید.

## تست

فایل [call-center.csv](../../../sample-data/call-center.csv) را بفرستید و بپرسید: «میانگین تماس‌های روزانه چقدر است؟» جواب درست حدود ۴۲۲٫۷ است.

## تمرین

محاسبهٔ میانگین را از مدل بگیرید و به نود Code بسپارید. کل جدول به مدل فرستاده می‌شود، پس فایل محرمانه یا خیلی بزرگ ندهید.

</div>
