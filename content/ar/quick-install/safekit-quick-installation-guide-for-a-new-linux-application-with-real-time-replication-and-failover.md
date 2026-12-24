---
title: "تثبيت SafeKit للتوافر العالي لـ Linux (mirror.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe على Linux للنسخ في الوقت الفعلي وتجاوز الفشل التلقائي لتطبيقك على خادمين."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع Linux عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/Linux, تثبيت حل SafeKit/Linux (mirror.safe), إعداد حل SafeKit/Linux خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--linux-solution, installation-of-the-safekit--linux-solution-mirrorsafe, step-by-step-configuration-of-the-safekit--linux-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "التوافر العالي لنظام Linux مع SafeKit: خادمان يشغّلان تطبيقات سطر الأوامر مع النسخ المتماثل في الوقت الحقيقي، ومستخدمون متصلون عبر عنوان IP افتراضي"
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

# تثبيت SafeKit للتوافر العالي لـ Linux (mirror.safe) {#install-safekit-for-linux-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe على Linux للنسخ في الوقت الفعلي وتجاوز الفشل التلقائي لتطبيقك على خادمين.

</div>

![التوافر العالي لنظام Linux مع SafeKit: خادمان يشغّلان تطبيقات سطر الأوامر مع النسخ المتماثل في الوقت الحقيقي، ومستخدمون متصلون عبر عنوان IP افتراضي](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ Linux (mirror.safe)](/images/ar/safekit-linux-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="Linux" mod="mirror"  %}}
 

## نظرة عامة على حل SafeKit/Linux {#overview-of-the-safekit--linux-solution}

الحلول موصوفة هنا: **💡 [أبسط حل لضمان التوافر العالي Linux: النسخ المتزامن وإعادة التوجيه بين عقدتين](</ar/solutions/linux-high-availability-software-synchronous-replication-failover/>).  
**

## تثبيت حل SafeKit/Linux (mirror.safe) {#installation-of-the-safekit--linux-solution-mirrorsafe}

### المتطلبات الأساسية {#prerequisites}

  * يجب أن يكون التطبيق الذي تريد إعادة تشغيله في SafeKit مثبتًا على عقدتين (أجهزة افتراضية أو خوادم فعلية).



{{%  insert-safekit-installation-package-linux-ar app="" mod="mirror"  %}}
 

ملاحظة: يتم تسليم وحدة **mirror.safe** العامة التي ستقوم بتكوينها داخل الحزمة.

## إعداد حل SafeKit/Linux خطوة بخطوة {#step-by-step-configuration-of-the-safekit--linux-solution}


{{%  insert-safekit-82-configuration-ar app="Linux" mod="mirror"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-ar  %}}