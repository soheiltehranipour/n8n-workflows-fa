<div dir="rtl">

# API تحلیل رزومه

فایل PDF رزومه و شرح شغل را می‌گیرد و تحلیل ساختاریافتهٔ JSON برمی‌گرداند.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۸ | OpenAI |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Receive Resume"]
  n1["Extract Resume PDF"]
  n2["Prepare Input"]
  n3["Analyze Resume"]
  n4["OpenAI Chat Model"]
  n5["Structured Output Parser"]
  n6["Validate Output"]
  n7["Return Analysis"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n4 -.-> n3
  n5 -.-> n3
  n3 --> n6
  n6 --> n7
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. روی نودهای OpenAI، Credential خودتان را انتخاب کنید.
3. ورک‌فلو را فعال کنید.

## تست

این دستور را در Git Bash، macOS یا Linux اجرا کنید:

</div>

```bash
curl -X POST http://localhost:5678/webhook/resume-analyzer -F "resume=@resume.pdf" -F "jobDescription=Python developer with SQL experience"
```

<div dir="rtl">

رزومه دادهٔ شخصی است؛ برای تمرین رزومهٔ ساختگی بسازید و تصمیم استخدام را به مدل نسپارید.

## تمرین

دو رزومه را با یک شرح شغل مقایسه کنید.

</div>
