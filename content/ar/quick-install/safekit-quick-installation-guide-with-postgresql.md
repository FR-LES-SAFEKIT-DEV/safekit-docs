---
title: "تثبيت SafeKit للتوافر العالي لـ PostgreSQL (postgresql.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-postgresql/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit postgresql.safe للنسخ في الوقت الفعلي وتجاوز الفشل التلقائي لـ PostgreSQL على Windows أو Linux."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع PostgreSQL عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/PostgreSQL, تثبيت حل SafeKit/PostgreSQL على نظامي التشغيل Windows و Linux (postgresql.safe), إعداد حل SafeKit/PostgreSQL خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--postgresql-solution, installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe, step-by-step-configuration-of-the-safekit--postgresql-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 33 expressions"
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
videos:
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# تثبيت SafeKit للتوافر العالي لـ PostgreSQL (postgresql.safe) {#install-safekit-for-postgresql-high-availability-postgresqlsafe}

<div class="hero">

<div class="hero-copy">

يوضح هذا الدليل كيفية تثبيت وحدة SafeKit postgresql.safe وإعدادها لحماية قاعدة بيانات PostgreSQL باستخدام النسخ المتماثل المتزامن وتجاوز الفشل التلقائي.

اتبع الخطوات أدناه لإعداد عنقود Mirror من خادمين دون تخزين مشترك.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ PostgreSQL (postgresql.safe)](/images/ar/safekit-postgresql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="PostgreSQL" mod="postgresql.safe"  %}}
 

## نظرة عامة على حل SafeKit/PostgreSQL {#overview-of-the-safekit--postgresql-solution}

الحل موضح هنا: **💡 [أبسط طريقة لتحقيق التوافر العالي PostgreSQL: النسخ المتماثل المتزامن بين عقدتين وتجاوز الأعطال](</ar/solutions/postgresql-high-availability-synchronous-replication-failover/>)**.

## تثبيت حل SafeKit/PostgreSQL على نظامي التشغيل Windows و Linux (postgresql.safe) {#installation-of-the-safekit--postgresql-solution-on-windows-and-linux-postgresqlsafe}

### المتطلبات الأساسية {#prerequisites}

  * تحتاج إلى تثبيت PostgreSQL على عقدتين (أجهزة افتراضية أو خوادم فعلية).



{{%  insert-safekit-installation-package-windows-ar app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-windows-ar app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-installation-package-linux-ar app="PostgreSQL" mod="postgresql"  %}}

{{%  insert-safekit-82-installation-module-linux-ar app="PostgreSQL" mod="postgresql"  %}}
 

## إعداد حل SafeKit/PostgreSQL خطوة بخطوة {#step-by-step-configuration-of-the-safekit--postgresql-solution}


{{%  insert-safekit-82-configuration-ar app="PostgreSQL" mod="postgresql"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}