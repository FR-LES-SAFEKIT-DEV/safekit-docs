---
title: "وحدة mirror في SafeKit: userconfig.xml والسكربتات"
canonical: "https://safekit.eviden.com/ar/training/safekit-mirror-module/"
description: "وحدة mirror في SafeKit بالتفصيل: سكربتات إعادة التشغيل، والمعاملات الداخلية في userconfig.xml، والتشغيل."
category: "training"
lang: "ar"
topics: "شاهد الفيديو, نظرة عامة, ما الذي ستتعلمه, فصول الفيديو, تنزيل المواد, صفحات ذات صلة"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/SmWwVUYsx9Q/maxresdefault.jpg"
image_alt: "وحدة mirror في SafeKit: userconfig.xml والسكربتات"
schemaType: "TechArticle"
trainingui:
  duration: "المدة"
  language: "اللغة"
  subtitles: "الترجمة"
  video_language: "الإنجليزية"
  part_of: "هذا الفيديو جزء من التدريب المجاني عبر الإنترنت والشهادة المجانية لـ SafeKit"
  part_of_link: "التدريب المجاني عبر الإنترنت والشهادة المجانية لـ SafeKit"
videos:
  - id: "SmWwVUYsx9Q"
    name: "وحدة mirror في SafeKit"
    description: "وحدة mirror في SafeKit بالتفصيل: سكربتات إعادة التشغيل، والمعاملات الداخلية في userconfig.xml، والتشغيل."
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1614
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "نظرة عامة"
        start: 0
      - name: "نظرة عامة على userconfig.xml"
        start: 179
      - name: "النبضات (<hearbeat>)"
        start: 217
      - name: "عنوان IP الافتراضي (<vip>)"
        start: 292
      - name: "النسخ المتماثل للملفات في الوقت الفعلي (<rfs>)"
        start: 583
      - name: "كيف يعمل النسخ المتماثل للملفات في الوقت الفعلي؟"
        start: 738
      - name: "سكربتات start_prim / stop_prim"
        start: 965
      - name: "انتقالات حالة mirror"
        start: 1146
---

# وحدة mirror في SafeKit: userconfig.xml والسكربتات {#safekit-mirror-module}

وحدة mirror في SafeKit بالتفصيل: سكربتات إعادة التشغيل، والمعاملات الداخلية في userconfig.xml، والتشغيل.

## شاهد الفيديو {#watch-the-video}

{{< safekit-video >}}

## نظرة عامة {#overview}

وحدة mirror في SafeKit بالتفصيل: سكربتات إعادة التشغيل، والمعاملات الداخلية في userconfig.xml، والتشغيل.

هذا شرح معمّق لمن يقومون بإعداد وحداتهم الخاصة. يستعرض الفيديو الملف userconfig.xml لوحدة mirror: النبضات (heartbeats)، وعنوان IP الافتراضي، والنسخ المتماثل للملفات في الوقت الفعلي وآلية عمله، ثم سكربتَي إعادة التشغيل start_prim وstop_prim وانتقالات حالة mirror. يُنصح بامتلاك معرفة أساسية بوحدة التحكم عبر الويب.

ينقسم الفيديو إلى 8 فصول: نظرة عامة، نظرة عامة على userconfig.xml، النبضات (&lt;hearbeat&gt;)، عنوان IP الافتراضي (&lt;vip&gt;)، النسخ المتماثل للملفات في الوقت الفعلي (&lt;rfs&gt;)، كيف يعمل النسخ المتماثل للملفات في الوقت الفعلي؟، سكربتات start_prim / stop_prim وانتقالات حالة mirror.

مدة الفيديو 26:54 وهو باللغة الإنجليزية. يمكن تنزيل شرائح PowerPoint المستخدمة في الفيديو أدناه. لمزيد من التعمق، تابع الصفحات ذات الصلة في نهاية هذه الصفحة أو أجرِ الاختبارات المجانية على منصة التدريب SafeKit.

## ما الذي ستتعلمه {#what-you-will-learn}

- بنية الملف userconfig.xml لوحدة mirror
- كيفية إعداد النبضات وعنوان IP الافتراضي والنسخ المتماثل للملفات في الوقت الفعلي
- كيف تعمل السكربتات start_prim وstop_prim
- انتقالات حالة mirror

## فصول الفيديو {#chapters}

انقر على أحد الفصول لفتح الفيديو عند هذه النقطة على YouTube.

{{< safekit-video-chapters >}}

## تنزيل المواد {#download}

- [شرائح PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/6-mirror-module-en.pptx>)
- [منصة التدريب SafeKit، مع اختبارات وشهادة مجانية](<https://training.my.evidian.com/>)

## صفحات ذات صلة {#related}

- [مجموعة SafeKit mirror: نسخ متماثل فوري وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
- [كيف يعمل عنوان IP الافتراضي في مجموعة؟](/ar/best-practises/how-a-virtual-ip-address-works/)
- [اختبار عنوان IP الافتراضي لمجموعة SafeKit mirror](/ar/best-practises/test-primary-backup-vip-mirror/)
- [جميع فيديوهات التدريب على SafeKit](/ar/training/)

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}
