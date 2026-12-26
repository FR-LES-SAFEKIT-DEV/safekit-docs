---
title: "مدقّقات SafeKit: اكتشاف الأعطال وإعادة التشغيل"
canonical: "https://safekit.eviden.com/ar/training/safekit-checkers/"
description: "مدقّقات (checkers) SafeKit التي تُطبَّق على وحدات mirror وfarm معاً، بما في ذلك مدقّقات إعادة التشغيل."
category: "training"
lang: "ar"
topics: "شاهد الفيديو, نظرة عامة, ما الذي ستتعلمه, فصول الفيديو, تنزيل المواد, صفحات ذات صلة"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/Ru-YyPmIQa0/maxresdefault.jpg"
image_alt: "مدقّقات SafeKit: اكتشاف الأعطال وإعادة التشغيل"
schemaType: "TechArticle"
trainingui:
  duration: "المدة"
  language: "اللغة"
  subtitles: "الترجمة"
  video_language: "الإنجليزية"
  part_of: "هذا الفيديو جزء من التدريب المجاني عبر الإنترنت والشهادة المجانية لـ SafeKit"
  part_of_link: "التدريب المجاني عبر الإنترنت والشهادة المجانية لـ SafeKit"
videos:
  - id: "Ru-YyPmIQa0"
    name: "مدقّقات SafeKit"
    description: "مدقّقات (checkers) SafeKit التي تُطبَّق على وحدات mirror وfarm معاً، بما في ذلك مدقّقات إعادة التشغيل."
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1234
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "نظرة عامة"
        start: 0
      - name: "مدقّق مراقبة العمليات والخدمات (<errd>)"
        start: 248
      - name: "مدقّقات واجهة الشبكة وعنوان IP الافتراضي (<intf> و<ip>)"
        start: 418
      - name: "مدقّق مخصص مبني على سكربت المستخدم (<custom>)"
        start: 491
      - name: "مدقّق split brain في حالة عزل الشبكة (<splitbrain>)"
        start: 638
      - name: "المدقّقات <tcp> و<ping> و<module>"
        start: 774
      - name: "انتقالات حالة الوحدة مع المدقّقات"
        start: 998
---

# مدقّقات SafeKit: اكتشاف الأعطال وإعادة التشغيل {#safekit-checkers}

مدقّقات (checkers) SafeKit التي تُطبَّق على وحدات mirror وfarm معاً، بما في ذلك مدقّقات إعادة التشغيل.

## شاهد الفيديو {#watch-the-video}

{{< safekit-video >}}

## نظرة عامة {#overview}

مدقّقات (checkers) SafeKit التي تُطبَّق على وحدات mirror وfarm معاً، بما في ذلك مدقّقات إعادة التشغيل.

المدقّقات هي الجزء من الوحدة الذي يكتشف الأعطال ويقرر إعادة التشغيل أو التحويل التلقائي. يعرض الفيديو المدقّق errd للعمليات والخدمات، ومدقّقات الواجهة وعنوان IP الافتراضي، والمدقّقات المخصصة المبنية على سكربت المستخدم، ومدقّق split brain المستخدم في حالة عزل الشبكة، ومدقّقات tcp وping والوحدة، وكيف تتغير حالة الوحدة مع المدقّقات.

ينقسم الفيديو إلى 7 فصول: نظرة عامة، مدقّق مراقبة العمليات والخدمات (&lt;errd&gt;)، مدقّقات واجهة الشبكة وعنوان IP الافتراضي (&lt;intf&gt; و&lt;ip&gt;)، مدقّق مخصص مبني على سكربت المستخدم (&lt;custom&gt;)، مدقّق split brain في حالة عزل الشبكة (&lt;splitbrain&gt;)، المدقّقات &lt;tcp&gt; و&lt;ping&gt; و&lt;module&gt; وانتقالات حالة الوحدة مع المدقّقات.

مدة الفيديو 20:34 وهو باللغة الإنجليزية. يمكن تنزيل شرائح PowerPoint المستخدمة في الفيديو أدناه. لمزيد من التعمق، تابع الصفحات ذات الصلة في نهاية هذه الصفحة أو أجرِ الاختبارات المجانية على منصة التدريب SafeKit.

## ما الذي ستتعلمه {#what-you-will-learn}

- كيفية مراقبة العمليات والخدمات باستخدام المدقّق errd
- كيفية فحص واجهات الشبكة وعناوين IP الافتراضية
- كيفية كتابة مدقّق مخصص واستخدام مدقّق split brain
- كيف تتغير حالات الوحدة مع المدقّقات

## فصول الفيديو {#chapters}

انقر على أحد الفصول لفتح الفيديو عند هذه النقطة على YouTube.

{{< safekit-video-chapters >}}

## تنزيل المواد {#download}

- [شرائح PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/8-checkers-en.pptx>)
- [منصة التدريب SafeKit، مع اختبارات وشهادة مجانية](<https://training.my.evidian.com/>)

## صفحات ذات صلة {#related}

- [نبضة heartbeat وتجاوز الفشل والنصاب في مجموعة](/ar/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
- [انقطاع الكهرباء وعزل الشبكة في مجموعة](/ar/best-practises/power-outage-and-network-isolation-in-a-cluster/)
- [جميع فيديوهات التدريب على SafeKit](/ar/training/)

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}
