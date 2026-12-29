<div dir="rtl">

# ساخت تصویر تبلیغاتی محصول

کاربر در یک فرم تصویر محصول و تصویر مدل را می‌دهد و مدل تصویری از طریق OpenRouter یک تصویر تبلیغاتی می‌سازد.

| سطح | تعداد نود | Credential و کلیدهای لازم |
|---|---|---|
| متوسط | ۱۰ | OpenRouter |

## جریان کار

خط پیوسته مسیر داده است و خط‌چین، مدل، حافظه یا ابزارِ وصل به Agent.

</div>

```mermaid
flowchart LR
  n0["Edit Fields"]
  n1["Code"]
  n2["Nano 🍌"]
  n3["Input"]
  n4["Output"]
  n5["Product Image Base64 String"]
  n6["Character Image Base64 String"]
  n7["If"]
  n8["No Operation, do nothing"]
  n9["Convert to Binary"]
  n0 --> n9
  n1 --> n2
  n2 --> n7
  n3 --> n5
  n5 --> n6
  n6 --> n1
  n7 --> n0
  n7 --> n8
  n9 --> n4
```

<div dir="rtl">

## راه‌اندازی

1. فایل [workflow.json](workflow.json) را در n8n وارد کنید ([راهنمای Import](../../docs/import.md)).
2. روی نود `Nano 🍌`، Credential از نوع OpenRouter را انتخاب کنید.
3. نام مدل در بدنهٔ همان نود `google/gemini-2.5-flash-image-preview` است. اگر در OpenRouter در دسترس نبود، نام مدل تصویری فعلی را بگذارید.

## تست

فرم را باز کنید، دو تصویر بدهید و یک Style انتخاب کنید. تصویر نهایی باید دانلود شود.

## تمرین

یک گزینهٔ تازه به فهرست Style اضافه کنید. فقط از تصویر افرادی استفاده کنید که اجازه داده‌اند.

</div>
