---
title: "مجموعة farm من SafeKit: عرض توضيحي لموازنة حمل الشبكة"
canonical: "https://safekit.eviden.com/ar/training/farm-cluster-network-load-balancing-demo/"
description: "كيف يطبّق SafeKit مجموعة farm مع موازنة حمل الشبكة والتحويل التلقائي عند الأعطال (failover)."
category: "training"
lang: "ar"
topics: "شاهد الفيديو, نظرة عامة, ما الذي ستتعلمه, فصول الفيديو, تنزيل المواد, صفحات ذات صلة"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/XSMV_eM-jgk/maxresdefault.jpg"
image_alt: "مجموعة farm من SafeKit: عرض توضيحي لموازنة حمل الشبكة"
schemaType: "TechArticle"
trainingui:
  duration: "المدة"
  language: "اللغة"
  subtitles: "الترجمة"
  video_language: "الإنجليزية"
  part_of: "هذا الفيديو جزء من التدريب المجاني عبر الإنترنت والشهادة المجانية لـ SafeKit"
  part_of_link: "التدريب المجاني عبر الإنترنت والشهادة المجانية لـ SafeKit"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: نشر مجموعات farm عالية التوافر"
    description: "كيف يطبّق SafeKit مجموعة farm مع موازنة حمل الشبكة والتحويل التلقائي عند الأعطال (failover)."
    uploadDate: "2026-02-26T00:00:00+01:00"
    duration: 304
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "عقدتان مع Apache"
        start: 0
      - name: "إعداد المجموعة والوحدة farm.safe"
        start: 12
      - name: "بدء موازنة حمل الشبكة واختبارها، والتحويل التلقائي عند العطل"
        start: 153
---

# مجموعة farm من SafeKit: عرض توضيحي لموازنة حمل الشبكة {#farm-cluster-network-load-balancing-demo}

كيف يطبّق SafeKit مجموعة farm مع موازنة حمل الشبكة والتحويل التلقائي عند الأعطال (failover).

## شاهد الفيديو {#watch-the-video}

{{< safekit-video >}}

## نظرة عامة {#overview}

كيف يطبّق SafeKit مجموعة farm مع موازنة حمل الشبكة والتحويل التلقائي عند الأعطال (failover).

يستخدم السيناريو عقدتين (nodes) تشغّلان خادم الويب Apache. تقوم بإعداد المجموعة (cluster) والوحدة farm.safe، ثم تشغّل الوحدة وتتحقق من كيفية توزيع حركة الشبكة بين العقدتين. ويختبر الفصل الأخير التحويل التلقائي (failover) عند تعطل إحدى العقد: إذ تواصل العقدة المتبقية خدمة الطلبات.

ينقسم الفيديو إلى 3 فصول: عقدتان مع Apache، إعداد المجموعة والوحدة farm.safe وبدء موازنة حمل الشبكة واختبارها، والتحويل التلقائي عند العطل.

مدة الفيديو 5:04 وهو باللغة الإنجليزية. يمكن تنزيل فيديو العرض التوضيحي المستخدم في الفيديو أدناه. لمزيد من التعمق، تابع الصفحات ذات الصلة في نهاية هذه الصفحة أو أجرِ الاختبارات المجانية على منصة التدريب SafeKit.

## ما الذي ستتعلمه {#what-you-will-learn}

- كيفية إعداد المجموعة والوحدة farm.safe
- كيف توزّع موازنة حمل الشبكة حركة المرور
- كيفية اختبار التحويل التلقائي عند حدوث عطل

## فصول الفيديو {#chapters}

انقر على أحد الفصول لفتح الفيديو عند هذه النقطة على YouTube.

{{< safekit-video-chapters >}}

## تنزيل المواد {#download}

- [فيديو العرض التوضيحي (mp4)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/safekit-farm-demo.mp4>)
- [منصة التدريب SafeKit، مع اختبارات وشهادة مجانية](<https://training.my.evidian.com/>)

## صفحات ذات صلة {#related}

- [مجموعة SafeKit farm: موازنة حمل الشبكة وتجاوز الفشل](/ar/architectures/network-load-balancing-cluster/)
- [موازنة حمل وتجاوز فشل مدمجان لـ Apache](/ar/solutions/apache-load-balancing-failover-2/)
- [اختبار عنوان IP الافتراضي لمجموعة SafeKit farm](/ar/best-practises/test-load-balancing-vip-farm/)
- [جميع فيديوهات التدريب على SafeKit](/ar/training/)

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}
