---
title: "تثبيت SafeKit لموازنة الحمل لـ NGINX (farm.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-nginx-with-network-load-balancing-and-failover/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit farm.safe على Windows أو Linux لموازنة أحمال الشبكة وتجاوز الفشل لخوادم NGINX."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع NGINX عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/NGINX, تثبيت حل SafeKit/NGINX على نظامي Windows و Linux (farm.safe), إعداد حل SafeKit/NGINX خطوة بخطوة, عرض حل SafeKit farm"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--nginx-solution, installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--nginx-solution, demonstration-of-the-safekit-farm-solution"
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

# تثبيت SafeKit لموازنة الحمل لـ NGINX (farm.safe) {#install-safekit-for-nginx-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit farm.safe على Windows أو Linux لموازنة أحمال الشبكة وتجاوز الفشل لخوادم NGINX.

</div>

![مزرعة خوادم ويب مع SafeKit: توزيع حركة الإنترنت على أربعة خوادم ويب تخدم المستخدمين على مختلف الأجهزة](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![تثبيت SafeKit لموازنة الحمل لـ NGINX (farm.safe)](/images/ar/safekit-farm-nginx-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-ar app="NGINX" mod="farm"  %}}
 

## نظرة عامة على حل SafeKit/NGINX {#overview-of-the-safekit--nginx-solution}

يُوصَف الحل هنا: **💡 [SafeKit: برنامج متكامل لموازنة تحميل NGINX وتوفير التوافر العالي](</ar/solutions/nginx-the-simplest-load-balancing-cluster-with-failover/>)**.

## تثبيت حل SafeKit/NGINX على نظامي Windows و Linux (farm.safe) {#installation-of-the-safekit--nginx-solution-on-windows-and-linux-farmsafe}

### المتطلبات الأساسية {#prerequisites}

  * تحتاج إلى تثبيت NGINX على عقدتين أو أكثر (أجهزة افتراضية أو خوادم فعلية).



{{%  insert-safekit-installation-package-windows-ar app="NGINX" mod="farm"  %}}

{{%  insert-safekit-installation-package-linux-ar app="NGINX" mod="farm"  %}}
 

ملاحظة: يتم تسليم وحدة **farm.safe** العامة التي ستقوم بتكوينها داخل الحزمة.

## إعداد حل SafeKit/NGINX خطوة بخطوة {#step-by-step-configuration-of-the-safekit--nginx-solution}


{{%  insert-safekit-82-farm-configuration-ar app="NGINX" mod="farm"  %}}
 

## عرض حل SafeKit <span class="notranslate farm-term" translate="no">farm</span> {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}