---
title: "تثبيت SafeKit للتوافر العالي لـ MariaDB (mysql.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-mariadb/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit mysql.safe للنسخ في الوقت الفعلي وتجاوز الفشل التلقائي لـ MariaDB على Windows أو Linux."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع MariaDB عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/MariaDB, تثبيت حل SafeKit/MariaDB على نظامي التشغيل Windows و Linux (mysql.safe), إعداد حل SafeKit/MariaDB خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--mariadb-solution, installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe, step-by-step-configuration-of-the-safekit--mariadb-solution, demonstration-of-the-safekit-mirror-solution"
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

# تثبيت SafeKit للتوافر العالي لـ MariaDB (mysql.safe) {#install-safekit-for-mariadb-high-availability-mysqlsafe}

<div class="hero">

<div class="hero-copy">

يوضح هذا الدليل كيفية تثبيت وحدة SafeKit mysql.safe وإعدادها لحماية قاعدة بيانات MariaDB باستخدام النسخ المتماثل المتزامن وتجاوز الفشل التلقائي.

اتبع الخطوات أدناه لإعداد عنقود Mirror من خادمين دون تخزين مشترك.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ MariaDB (mysql.safe)](/images/ar/safekit-mariadb-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="MariaDB" mod="mysql"  %}}
 

## نظرة عامة على حل SafeKit/MariaDB {#overview-of-the-safekit--mariadb-solution}

الحل موضح هنا: **💡 [أبسط طريقة لتحقيق التوافر العالي MariaDB: النسخ المتزامن وإعادة توجيه الأخطاء بعقدتين](</ar/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/>)**.

## تثبيت حل SafeKit/MariaDB على نظامي التشغيل Windows و Linux (mysql.safe) {#installation-of-the-safekit--mariadb-solution-on-windows-and-linux-mysqlsafe}

### المتطلبات الأساسية {#prerequisites}

  * تحتاج إلى تثبيت MariaDB على عقدتين (جهازين افتراضيين أو خادمين فعليين).



{{%  insert-safekit-installation-package-windows-ar app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-windows-ar app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-installation-package-linux-ar app="MariaDB" mod="mysql"  %}}

{{%  insert-safekit-82-installation-module-linux-ar app="MariaDB" mod="mysql"  %}}
 

## إعداد حل SafeKit/MariaDB خطوة بخطوة {#step-by-step-configuration-of-the-safekit--mariadb-solution}


{{%  insert-safekit-82-configuration-ar app="MariaDB" mod="mysql"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}