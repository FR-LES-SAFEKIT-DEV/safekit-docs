---
title: "البنية بدون مشاركة مقابل بنية القرص المشترك"
canonical: "https://safekit.eviden.com/ar/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "البنية بدون مشاركة مقابل البنية القائمة على القرص المشترك لتحقيق التوافر العالي: كيف ينسخ SafeKit البيانات بين الخوادم ويتجنب تكاليف SAN."
category: "best-practises"
lang: "ar"
topics: "بنية عدم المشاركة (shared-nothing) مقابل بنية القرص المشترك لمجموعات التوافر العالي, بنية عدم المشاركة (shared-nothing) مقابل بنية القرص المشترك: الإيجابيات والسلبيات"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 44 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "بنية بلا مشاركة مع أقراص محلية متماثلة مقارنة ببنية قرص مشترك مع مصفوفة أقراص واحدة"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# البنية بدون مشاركة مقابل بنية القرص المشترك {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

البنية بدون مشاركة مقابل بنية القرص المشترك للتوفر العالي: كيف ينسخ SafeKit البيانات بين الخوادم لتجنب تكاليف SAN وتبسيط تجاوز الفشل.

</div>

![بنية بلا مشاركة مع أقراص محلية متماثلة مقارنة ببنية قرص مشترك مع مصفوفة أقراص واحدة](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![بنية SafeKit دون مشاركة مع تخزين محلي منسوخ مقارنة بمجموعة ذات قرص مشترك](/images/ar/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## بنية عدم المشاركة (shared-nothing) مقابل بنية القرص المشترك لمجموعات التوافر العالي {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### نظرة عامة {#overview}

تقارن هذه المقالة بين بنيتين للمجموعات عالية التوافر: بنية عدم المشاركة (shared-nothing) وبنية القرص المشترك. وتشرح إيجابيات وسلبيات كل منهما. وتغطي القيود المتعلقة بالأجهزة، وتأثير ذلك على تنظيم بيانات التطبيق، ووقت الاستعادة، وبساطة التنفيذ.


توضح جداول المقارنة أدناه تفاصيل الاختلافات بين بنية القرص المشترك و SafeKit. ينفذ منتج تجميع البرامج هذا بنية عدم المشاركة (shared-nothing).

### ما هي بنية القرص المشترك؟ {#what-is-a-shared-disk-architecture}

تعتمد بنية القرص المشترك على خادمين يتشاركان قرصًا واحدًا. في حالة حدوث عطل في الأجهزة أو البرامج، تتم إعادة تشغيل التطبيق تلقائيًا على الخادم الآخر. تُعد ميزة تجميع تجاوز الفشل Microsoft مثالًا على بنية القرص المشترك. لمزيد من التفاصيل، راجع [متطلبات أجهزة تجميع تجاوز الفشل](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>).

تخضع هذه البنية لقيود على الأجهزة: تخزين مشترك خارجي محدد، وبطاقات محددة داخل الخوادم، ومحولات محددة بين الخوادم والتخزين المشترك.

تؤثر بنية القرص المشترك بشكل كبير على تنظيم بيانات التطبيق. يجب أن تكون جميع بيانات التطبيق موجودة على القرص المشترك، بحيث يمكن للتطبيق إعادة التشغيل بعد تجاوز الفشل.

علاوة على ذلك، عند حدوث تجاوز الفشل، يجب تشغيل إجراء استرداد نظام الملفات على القرص المشترك. وهذا يزيد من هدف وقت الاسترداد (RTO).

أخيرًا، ليس من السهل تكوين الحل. تتطلب عملية التكوين مهارات في الأجهزة لتكوين الأجهزة المحددة. كما تتطلب مهارات في التطبيقات لوضع بيانات التطبيقات على القرص المشترك.

### ما هي بنية عدم المشاركة (shared-nothing)؟ {#what-is-a-shared-nothing-architecture-}

تعتمد بنية عدم المشاركة (shared-nothing) على خادمين ينسخان البيانات في الوقت الفعلي. في حالة حدوث عطل في الأجهزة أو البرامج، تتم إعادة تشغيل التطبيق تلقائيًا على الخادم الآخر. يُعد SafeKit مثالًا على بنية عدم المشاركة (shared-nothing).

هناك نوعان من تكرار البيانات: تكرار الملفات على مستوى البايت وتكرار الأقراص على مستوى الكتلة. للحصول على التفاصيل، راجع [تكرار الملفات على مستوى البايت مقابل تكرار الأقراص على مستوى الكتلة](</ar/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>). تتناول هذه المقالة تكرار الملفات على مستوى البايت، لأن له العديد من المزايا مقارنة بتكرار الأقراص على مستوى الكتلة.

لا توجد قيود على الأجهزة في بنية عدم المشاركة (shared-nothing). يمكن أن تكون الخوادم مادية أو افتراضية، مع أي نوع من تنظيم الأقراص. يتم تشغيل النسخ المتماثل للملفات في الوقت الفعلي عبر الشبكة القياسية بين الخوادم. يضمن [النسخ المتماثل المتزامن](</ar/best-practises/synchronous-replication-vs-asynchronous-replication/>) عدم فقدان أي بيانات.

لا تؤثر هذه البنية على تنظيم بيانات التطبيق. على سبيل المثال، يعمل النسخ المتماثل للملفات في الوقت الفعلي حتى لو كانت بيانات التطبيق موجودة على قرص النظام.

في حالة حدوث تجاوز الفشل، يتم تقليل هدف وقت الاسترداد (RTO) إلى وقت إعادة تشغيل التطبيق. تتم إعادة تشغيل التطبيق على الملفات المنسوخة من الخادم الثانوي.

أخيرًا، الحل بسيط جدًا في الإعداد. ما عليك سوى تكوين مسارات الدلائل التي تريد نسخها.

## بنية عدم المشاركة (shared-nothing) مقابل بنية القرص المشترك: الإيجابيات والسلبيات {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}