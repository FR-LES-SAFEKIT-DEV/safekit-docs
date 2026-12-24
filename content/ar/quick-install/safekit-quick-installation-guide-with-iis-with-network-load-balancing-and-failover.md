---
title: "تثبيت SafeKit لموازنة الحمل لـ IIS (iisfarm.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-iis-with-network-load-balancing-and-failover/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit iis_farm.safe على Windows لموازنة أحمال الشبكة وتجاوز الفشل لخوادم الويب IIS على عنوان IP افتراضي."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع IIS عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/IIS, تثبيت حل SafeKit/IIS على Windows (iisfarm.safe), تهيئة حل SafeKit/IIS خطوة بخطوة, عرض حل SafeKit farm"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--iis-solution, installation-of-the-safekit--iis-solution-on-windows-iis_farmsafe, step-by-step-configuration-of-the-safekit--iis-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "مزرعة خوادم ويب مع SafeKit: توزيع حركة الإنترنت على أربعة خوادم ويب تخدم المستخدمين على مختلف الأجهزة"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# تثبيت SafeKit لموازنة الحمل لـ IIS (iis_farm.safe) {#install-safekit-for-iis-load-balancing-iis_farmsafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit iis_farm.safe على Windows لموازنة أحمال الشبكة وتجاوز الفشل لخوادم الويب IIS على عنوان IP افتراضي.

</div>

![مزرعة خوادم ويب مع SafeKit: توزيع حركة الإنترنت على أربعة خوادم ويب تخدم المستخدمين على مختلف الأجهزة](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![تثبيت SafeKit لموازنة الحمل لـ IIS (iisfarm.safe)](/images/ar/safekit-farm-iis-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ar app="IIS" mod="iis_farm"  %}}
 

## نظرة عامة على حل SafeKit/IIS {#overview-of-the-safekit--iis-solution}

يُوصَف الحل هنا: **💡 [SafeKit: برنامج متكامل لموازنة تحميل IIS وتوفير التوافر العالي](</ar/solutions/iis-load-balancing-failover/>)**.

## تثبيت حل SafeKit/IIS على Windows (iis_farm.safe) {#installation-of-the-safekit--iis-solution-on-windows-iis_farmsafe}

### المتطلبات الأساسية {#prerequisites}

  * يجب تثبيت IIS على عقدتين أو أكثر (أجهزة افتراضية أو خوادم فعلية).



{{%  insert-safekit-installation-package-windows-ar app="IIS" mod="iis_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-ar app="IIS" mod="iis_farm"  %}}
 

## تهيئة حل SafeKit/IIS خطوة بخطوة {#step-by-step-configuration-of-the-safekit--iis-solution}


{{%  insert-safekit-82-farm-configuration-ar app="IIS" mod="iis_farm"  %}}
 

## عرض حل SafeKit <span class="notranslate farm-term" translate="no">farm</span> {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ar  %}}

{{%  insert-safekit-hub-ar app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-ar  %}}