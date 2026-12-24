---
title: "تثبيت SafeKit للتوافر العالي لـ Oracle (oracle.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-oracle/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit oracle.safe للنسخ في الوقت الفعلي وتجاوز الفشل التلقائي لقواعد بيانات Oracle على Windows أو Linux."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع Oracle عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/Oracle, تثبيت حل SafeKit/Oracle على نظامي التشغيل Windows و Linux (oracle.safe), تهيئة حل SafeKit/Oracle خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--oracle-solution, installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe, step-by-step-configuration-of-the-safekit--oracle-solution, demonstration-of-the-safekit-mirror-solution"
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

# تثبيت SafeKit للتوافر العالي لـ Oracle (oracle.safe) {#install-safekit-for-oracle-high-availability-oraclesafe}

<div class="hero">

<div class="hero-copy">

يوضح هذا الدليل كيفية تثبيت وحدة SafeKit oracle.safe وإعدادها لحماية قاعدة بيانات Oracle باستخدام النسخ المتماثل المتزامن وتجاوز الفشل التلقائي.

اتبع الخطوات أدناه لإعداد عنقود Mirror من خادمين دون تخزين مشترك.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ Oracle (oracle.safe)](/images/ar/safekit-oracle-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="Oracle" mod="oracle"  %}}
 

## نظرة عامة على حل SafeKit/Oracle {#overview-of-the-safekit--oracle-solution}

الحل موضح هنا: **💡 [أبسط حلول التوافر العالي Oracle: النسخ المتماثل المتزامن والتحويل التلقائي بين عقدتين](</ar/solutions/oracle-high-availability-synchronous-replication-failover/>)**.

## تثبيت حل SafeKit/Oracle على نظامي التشغيل Windows و Linux (oracle.safe) {#installation-of-the-safekit--oracle-solution-on-windows-and-linux-oraclesafe}

### المتطلبات الأساسية {#prerequisites}

  * تحتاج إلى تثبيت Oracle على عقدتين (أجهزة افتراضية أو خوادم فعلية).



{{%  insert-safekit-installation-package-windows-ar app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-windows-ar app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-installation-package-linux-ar app="Oracle" mod="oracle"  %}}

{{%  insert-safekit-82-installation-module-linux-ar app="Oracle" mod="oracle"  %}}
 

## تهيئة حل SafeKit/Oracle خطوة بخطوة {#step-by-step-configuration-of-the-safekit--oracle-solution}


{{%  insert-safekit-82-configuration-ar app="Oracle" mod="oracle"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}