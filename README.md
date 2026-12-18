# Pixly

Liquid-galaxy pixel V2Ray client UI. Channel: https://t.me/Pixell_CH

## Get the APK
1. Push this folder to a GitHub repo.
2. Create a release tag: `git tag v1.0.0 && git push origin v1.0.0`
3. GitHub Actions builds the app. Download `Pixly.apk` from the repo's Releases page.
   (You can also run the workflow by hand from the Actions tab and take the file from Artifacts.)

## Notes
- The APK is a debug-signed build, fine for sideloading.
- Subscription updates use CapacitorHttp, so they work from the app without CORS problems.
- The connection core (Xray or sing-box) is not included yet. Connect, ping and speed are simulated until a core plugin is added.

---

## فارسی
۱. این پوشه را در یک ریپوی گیت‌هاب آپلود کن.
۲. تگ بزن: `git tag v1.0.0 && git push origin v1.0.0`
۳. بعد از چند دقیقه فایل `Pixly.apk` در بخش Releases ریپو آماده دانلود است.

هستهٔ اتصال (Xray یا sing-box) هنوز اضافه نشده؛ فعلاً اتصال و پینگ شبیه‌سازی است.
