<div dir="rtl">

# راهنمای مشارکت

1. ورک‌فلو را از n8n با گزینهٔ Download بگیرید.
2. فایل را پاک‌سازی کنید. نام پوشه انگلیسی، کوچک و با خط تیره باشد:

</div>

```bash
python scripts/clean_workflow.py exported.json workflows/01-basics/my-flow/workflow.json
```

<div dir="rtl">

3. فایل خروجی را خودتان هم بخوانید. ابزار همهٔ اطلاعات شخصی را پیدا نمی‌کند.
4. در همان پوشه یک `README.md` با این بخش‌ها بنویسید: هدف، راه‌اندازی، تست، تمرین.
5. بررسی را اجرا کنید و بعد Pull Request بفرستید:

</div>

```bash
python scripts/validate.py
```
