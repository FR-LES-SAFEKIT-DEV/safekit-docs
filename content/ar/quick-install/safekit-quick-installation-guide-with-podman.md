---
title: "تثبيت SafeKit للتوافر العالي لـ Podman (mirror.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-podman/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe لـ Podman على Linux، مع نسخ بيانات الحاويات في الوقت الفعلي وتجاوز الأعطال."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع Podman عالي التوفر, قيود التوافر العالي في SafeKit, نظرة عامة على حل SafeKit/Podman, تثبيت حل SafeKit/Podman على Linux (mirror.safe), إعداد حل SafeKit/Podman خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--podman-solution, installation-of-the-safekit--podman-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--podman-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 33 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "التوافر العالي للحاويات مع SafeKit: نسخ الحاويات في الوقت الحقيقي بين خادمين مع التبديل التلقائي"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# تثبيت SafeKit للتوافر العالي لـ Podman (mirror.safe) {#install-safekit-for-podman-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe لـ Podman على Linux، مع النسخ في الوقت الفعلي لبيانات الحاويات وتجاوز الفشل التلقائي.

</div>

![التوافر العالي للحاويات مع SafeKit: نسخ الحاويات في الوقت الحقيقي بين خادمين مع التبديل التلقائي](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ Podman (mirror.safe)](/images/ar/safekit-podman-5-1024-install.svg "w:512")

لتشغيل عدة حاويات في مجموعة نشط-نشط، انشر الوحدة **mirror.safe** عدة مرات بأسماء مختلفة، وحدة لكل حاوية. طبّق دليل التثبيت هذا مرة واحدة لكل وحدة، مع اسم الحاوية والمجلدات المنسوخة الخاصة بها وعنوان IP الافتراضي الخاص بها. يمكنك بعد ذلك اختيار الخادم الأساسي لكل وحدة لتوزيع الحمل بين الخادمين.

![مجموعة SafeKit Podman نشط-نشط: الحاوية 1 أساسية على الخادم 1 والحاوية 2 على الخادم 2، وتُنسخ كل منهما في الوقت الفعلي إلى الخادم الآخر](/images/ar/safekit-podman-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="Podman" mod="mirror"  %}}
 

## نظرة عامة على حل SafeKit/Podman {#overview-of-the-safekit--podman-solution}

يُوصَف الحل هنا: **💡 [SafeKit: برنامج Podman لضمان التوافر العالي وتكرار البيانات في الوقت الفعلي](</ar/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)**.

## تثبيت حل SafeKit/Podman على Linux (mirror.safe) {#installation-of-the-safekit--podman-solution-on-linux-mirrorsafe}

### المتطلبات الأساسية {#prerequisites}

  * يجب تثبيت تطبيق Podman الذي تريد إعادة تشغيله في SafeKit على عقدتين (أجهزة افتراضية أو خوادم فعلية).



{{%  insert-safekit-installation-package-linux-ar app="" mod="mirror"  %}}
 

### مثال على صورة حاوية بسيطة {#example-with-a-simple-container-image}

في هذا المثال، سنوضح كيف يمكن لـ SafeKit إدارة حاوية nginx (خادم ويب)، أي: نسخ دليل يتم الوصول إليه في الحاوية وإعادة تشغيل الحاوية على عقدة أخرى في حالة حدوث عطل.

#### المتطلبات الأساسية {#prerequisites-1}

  * إنشاء دليل مكرر **على كلا العقدتين**  
أنشئ دليلاً **/replicated_dir_path** سيتم نسخه بواسطة SafeKit وسيحتوي على صفحات HTML التي يخدمها nginx
  * املأ هذا الدليل بملف HTML أولي **على كلا العقدتين**
        
        cp index.html /replicated_dir_path

  * إنشاء حاوية **على كلتا العقدتين**  
أنشئ حاوية nginx على كلا العقدتين تربط الدليل **/replicated_dir_path** بـ **/usr/share/nginx/html** : 
        
        podman container create --name mynginx -v /replicated_dir_path:/usr/share/nginx/html -p 9011:80 nginx


#### تكوين SafeKit {#safekit-configuration}

  * انتقل إلى قسم **الإعداد خطوة بخطوة**
  * إنشاء وحدة **mirror.safe** وتهيئتها
  * قم بتعيين **عنوان IP ظاهري** سيتم تبديله في حالة حدوث عطل
  * تعيين **/replicated_dir_path** كدليل متكرر
  * ضع على التوالي في برنامجي start_prim و stop_prim النصين التاليين: **podman start mynginx** و **podman stop mynginx**  
ملاحظة: قد تضطر إلى استخدام الأمر "podman start --security-opt label=disable mynginx" مع Linux SE.
  * نشر وبدء تشغيل وحدة SafeKit mirror


#### الاختبارات {#tests}

  * اختبر الوصول إلى nginx على **http://vitual-ip:9011/index.html**
  * تكرار الاختبار:  
في العقدة التي توجد في حالة SafeKit PRIM، أضف بعض ملفات HTML الأخرى إلى الدليل المنسوخ: 
        
        cp page.html /replicated_dir_path

  * إيقاف وحدة mirror على العقدة في حالة SafeKit PRIM
  * اختبر ما إذا كانت الحاوية قد أُعيد تشغيلها على العقدة الثانوية
  * اختبار الوصول إلى **http://vitual-ip:9011/index.html** وإلى** http://vitual-ip:9011/page.html**


## إعداد حل SafeKit/Podman خطوة بخطوة {#step-by-step-configuration-of-the-safekit--podman-solution}


{{%  insert-safekit-82-configuration-ar app="Podman" mod="mirror"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}