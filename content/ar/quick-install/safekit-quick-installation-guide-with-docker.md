---
title: "تثبيت SafeKit للتوافر العالي لـ Docker (mirror.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-docker/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe لـ Docker على Linux، مع ميزة النسخ المتماثل لبيانات الحاويات في الوقت الفعلي وميزة تجاوز الأعطال."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع Docker عالي التوفر, قيود التوافر العالي في SafeKit, نظرة عامة على حل SafeKit/Docker, تثبيت حل SafeKit/Docker على Linux (mirror.safe), إعداد حل SafeKit/Docker خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--docker-solution, installation-of-the-safekit--docker-solution-on-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--docker-solution, demonstration-of-the-safekit-mirror-solution"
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

# تثبيت SafeKit للتوافر العالي لـ Docker (mirror.safe) {#install-safekit-for-docker-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit mirror.safe لـ Docker على Linux، مع النسخ في الوقت الفعلي لبيانات الحاويات وتجاوز الفشل التلقائي.

</div>

![التوافر العالي للحاويات مع SafeKit: نسخ الحاويات في الوقت الحقيقي بين خادمين مع التبديل التلقائي](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ Docker (mirror.safe)](/images/ar/safekit-docker-5-1024-install.svg "w:512")

لتشغيل عدة حاويات في مجموعة نشط-نشط، انشر الوحدة **mirror.safe** عدة مرات بأسماء مختلفة، وحدة لكل حاوية. طبّق دليل التثبيت هذا مرة واحدة لكل وحدة، مع اسم الحاوية والمجلدات المنسوخة الخاصة بها وعنوان IP الافتراضي الخاص بها. يمكنك بعد ذلك اختيار الخادم الأساسي لكل وحدة لتوزيع الحمل بين الخادمين.

![مجموعة SafeKit Docker نشط-نشط: الحاوية 1 أساسية على الخادم 1 والحاوية 2 على الخادم 2، وتُنسخ كل منهما في الوقت الفعلي إلى الخادم الآخر](/images/ar/safekit-docker-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="Docker" mod="mirror"  %}}
 

## نظرة عامة على حل SafeKit/Docker {#overview-of-the-safekit--docker-solution}

يُوصَف الحل هنا: **💡 [SafeKit: برنامج Docker عالي التوافر ونسخ البيانات في الوقت الفعلي](</ar/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)**.

## تثبيت حل SafeKit/Docker على Linux (mirror.safe) {#installation-of-the-safekit--docker-solution-on-linux-mirrorsafe}

### المتطلبات الأساسية {#prerequisites}

  * تحتاج إلى تثبيت تطبيق Docker الذي تريد إعادة تشغيله في SafeKit على عقدتين (أجهزة افتراضية أو خوادم فعلية).



{{%  insert-safekit-installation-package-linux-ar app="" mod="mirror"  %}}
 

### مثال 1 مع تطبيق Docker Compose {#example-1-with-a-docker-compose-application}

مع تطبيق Docker Compose، يكون لديك ملف **docker-compose.yml** يصف التطبيق وجميع حاوياته.

  * أولاً، على كلا الخادمين، قم بتثبيت تطبيق docker compose دون تشغيله: **docker-compose -f docker-compose.yml up --no-start**
  * على أحد الخوادم، لكل وحدة تخزين في docker-compose.yml، قم بتشغيل هذا الأمر: **docker volume inspect volume_name**  
سيعرض **مسارات المجلدات المضيفة لأحجام دوكر** (هذه المسارات غير موجودة في docker-compose.yml).  
ستحصل على قائمة بالمسارات مثل **/var/lib/docker/volumes/ <volume_name> /_data**
  * انتقل إلى قسم **التهيئة خطوة بخطوة** و 
    * نشر وحدة **mirror.safe**
    * تعيين **عنوان IP ظاهري** سيتم تبديله في حالة حدوث عطل
    * تعيين قائمة **/var/lib/docker/volumes/ <volume_name> /_data** **كأدلة مكررة**
    * ضع كلًا من الأمرين التاليين على التوالي في برنامجي start_prim و stop_prim: **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi start** و **/usr/local/bin/docker-compose-f docker-compose.yml --no-ansi stop**


### المثال 2: تطبيق Docker يبدأ مجموعة من الحاويات {#example-2-with-a-docker-application-starting-a-set-of-containers}

نفترض هنا وجود تطبيق Docker يسمى **myappli** يبدأ مجموعة من الحاويات.

  * أولاً، قم بتثبيت **myappli** على كلا الخادمين دون تشغيله
  * على أحد الخوادم، اعرض وحدات التخزين التي يستخدمها myapply: **ls /var/lib/docker/volumes**  
وبالتالي، ستحصل على قائمة بالمسارات مثل **/var/lib/docker/volumes/ <volume_name> /_data**
  * انتقل إلى قسم **التهيئة خطوة بخطوة** و 
    * نشر وحدة **mirror.safe**
    * تعيين **عنوان IP ظاهري** سيتم تبديله في حالة حدوث عطل
    * تعيين قائمة **/var/lib/docker/volumes/ <volume_name> /_data** **كأدلة مكررة**
    * ضع على التوالي في برنامجي start_prim و stop_prim: **/.../myappli start** و **/.../myappli stop**


### مثال 3 باستخدام صورة Docker بسيطة {#example-3-with-a-simple-docker-image}

يُعرض التكوين على سبيل المثال باستخدام صورة nginx Docker (خادم الويب).

  * إنشاء وحدات تخزين Docker  
على كلا الخادمين، أنشئ وحدة تخزين Docker بنفس الاسم: **docker volume create replicated_vol**  
احصل على مسار الدليل حيث يتم تخزين وحدة التخزين على المضيف: **docker volume inspect replicated_vol**  
(على سبيل المثال: **/var/lib/docker/storage/replicated_vol/_data**)
  * إنشاء حاوية Docker  
على كلا الخادمين، أنشئ حاوية nginx docker ترتبط بالمجلد السابق: **docker container create --name mynginx -v replicated_vol:/usr/share/nginx/html -p 9011:80 nginx**  
املأ المجلد ببعض ملفات index.html: **docker cp index.html mynginx:/usr/share/nginx/html/index.html**
  * انتقل إلى قسم **التهيئة خطوة بخطوة** و 
    * نشر وحدة **mirror.safe**
    * تعيين **عنوان IP ظاهري** سيتم تبديله في حالة حدوث عطل
    * تعيين **/var/lib/docker/storage/replicated_vol/_data** كدليل مكرر
    * ضع على التوالي في برنامجي start_prim و stop_prim النصين التاليين: **docker start mynginx** و **docker stop mynginx**
    * بعد تكوين SafeKit، اختبر الوصول إلى index.html باستخدام **http://vitual-ip:9011**


## إعداد حل SafeKit/Docker خطوة بخطوة {#step-by-step-configuration-of-the-safekit--docker-solution}


{{%  insert-safekit-82-configuration-ar app="Docker" mod="mirror"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}