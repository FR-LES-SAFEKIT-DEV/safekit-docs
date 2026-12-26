---
title: "تثبيت SafeKit وإعداده"
canonical: "https://safekit.eviden.com/ar/training/safekit-installation-and-setup/"
description: "تثبيت SafeKit: تثبيت الحزمة، وإعداد العقد في المجموعة، وإجراءات الترقية."
category: "training"
lang: "ar"
topics: "شاهد الفيديو, نظرة عامة, ما الذي ستتعلمه, فصول الفيديو, تنزيل المواد, صفحات ذات صلة"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "تثبيت SafeKit وإعداده"
schemaType: "TechArticle"
trainingui:
  duration: "المدة"
  language: "اللغة"
  subtitles: "الترجمة"
  video_language: "الإنجليزية"
  part_of: "هذا الفيديو جزء من التدريب المجاني عبر الإنترنت والشهادة المجانية لـ SafeKit"
  part_of_link: "التدريب المجاني عبر الإنترنت والشهادة المجانية لـ SafeKit"
videos:
  - id: "iP8sd28GBnM"
    name: "تثبيت SafeKit"
    description: "تثبيت SafeKit: تثبيت الحزمة، وإعداد العقد في المجموعة، وإجراءات الترقية."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "نظرة عامة"
        start: 0
      - name: "المتطلبات المسبقة"
        start: 47
      - name: "تثبيت حزمة SafeKit"
        start: 223
      - name: "إعداد عقد SafeKit"
        start: 363
      - name: "الترقية"
        start: 647
---

# تثبيت SafeKit وإعداده {#safekit-installation-and-setup}

تثبيت SafeKit: تثبيت الحزمة، وإعداد العقد في المجموعة، وإجراءات الترقية.

## شاهد الفيديو {#watch-the-video}

{{< safekit-video >}}

## نظرة عامة {#overview}

يُثبَّت SafeKit على عقدتين، يمكن أن تكونا آلتين افتراضيتين أو خادمين فعليين يعملان بنظام Windows أو Linux. يغطي هذا الفيديو الإجراء بأكمله، من المتطلبات المسبقة إلى ترقية مجموعة قائمة.

**على Windows**، شغّل برنامج التثبيت، واختر **Set console credentials and firewall rules now**، ثم عيّن كلمة مرور للمستخدم **admin** الخاص بوحدة تحكم SafeKit. عيّن كلمة المرور نفسها على جميع العقد. دليل التثبيت الافتراضي هو `C:/safekit/`: استثنِه من عمليات فحص مضاد الفيروسات، مع جميع المجلدات المنسوخة.

**على Linux**، نزّل الحزمة `safekit_xx.bin` ونفّذها لاستخراج rpm والسكربت `safekitinstall`، ثم نفّذ `safekitinstall`. أجب بـ **yes** على الإعداد التلقائي لجدار الحماية وعيّن كلمة المرور لوحدة التحكم عبر الويب وللمستخدم الافتراضي **admin**، على أن تكون متطابقة أيضاً على جميع العقد.

تتوفر حزم التثبيت لنظام Windows Intel 64-bit (EXE وMSI)، ولنظام Linux Intel 64-bit ولنظام Linux ARM 64-bit. تتضمن النسخة المجانية جميع ميزات SafeKit، ويمكن تفعيل مفاتيح الترخيص الدائمة في نهاية الفترة التجريبية دون إلغاء تثبيت الحزمة.

- إصدارات أنظمة التشغيل المدعومة: [قيد الاستكمال]
- منافذ الشبكة التي يجب فتحها بين العقد: [قيد الاستكمال]
- صلاحيات المسؤول المطلوبة للتثبيت: [قيد الاستكمال]

في نهاية الفيديو، تكون العقد قد أُعدّت في مجموعة SafeKit وتعرف كيفية ترقية SafeKit. لتثبيت تطبيق محدد، تابع [أدلة التثبيت السريع](/ar/quick-install/).

## ما الذي ستتعلمه {#what-you-will-learn}

- المتطلبات المسبقة التي يجب التحقق منها قبل التثبيت
- كيفية تثبيت حزمة SafeKit
- كيفية إعداد عقد SafeKit
- كيفية ترقية SafeKit

## فصول الفيديو {#chapters}

انقر على أحد الفصول لفتح الفيديو عند هذه النقطة على YouTube.

{{< safekit-video-chapters >}}

## تنزيل المواد {#download}

- [شرائح PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [منصة التدريب SafeKit، مع اختبارات وشهادة مجانية](<https://training.my.evidian.com/>)

## صفحات ذات صلة {#related}

- [أدلة التثبيت السريع لـ SafeKit](/ar/quick-install/)
- [تثبيت SafeKit للتوافر العالي لـ Windows (mirror.safe)](/ar/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [تثبيت SafeKit للتوافر العالي لـ Linux (mirror.safe)](/ar/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [دليل مستخدم SafeKit 8.2](/ar/resources/safekit-user-guide-82/)
- [تجربة SafeKit المجانية](/ar/resources/safekit-free-trial/)
- [جميع فيديوهات التدريب على SafeKit](/ar/training/)

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}
