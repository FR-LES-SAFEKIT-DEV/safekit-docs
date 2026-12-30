---
title: "التوافر العالي لـ SQL Server دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "التوفر العالي لـ SQL Server مع SafeKit: مجموعة من عقدتين مع نسخ متزامن وتجاوز فشل تلقائي، لجميع الإصدارات، دون SAN."
category: "solutions"
lang: "ar"
topics: "التوافر العالي من SafeKit: المزايا الرئيسية, كيف تعمل مجموعة mirror من SafeKit لـ Microsoft SQL Server؟, قيود التوافر العالي في SafeKit, مقارنة: SafeKit مقابل حلول التجميع الأخرى, دليل فيديو: تكوين مجموعة SafeKit mirror, كيف ينفذ SafeKit مجموعة عالية التوافر لـ Microsoft SQL Server بدون SAN؟, التوافر العالي الأصلي لـ SQL Server وSafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-sqlserver-high-availability-vs-safekit"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# التوافر العالي لـ SQL Server دون فقدان البيانات {#sql-server-high-availability-with-zero-data-loss}


<div class="hero">

<div class="hero-copy">

يحمي SafeKit قاعدة بيانات Microsoft SQL Server باستخدام عنقود Mirror من خادمين يعتمد على النسخ المتماثل المتزامن وتجاوز الفشل التلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل SQL Server على الخادم الآخر. يعمل الحل مع جميع إصدارات SQL Server.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

{{%  insert-safekit-solution-mirror-2-ar app="Microsoft SQL Server" guide="/ar/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/" img="/images/ar/safekit-sql-server-6-1024.svg"  %}}

## التوافر العالي الأصلي لـ SQL Server وSafeKit {#native-sqlserver-high-availability-vs-safekit}

يوفر SQL Server خيارات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل الحاجة إلى نسخ متماثلة قابلة للقراءة أو أكثر من عقدتين أو تجاوز فشل سريع جدًا لقاعدة البيانات. أما **SafeKit** فهو أبسط عندما تريد حلًا واحدًا بعقدتين يحمي قاعدة البيانات أو التطبيق مع ملفاته، مع أي إصدار ودون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
SQL Server Always On availability groups | نعم | خادمان + شاهد النصاب | Enterprise Edition (مجموعات توافر أساسية في Standard Edition: قاعدة بيانات واحدة لكل مجموعة)  
SQL Server Always On failover cluster instances | نعم | خادمان + شاهد النصاب | تخزين مشترك  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: قاعدة البيانات وخدمات التطبيق الأخرى ومجلدات بياناتها؛ جميع الإصدارات  

لمعرفة المزيد: [SafeKit، بديل لـ Always On لإصداري SQL Server Express وStandard](</ar/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

Microsoft وSQL Server علامتان تجاريتان لمجموعة شركات Microsoft.

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}