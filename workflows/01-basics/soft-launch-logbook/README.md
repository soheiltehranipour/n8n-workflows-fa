<div dir="rtl">

# دفترچهٔ سافت‌لانچ با Data Table

رویدادهای کاربران دعوت‌شده در Data Table خود n8n ثبت می‌شود و هر شب با قاعدهٔ ثابت، تصمیم پیشنهادی ساخته می‌شود.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۱۱ | ندارد |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Start once"]
  n1["Create table"]
  n2["Product event"]
  n3["Check event"]
  n4["Valid?"]
  n5["Save row"]
  n6["Reply saved"]
  n7["Reply rejected"]
  n8["Every day 20:00"]
  n9["Read rows"]
  n10["Count and decide"]
  n0 --> n1
  n2 --> n3
  n3 --> n4
  n4 --> n5
  n4 --> n7
  n5 --> n6
  n8 --> n9
  n9 --> n10
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. یک بار از Start once اجرا کنید تا جدول `soft_launch` ساخته شود.
3. در نود Count and decide، تاریخ شروع، تعداد دعوت و معیار را تنظیم کنید. تعداد دعوت را در Check event هم یکی بگذارید.
4. ورک‌فلو را فعال کنید.

## تست

این دستور را در Git Bash، macOS یا Linux اجرا کنید:

</div>

```bash
curl -X POST http://localhost:5678/webhook/soft-launch-event -H "Content-Type: application/json" -d '{"code":"u01","event":"signup"}'
```

<div dir="rtl">

پاسخ باید `{"saved": true}` باشد.

## تمرین

متن نهایی گزارش را با یک نود تلگرام برای خودتان بفرستید.

</div>
