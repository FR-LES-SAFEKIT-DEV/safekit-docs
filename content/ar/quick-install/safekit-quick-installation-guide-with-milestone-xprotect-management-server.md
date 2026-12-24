---
title: "تثبيت SafeKit للتوافر العالي لـ Milestone XProtect (milestone.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-milestone-xprotect-management-server/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit milestone.safe للنسخ في الوقت الفعلي وتجاوز الفشل لـ Milestone XProtect Management Server."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع Milestone XProtect عالي التوفر, قيود التوافر العالي SafeKit, نظرة عامة على حل SafeKit/Milestone XProtect, تثبيت حل SafeKit/Milestone XProtect على Windows (milestone.safe), إعداد حل SafeKit/Milestone XProtect خطوة بخطوة, عرض حل mirror من SafeKit"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--milestone-xprotect-solution, installation-of-the-safekit--milestone-xprotect-solution-on-windows-milestonesafe, step-by-step-configuration-of-the-safekit--milestone-xprotect-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "غرفة مراقبة فيديو محمية بواسطة SafeKit: جدار عرض وكاميرات متصلة بخادمين متكررين مع النسخ المتماثل في الوقت الحقيقي"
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

# تثبيت SafeKit للتوافر العالي لـ Milestone XProtect (milestone.safe) {#install-safekit-for-milestone-xprotect-ha-milestonesafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit milestone.safe للنسخ في الوقت الفعلي وتجاوز الفشل لـ Milestone XProtect Management Server.

اطلع على المعلومات أدناه لمزيد من التفاصيل.

</div>

![غرفة مراقبة فيديو محمية بواسطة SafeKit: جدار عرض وكاميرات متصلة بخادمين متكررين مع النسخ المتماثل في الوقت الحقيقي](/images/en/safekit-high-availability-solutions-vms.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ Milestone XProtect (milestone.safe)](/images/ar/safekit-milestone-xprotect-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="Milestone XProtect" mod="milestone"  %}}
 

## نظرة عامة على حل SafeKit/Milestone XProtect {#overview-of-the-safekit--milestone-xprotect-solution}

يُوصَف الحل هنا: **💡 [أبسط حل لتحقيق التوافر العالي Milestone XProtect: النسخ المتزامن وإعادة توجيه الأخطاء بين عقدتين](</ar/solutions/milestone-xprotect-corporate-high-availability-synchronous-replication-failover/>)**.

## تثبيت حل SafeKit/Milestone XProtect على Windows (milestone.safe) {#installation-of-the-safekit--milestone-xprotect-solution-on-windows-milestonesafe}

### المتطلبات الأساسية {#prerequisites}

  * تحتاج إلى تثبيت Milestone XProtect Management و SQL على عقدتين (أجهزة افتراضية أو خوادم فعلية). يمكن أن يكون SQL Server و Event Server خارجيين، راجع الملاحظات أدناه.


ℹ️ ملاحظة: يمكن أن يكون SQL Server خارجيًا. في هذه الحالة، في الخطوة 4 أثناء التكوين خطوة بخطوة لـ milestone.safe :

  * إزالة تكرار مجلدات بيانات SQL وسجلاتها،
  * إزالة مدقق العمليات على sqlservr.exe،
  * إزالة MSSQLServer من وحدات الماكرو للخدمات.


يمكنك تطبيق التكرار SQL Server الخارجي باستخدام 💡 [SafeKit ووحدة sqlserver.safe](</ar/solutions/sql-server-high-availability-synchronous-replication-failover/>).

في هذه الحالة، على كلتا عقدتي الإدارة، قم بتكوين [اتصال إدارة Milestone بـ SQL](<https://doc.milestonesys.com/xprotect/xprotect-management-client/2026r1/en/change-the-location-and-name-of-a-sql-server-database.html>) باستخدام عنوان IP الظاهري لوحدة sqlserver.safe (مفتاح التسجيل HKEY_LOCAL_MACHINE > SOFTWARE > VideoOSServerConnectionString).

ℹ️ ملاحظة: يمكن أن يكون خادم الأحداث خارجيًا عن خادم الإدارة.

في هذه الحالة، لديك مجموعتان مع تثبيتين لـ milestone.safe: واحدة لمجموعة الإدارة، والأخرى لمجموعة الأحداث.

بالنسبة لمجموعة الإدارة، في الخطوة 4 أثناء التكوين خطوة بخطوة لـ milestone.safe :

  * إزالة MilestoneEventServerService من الماكرو SERVICES.


وبالنسبة لمجموعة الأحداث، في الخطوة 4 أثناء التكوين خطوة بخطوة لـ milestone.safe :

  * إزالة من ماكرو الخدمات: MSSQLServer، وخادم إدارة Milestone XProtect، وخادم سجل Milestone XProtect،
  * إزالة تكرار مجلدات بيانات SQL وسجلاتها،
  * إزالة مدقق العمليات على sqlservr.exe،
  * أثناء التكوين خطوة بخطوة، [سجّل](</images/en/milestone-management-server-register-2020.png>) خادم الأحداث بعنوان IP الظاهري **لمجموعة الإدارة** (أو قم بتثبيت خادم الأحداث من مدير التنزيل وقم بتعيين عنوان IP الظاهري **لمجموعة الإدارة** أثناء التثبيت)،
  * في عميل إدارة Milestone، قم بتعيين خادم الأحداث باستخدام عنوان IP الظاهري **لمجموعة الأحداث** في [الخدمات المسجلة](</images/en/milestone-url-vip.png>).


### ℹ️ تكرار المسجل {#ℹ-recorder-redundancy}

  * لا يُعد تكرار أجهزة التسجيل مناسبًا لـ SafeKit نظرًا لحجم البيانات.
  * يمكن استخدام الحل المدمج في Milestone (خادم تسجيل يعمل في حالة فشل الخادم الأساسي بدون نسخ متماثل في الوقت الفعلي).
  * يمكن أيضًا تشغيل جهازي تسجيل في تكوين نشط/نشط، ويتم توزيع الكاميرات بحيث لا تفقد جميع الكاميرات في نفس المنطقة في حالة حدوث عطل.
  * يمكن أيضًا إرسال البث من كل كاميرا إلى جهازي تسجيل باستخدام حل [Vega / RMF](<https://vega25.com/>).


ℹ️ في حالة ترحيل Milestone من الإصدار N إلى الإصدار N+1 في مجموعة SafeKit، اقرأ هذه المقالة: 🛠️ [ترحيل إدارة Milestone باستخدام SafeKit](</ar/quick-install/safekit-quick-installation-guide-milestone-migration/>)


{{%  insert-safekit-installation-package-windows-ar app="Milestone XProtect and SQL" mod="milestone"  %}}

{{%  insert-safekit-82-installation-module-windows-ar app="Milestone XProtect and SQL" mod="milestone"  %}}
 

## إعداد حل SafeKit/Milestone XProtect خطوة بخطوة {#step-by-step-configuration-of-the-safekit--milestone-xprotect-solution}


{{%  insert-safekit-82-milestone-configuration-ar app="Milestone XProtect and SQL" mod="milestone"  %}}
 

## عرض حل mirror من SafeKit {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}