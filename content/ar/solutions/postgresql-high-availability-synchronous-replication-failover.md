---
title: "التوافر العالي لـ PostgreSQL دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "التوفر العالي لـ PostgreSQL مع SafeKit: مجموعة من عقدتين مع نسخ متزامن وتجاوز فشل تلقائي على Windows أو Linux، دون SAN."
category: "solutions"
lang: "ar"
topics: "التوافر العالي من SafeKit: المزايا الرئيسية, كيف تعمل مجموعة mirror من SafeKit لـ PostgreSQL؟, قيود التوافر العالي في SafeKit, مقارنة: SafeKit مقابل حلول التجميع الأخرى, دليل فيديو: تكوين مجموعة SafeKit mirror, كيف ينفذ SafeKit مجموعة عالية التوافر لـ PostgreSQL بدون SAN؟, التوافر العالي الأصلي لـ PostgreSQL وSafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-postgresql-high-availability-vs-safekit"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 27 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}]
schemaApplications: ["PostgreSQL"]
---

# التوافر العالي لـ PostgreSQL دون فقدان البيانات {#postgresql-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

يحمي SafeKit قاعدة بيانات PostgreSQL باستخدام عنقود Mirror من خادمين يعتمد على النسخ المتماثل المتزامن وتجاوز الفشل التلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل PostgreSQL على الخادم الآخر. يعمل الحل على Windows وLinux.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-ar app="PostgreSQL" guide="/ar/quick-install/safekit-quick-installation-guide-with-postgresql/" img="/images/ar/safekit-postgresql-1024.svg"  %}}

## التوافر العالي الأصلي لـ PostgreSQL وSafeKit {#native-postgresql-high-availability-vs-safekit}

يوفر PostgreSQL خيارات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل الحاجة إلى نسخ متماثلة قابلة للقراءة أو أكثر من عقدتين أو تجاوز فشل سريع جدًا لقاعدة البيانات. أما **SafeKit** فهو أبسط عندما تريد حلًا واحدًا بعقدتين يحمي قاعدة البيانات أو التطبيق مع ملفاته، مع أي إصدار ودون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
PostgreSQL streaming replication | لا: يدوي أو بأداة خارجية | خادمان | قاعدة البيانات فقط  
Patroni | نعم | خادما قاعدة بيانات + مجموعة etcd من 3 عقد | قاعدة البيانات فقط؛ عدة مكونات (Patroni وetcd ووكيل)  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: قاعدة البيانات وخدمات التطبيق الأخرى ومجلدات بياناتها؛ جميع الإصدارات  

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}