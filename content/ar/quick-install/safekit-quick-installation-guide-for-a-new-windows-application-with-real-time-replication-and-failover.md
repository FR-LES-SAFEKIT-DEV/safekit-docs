---
title: "تثبيت SafeKit للتوافر العالي لـ Windows (mirror.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe على Windows للنسخ في الوقت الفعلي وتجاوز الفشل التلقائي لتطبيقك على خادمين."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع Windows عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/Windows, التثبيت على حلول SafeKit/Windows (mirror.safe), تهيئة حل SafeKit/Windows خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--windows-solution, installation-on-the-safekit--windows-solutions-mirrorsafe, step-by-step-configuration-of-the-safekit--windows-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "التوافر العالي لنظام Windows مع SafeKit: خادمان يشغّلان تطبيقات سطح المكتب مع النسخ المتماثل في الوقت الحقيقي، ومستخدمون متصلون عبر عنوان IP افتراضي"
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

# تثبيت SafeKit للتوافر العالي لـ Windows (mirror.safe) {#install-safekit-for-windows-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe على Windows للنسخ في الوقت الفعلي وتجاوز الفشل التلقائي لتطبيقك على خادمين.

</div>

![التوافر العالي لنظام Windows مع SafeKit: خادمان يشغّلان تطبيقات سطح المكتب مع النسخ المتماثل في الوقت الحقيقي، ومستخدمون متصلون عبر عنوان IP افتراضي](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ Windows (mirror.safe)](/images/ar/safekit-windows-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="Windows" mod="mirror"  %}}
 

## نظرة عامة على حل SafeKit/Windows {#overview-of-the-safekit--windows-solution}

الحل موضح هنا: **💡 [أبسط حل لتوفرية عالية Windows: النسخ المتماثل المتزامن والتحويل التلقائي في حالة الفشل لعقدتين](</ar/solutions/windows-high-availability-software-synchronous-replication-failover/>)**

## التثبيت على حلول SafeKit/Windows (mirror.safe) {#installation-on-the-safekit--windows-solutions-mirrorsafe}

### المتطلبات الأساسية {#prerequisites}

  * يجب أن يكون التطبيق الذي تريد إعادة تشغيله في SafeKit مثبتًا على عقدتين (أجهزة افتراضية أو خوادم فعلية).



{{%  insert-safekit-installation-package-windows-ar app="" mod="mirror"  %}}
 

ملاحظة: يتم تسليم وحدة **mirror.safe** العامة التي ستقوم بتكوينها داخل الحزمة.

## تهيئة حل SafeKit/Windows خطوة بخطوة {#step-by-step-configuration-of-the-safekit--windows-solution}


{{%  insert-safekit-82-configuration-ar app="Windows" mod="mirror"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-ar  %}}