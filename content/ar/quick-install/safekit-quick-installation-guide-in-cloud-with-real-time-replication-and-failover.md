---
title: "تثبيت SafeKit للتوافر العالي في السحابة (mirror.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe في أي سحابة للنسخ في الوقت الفعلي وتجاوز الفشل بين جهازين افتراضيين Windows أو Linux."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع Cloud عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit / Cloud mirror, تثبيت حل mirror SafeKit / Cloud على نظامي التشغيل Windows و Linux (mirror.safe), إعداد حل mirror SafeKit / Cloud خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--cloud-mirror-solution, installation-of-the-safekit--cloud-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--cloud-mirror-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "التوافر العالي السحابي مع SafeKit: خادمان في منطقتي توافر سحابيتين مع النسخ المتماثل في الوقت الحقيقي والتبديل عند الفشل"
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

# تثبيت SafeKit للتوافر العالي في السحابة (mirror.safe) {#install-safekit-for-cloud-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe في أي سحابة للنسخ في الوقت الفعلي وتجاوز الفشل بين جهازين افتراضيين Windows أو Linux.

اتبع الخطوات أدناه لإعداد SafeKit لبيئتك السحابية.

</div>

![التوافر العالي السحابي مع SafeKit: خادمان في منطقتي توافر سحابيتين مع النسخ المتماثل في الوقت الحقيقي والتبديل عند الفشل](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![تثبيت SafeKit للتوافر العالي في السحابة (mirror.safe)](/images/ar/safekit-cloud-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="Cloud" mod="mirror"  %}}
 

## نظرة عامة على حل SafeKit / Cloud mirror {#overview-of-the-safekit--cloud-mirror-solution}

الحل موضح هنا: **💡 [التوافر العالي المستقل عن السحابة: النسخ المتماثل المتزامن والتحويل التلقائي SafeKit](</ar/solutions/cloud-high-availability-cluster-synchronous-replication-failover/>)**.

## تثبيت حل mirror SafeKit / Cloud على نظامي التشغيل Windows و Linux (mirror.safe) {#installation-of-the-safekit--cloud-mirror-solution-on-windows-and-linux-mirrorsafe}

### تكوين موازن تحميل السحابة {#configuration-of-the-cloud-load-balancer}

يجب تكوين موازن التحميل إذا كنت ترغب في تطبيق عنوان IP ظاهري.  
ويجب تكوين موازن التحميل لإرسال حزم الحالة بشكل دوري إلى العُقد.  
ولهذا الغرض، يوفر SafeKit فحصًا صحيًا يعمل داخل العُقد و

  * تُرجع قيمة OK عندما تكون حالة وحدة mirror PRIM (أخضر) أو ALONE (أخضر)
  * تُرجع "غير موجود" في جميع الحالات الأخرى


يجب عليك تكوين موازن تحميل السحابة باستخدام:

  * بروتوكول HTTP
  * المنفذ 9010، منفذ خادم الويب SafeKit
  * عنوان URL /var/modules/mirror/ready.txt (إذا كان mirror هو اسم الوحدة النمطية التي ستنشرها لاحقًا)


⚠️ لا تقم بتكوين عنوان IP ظاهري في الخطوة 4 في التكوين المفصل أدناه. تم تعيين عنوان IP الظاهري بالفعل في موازن تحميل السحابة. يعد تعيين عنوان IP ظاهري في الخطوة 4 مفيدًا للتكوين المحلي فقط.

### تكوين أمان شبكة السحابة {#configuration-of-the-cloud-network-security}

يجب تكوين أمان الشبكة لتمكين الاتصالات للبروتوكولات والمنافذ التالية:

  * UDP - 4800 لخدمة safeadmin (بين عُقد SafeKit)
  * UDP - 8888 لوظيفة نبضة heartbeat الوحدة (بين عُقد SafeKit)
  * بروتوكول التحكم بالإرسال (TCP) – 5600 لنسخ الملفات في الوقت الفعلي للوحدة (بين عُقد SafeKit)
  * بروتوكول التحكم بالإرسال (TCP) – 9010 لفحص سلامة موازن التحميل وللوحدة التحكمية لـ SafeKit التي تعمل في وضع http
  * بروتوكول التحكم بالإرسال (TCP) – 9001 لتهيئة وضع https لوحدة التحكم
  * TCP – 9453 لوحدة تحكم الويب SafeKit التي تعمل في وضع https



{{%  insert-safekit-installation-package-windows-ar app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-ar app="" mod="mirror"  %}}
 

ملاحظة: يتم تسليم وحدة **mirror.safe** العامة التي ستقوم بتكوينها داخل الحزمة.

## إعداد حل mirror SafeKit / Cloud خطوة بخطوة {#step-by-step-configuration-of-the-safekit--cloud-mirror-solution}


{{%  insert-safekit-82-configuration-ar app="Windows" mod="mirror"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}