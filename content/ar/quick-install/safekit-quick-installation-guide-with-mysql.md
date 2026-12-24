---
title: "تثبيت SafeKit للتوافر العالي لـ MySQL (mysql.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-mysql/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit mysql.safe للنسخ في الوقت الفعلي وتجاوز الفشل التلقائي لـ MySQL على Windows أو Linux."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع MySQL عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/MySQL, تثبيت حل SafeKit/MySQL على نظامي التشغيل Windows و Linux (mysql.safe), إعداد حل SafeKit/MySQL Server خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mysql-solution, installation-of-the-safekit--mysql-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mysql-server-solution, demonstration-of-the-safekit-mirror-solution"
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

# تثبيت SafeKit للتوافر العالي لـ MySQL (mysql.safe) {#install-safekit-for-mysql-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

يوضح هذا الدليل كيفية تثبيت وحدة SafeKit mysql.safe وإعدادها لحماية قاعدة بيانات MySQL باستخدام النسخ المتماثل المتزامن وتجاوز الفشل التلقائي.

اتبع الخطوات أدناه لإعداد عنقود Mirror من خادمين دون تخزين مشترك.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ MySQL (mysql.safe)](/images/ar/safekit-mysql-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="MySQL" mod="mysql"  %}}
 

## نظرة عامة على حل SafeKit/MySQL {#overview-of-the-safekit--mysql-solution}

الحل موضح هنا: **💡 [أبسط طريقة لتحقيق التوافر العالي MySQL: النسخ المتزامن ثنائي العقدة والتحويل التلقائي عند الفشل](</ar/solutions/mysql-high-availability-synchronous-replication-failover/>)**.

## تثبيت حل SafeKit/MySQL على نظامي التشغيل Windows و Linux (mysql.safe) {#installation-of-the-safekit--mysql-solution-on-windows-and-linux-mysqlsafe}

### المتطلبات الأساسية {#prerequisites}

  * تحتاج إلى تثبيت MySQL على عقدتين (جهازين افتراضيين أو خادمين فعليين).



{{%  insert-safekit-installation-package-windows-ar app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-ar app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-ar app="MySQL" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-ar app="MySQL" mod="mysql"  %}}
 

## إعداد حل SafeKit/MySQL Server خطوة بخطوة {#step-by-step-configuration-of-the-safekit--mysql-server-solution}


{{%  insert-safekit-82-configuration-ar app="MySQL" mod="mysql"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}