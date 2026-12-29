<div dir="rtl">

# مقالهٔ روزانهٔ خبر AI همراه تصویر

خبرهای تازه از RSS خوانده می‌شود و مدل، مقالهٔ فارسی سئوشده و تصویر کاور می‌سازد.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| پیشرفته | ۹ | OpenAI |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Every Day 9AM"]
  n1["Config"]
  n2["AI News Feeds"]
  n3["Read RSS"]
  n4["Pick Latest News"]
  n5["Write Article"]
  n6["Parse Article"]
  n7["Generate Image"]
  n8["Final Article + Image"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
  n4 --> n5
  n5 --> n6
  n6 --> n7
  n7 --> n8
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../../docs/import.md)).
2. روی دو نود Write Article و Generate Image، Credential از نوع OpenAI را انتخاب کنید.
3. مدل‌ها و آدرس API در نود Config عوض می‌شوند.

## تست

ورک‌فلو را دستی اجرا کنید و خروجی نود آخر را ببینید.

## تمرین

قبل از انتشار، یک مرحلهٔ تأیید انسانی اضافه کنید و لینک منبع خبر را نگه دارید.

</div>
