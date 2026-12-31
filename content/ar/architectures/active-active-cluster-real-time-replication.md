---
title: "مجموعة نشطة-نشطة مع نسخ متماثل في الوقت الفعلي"
canonical: "https://safekit.eviden.com/ar/architectures/active-active-cluster-real-time-replication/"
description: "مجموعة SafeKit النشطة-النشطة: خادمان يدعمان بعضهما البعض بعدة وحدات mirror، ونسخ متزامن، وتجاوز تلقائي للأعطال."
category: "architectures"
lang: "ar"
topics: "كيف تعمل مجموعة نشطة-نشطة ذات النسخ المتماثل في الوقت الفعلي؟"
hashpart: "how-the-active-active-cluster-with-real-time-replication-works"
translation: "translate_md 2026-11-21.1 | glossaire 2026-11-21.9 | Translation LLM | 44 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-active-active-cluster-real-time-replication.jpg"
display_image: "/images/en/safekit-active-active-cluster-real-time-replication.webp"
image_alt: "عنقود نشط-نشط مع SafeKit: يشغّل كل خادم تطبيقه الخاص، مع النسخ المتماثل في الوقت الحقيقي والتبديل المتبادل"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# مجموعة نشطة-نشطة مع نسخ متماثل في الوقت الفعلي {#active-active-cluster-with-real-time-replication}

<div class="hero">

<div class="hero-copy">

مجموعة SafeKit نشط-نشط: خادمان يدعم كل منهما الآخر بعدة وحدات mirror، مع نسخ متزامن وتجاوز فشل متبادل على Windows و Linux.

</div>

![عنقود نشط-نشط مع SafeKit: يشغّل كل خادم تطبيقه الخاص، مع النسخ المتماثل في الوقت الحقيقي والتبديل المتبادل](/images/en/safekit-active-active-cluster-real-time-replication.webp)

</div>

## كيف تعمل مجموعة نشطة-نشطة ذات النسخ المتماثل في الوقت الفعلي؟ {#how-the-active-active-cluster-with-real-time-replication-works}

### مجموعة نشطة-نشطة مع النسخ المتماثل في الوقت الفعلي {#active--active-cluster-with-real-time-replication}

يقوم خادمان بتشغيل التطبيقات ويدعمان بعضهما البعض. ويُطلق على هذا الأمر اسم تجاوز الفشل المتبادل: حيث يكون كل خادم بمثابة نسخة احتياطية للخادم الآخر. ويستخدم كل تطبيق أدلة الملفات المكررة الخاصة به.


![مجموعة SafeKit النشطة مع النسخ المتماثل في الوقت الفعلي](/images/en/safekit-mirror-mirror-300-1.png "w:300")


إذا تعطل أحد الخوادم في مجموعة نشطة-نشطة، فستعمل جميع التطبيقات على الخادم المتبقي. وعندما تتم إعادة تشغيل الخادم المتعطل، يعود كل تطبيق إلى خادمه الأساسي الافتراضي.

### كيف يعمل؟ {#how-it-works}

لتكوين مجموعة نشطة-نشطة باستخدام SafeKit، ما عليك سوى نشر وحدتي mirror مع نسخ متماثل في الوقت الفعلي. لكل وحدة mirror تكوينها الخاص: عنوان IP ظاهري، ودلائل منسوخة في الوقت الفعلي، ونصوص برمجية لإعادة التشغيل.

ملاحظات:

  * يجب تثبيت كلا التطبيقين (Appli1 وAppli2) على كل خادم لإجراء تحويل التطبيق عند الفشل.
  * لا تقتصر هذه البنية على تطبيقين. يمكنك نشر ما يصل إلى 25 وحدة تطبيق على نفس الخادمين.
  * لكل وحدة mirror عنوان IP ظاهري خاص بها، ودلائل ملفات مكررة خاصة بها، ونصوص استرداد خاصة بها.


### لماذا تُعد المجموعة النشطة-النشطة مناسبة بشكل خاص للأجهزة الظاهرية والحاويات؟ {#why-active-active-suits-virtual-machines-and-containers}

تُعد المجموعة النشطة-النشطة مناسبة بشكل خاص للتطبيقات التي تعمل في أجهزة ظاهرية Hyper-V أو KVM، أو في حاويات Docker أو Podman. بعد تجاوز الفشل، تعمل جميع التطبيقات على الخادم نفسه. ولأن كل تطبيق معزول في جهازه الظاهري أو حاويته الخاصة، فلا يمكن أن يتداخل مع التطبيقات الأخرى: لا تعارض في المنافذ أو الملفات أو المكتبات أو الإصدارات أو إعدادات النظام.

حلول SafeKit لهذه البيئات:

  * [التوافر العالي لـ Hyper-V](</ar/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [التوافر العالي لـ KVM](</ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [التوافر العالي لـ Docker](</ar/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [التوافر العالي لـ Podman](</ar/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


### مثال على مجموعة نشطة-نشطة {#example-of-an-active-active-cluster}

يُعد حل [Hyper-V](</ar/solutions/hyper-v-replication-automatic-failover-load-balancing/>) أو [KVM](</ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>) مثالًا على مجموعة نشطة-نشطة. يوفر هذا الحل النسخ المتماثل، وتجاوز الفشل التلقائي، وموازنة تحميل الأجهزة الافتراضية. في هذه المجموعة، تقوم N من وحدات mirror بنسخ N أجهزة افتراضية بين خادمين ماديين.

في هذا التكوين، تقوم كل وحدة mirror بنسخ جهاز افتراضي كامل وإعادة تشغيله في حالة حدوث عطل.

لا يحتاج هذا النوع من الوحدات إلى عنوان IP ظاهري. فعندما تتم إعادة تشغيل الجهاز الظاهري على الخادم الآخر، ينتقل عنوان IP الخاص به معه تلقائيًا.

في هذه البنية، يتم تثبيت التطبيق الحرج داخل جهاز افتراضي.


{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}