---
title: "مجموعة مع موازنة الحمل والنسخ المتطابق"
canonical: "https://safekit.eviden.com/ar/architectures/clustering-software-load-balancing-mirroring/"
description: "الجمع بين وحدات SafeKit farm و mirror: موازنة الأحمال توسّع الواجهة الأمامية بينما يحمي النسخ المتزامن بيانات الواجهة الخلفية، على Windows و Linux."
category: "architectures"
lang: "ar"
topics: "التوافر العالي وقابلية التوسع لتطبيقات الويب وقواعد البيانات الهامة باستخدام برنامج SafeKit للتجميع"
hashpart: "high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software"
translation: "translate_md 2026-11-21.2 | glossaire 2026-11-21.11 | Translation LLM | 44 expressions"
image: "/images/en/safekit-clustering-software-load-balancing-mirroring.jpg"
display_image: "/images/en/safekit-clustering-software-load-balancing-mirroring.webp"
image_alt: "بنية SafeKit متعددة الطبقات: عنقود farm للويب بموازنة أحمال برمجية على الخوادم، متصل بعنقود mirror لقاعدة البيانات ينسخ الأقراص المحلية في الوقت الحقيقي"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# مجموعة مع موازنة الحمل والنسخ المتطابق {#cluster-with-load-balancing-and-mirroring}

<div class="hero">

<div class="hero-copy">

الجمع بين وحدات SafeKit farm و mirror: موازنة الأحمال توسّع الواجهة الأمامية بينما يحمي النسخ المتزامن بيانات الواجهة الخلفية، على Windows و Linux.

</div>

![بنية SafeKit متعددة الطبقات: عنقود farm للويب بموازنة أحمال برمجية على الخوادم، متصل بعنقود mirror لقاعدة البيانات ينسخ الأقراص المحلية في الوقت الحقيقي](/images/en/safekit-clustering-software-load-balancing-mirroring.webp)

</div>

## التوافر العالي وقابلية التوسع لتطبيقات الويب وقواعد البيانات الهامة باستخدام برنامج SafeKit للتجميع {#high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software}

### موازنة التحميل، والنسخ المتطابق، وتجاوز الفشل {#load-balancing-mirroring-and-failover}


![تجميع SafeKit مع موازنة التحميل والنسخ المتطابق](/images/en/safekit-farm-mirror-300-4.png "w:300")


### مثال باستخدام برنامج SafeKit للتجميع {#example-with-the-safekit-clustering-software}

على سبيل المثال، باستخدام برنامج SafeKit للتجميع، يمكنك تطبيق موازنة التحميل لـ IIS والنسخ المتطابق لـ Microsoft SQL Server.

للقيام بذلك، قم بنشر وحدة <span class="notranslate farm-term" translate="no">farm</span> لـ IIS ووحدة mirror لـ Microsoft SQL Server. يتم تكوين كل وحدة بعنوان IP ظاهري خاص بها ونصوص إعادة التشغيل الخاصة بها.

يمكن نشر الوحدتين على مجموعة واحدة من خادمين، حيث يعمل كل من IIS وMicrosoft SQL Server. بدلاً من ذلك، يمكن نشر الوحدتين على مجموعتين منفصلتين بخوادم مختلفة.

باستخدام برنامج SafeKit للتجميع، يعمل النشر على نفس الخوادم أو على خوادم مختلفة بنفس الطريقة تمامًا.

### حلول عالية التوافر وقابلة للتوسع {#high-availability-and-scalability-solution}

يوفر برنامج SafeKit للتجميع حلاً بسيطًا عالي التوافر وقابلًا للتوسع لتطبيقات الويب وقواعد البيانات الهامة.

تتم إدارة موازنة تحميل الشبكة، ونسخ البيانات في الوقت الفعلي، وتجاوز الأعطال في التطبيقات بشكل متسق في منتج واحد.

على عكس تجميع الأجهزة، لا يتطلب برنامج تجميع SafeKit أقراصًا مشتركة أو شبكات SAN مكررة أو موازنات تحميل للأجهزة أو إصدارات مؤسسية من أنظمة التشغيل أو قواعد البيانات.


{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}