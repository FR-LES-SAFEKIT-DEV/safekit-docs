---
title: "التوافر العالي لـ SQL Server دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "التوفر العالي لـ SQL Server مع SafeKit: مجموعة من عقدتين مع نسخ متزامن وتجاوز فشل تلقائي، لجميع الإصدارات، دون SAN."
category: "solutions"
lang: "ar"
topics: "التوافر العالي من SafeKit: المزايا الرئيسية, كيف تعمل مجموعة mirror من SafeKit لـ Microsoft SQL Server؟, قيود التوافر العالي SafeKit, مقارنة: SafeKit مقابل حلول التجميع الأخرى, دليل فيديو: تكوين مجموعة SafeKit mirror, كيف ينفذ SafeKit مجموعة عالية التوافر لـ Microsoft SQL Server بدون SAN؟"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster"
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
schemaApplications: ["Microsoft SQL Server"]
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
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

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}