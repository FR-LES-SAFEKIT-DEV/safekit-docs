---
title: "كيفية إعداد خوادم مكررة ببرنامج فقط"
canonical: "https://safekit.eviden.com/ar/best-practises/how-to-implement-redundant-servers-with-a-simple-software-windows-linux/"
description: "كيفية تنفيذ خوادم مكررة بالبرمجيات فقط: يوفر SafeKit النسخ في الوقت الفعلي وتجاوز الفشل التلقائي على Windows و Linux، دون قرص مشترك."
category: "best-practises"
lang: "ar"
topics: "كيفية تطبيق خوادم احتياطية نشطة/خاملة مع النسخ المتماثل في الوقت الفعلي وتجاوز الفشل؟, كيفية تطبيق خوادم احتياطية نشطة/نشطة مع موازنة تحميل الشبكة وتجاوز الفشل؟"
hashpart: "how-to-implement-activepassive-redundant-servers-with-real-time-replication-and-failover, how-to-implement-activeactive-redundant-servers-with-network-load-balancing-and-failover"
translation: "translate_md 2026-11-19.2 | glossaire 2026-11-19.30 | Translation LLM | 44 expressions"
image: "/images/en/safekit-how-to-implement-redundant-servers.jpg"
display_image: "/images/en/safekit-how-to-implement-redundant-servers.webp"
image_alt: "خادمان متكرران يحميهما برنامج SafeKit مع النسخ المتماثل في الوقت الحقيقي والتبديل عند الفشل"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# كيفية إعداد خوادم مكررة ببرنامج فقط {#how-to-set-up-redundant-servers-with-software-only}

<div class="hero">

<div class="hero-copy">

كيفية تنفيذ خوادم مكررة بالبرمجيات فقط: يوفر SafeKit النسخ في الوقت الفعلي وتجاوز الفشل التلقائي على Windows و Linux، دون قرص مشترك.

</div>

![خادمان متكرران يحميهما برنامج SafeKit مع النسخ المتماثل في الوقت الحقيقي والتبديل عند الفشل](/images/en/safekit-how-to-implement-redundant-servers.webp)

</div>

![خوادم مكررة مع SafeKit على Windows وLinux: النسخ وتجاوز الفشل بنمط نشط واحتياطي، أو موازنة حمل جلسات TCP بنمط نشط ونشط](/images/ar/redundant-servers-with-software-only.svg "w:728")

## كيفية تطبيق خوادم احتياطية نشطة/خاملة مع النسخ المتماثل في الوقت الفعلي وتجاوز الفشل؟ {#how-to-implement-activepassive-redundant-servers-with-real-time-replication-and-failover}

### مجموعة mirror SafeKit {#the-safekit-mirror-cluster}

في مجموعة mirror، يتم تثبيت برنامج SafeKit على خادمين. تكون الخوادم مادية أو افتراضية. وتعمل بنظام Windows أو Linux، محليًا أو في السحابة. الخادم الأساسي هو الخادم النشط. وهو يشغل التطبيق الحرج. الخادم الثانوي هو خادم احتياطي سلبي. ويتلقى في الوقت الفعلي جميع التغييرات التي يجريها التطبيق في ملفاته. يتصل العملاء بعنوان [IP ظاهري](</ar/best-practises/how-a-virtual-ip-address-works/#virtual-ip-same-subnet-failover>). إذا تعطل الخادم الأساسي، يعيد SafeKit تشغيل التطبيق الحرج تلقائيًا على الخادم الثانوي. يصبح هذا الخادم أساسيًا ويتولى عنوان IP الظاهري. وعندما يعاد تشغيل الخادم المتعطل، يعيد SafeKit مزامنة بياناته تلقائيًا. ثم يصبح هذا الخادم هو الخادم الاحتياطي السلبي، في الحالة الثانوية.

## كيفية تطبيق خوادم احتياطية نشطة/نشطة مع موازنة تحميل الشبكة وتجاوز الفشل؟ {#how-to-implement-activeactive-redundant-servers-with-network-load-balancing-and-failover}

### مجموعة SafeKit <span class="notranslate farm-term" translate="no">farm</span> {#the-safekit-farm-cluster}

في مجموعة <span class="notranslate farm-term" translate="no">farm</span>، يتم تثبيت برنامج SafeKit على عدة خوادم احتياطية. تعمل الخوادم بنظام Windows أو Linux، محليًا أو في السحابة. جميع الخوادم الاحتياطية نشطة. وهي تشغل نفس تطبيق الواجهة الأمامية الحرج. يتصل العملاء بعنوان [IP ظاهري](</ar/best-practises/how-a-virtual-ip-address-works/#vip-load-balancing-same-subnet>). يتم موازنة أحمال جلسات TCP بين جميع الخوادم الاحتياطية. إذا تعطل أحد الخوادم، يقوم SafeKit تلقائيًا بإعادة تكوين موازنة أحمال جلسات TCP بين الخوادم النشطة المتبقية. عندما تتم إعادة تشغيل الخادم المعطل، يقوم SafeKit تلقائيًا بإعادة دمجه كخادم احتياطي نشط. ثم يستقبل هذا الخادم جلسات TCP جديدة.


{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}