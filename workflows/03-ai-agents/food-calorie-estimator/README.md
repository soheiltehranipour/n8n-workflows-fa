<div dir="rtl">

# تخمین کالری از روی عکس

کاربر عکس غذا را در فرم می‌گذارد و نام غذا، وعده و کالری تقریبی را می‌بیند.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| مقدماتی | ۵ | OpenAI |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["On form submission"]
  n1["Normalize Binary Key"]
  n2["Analyze Food Image"]
  n3["Parse AI Response"]
  n4["Show Result"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. روی نود Analyze Food Image، Credential از نوع OpenAI را انتخاب کنید.

## تست

فرم را باز کنید و عکس یک غذای ساده بگذارید.

## تمرین

همان عکس را سه بار بدهید و اختلاف عددها را ببینید. نتیجه فقط تخمین است و توصیهٔ پزشکی نیست.

</div>
