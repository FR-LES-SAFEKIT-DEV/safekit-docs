---
title: "البنية بدون مشاركة مقابل بنية القرص المشترك"
canonical: "https://safekit.eviden.com/ar/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "مجموعات عدم المشاركة مقابل القرص المشترك: مقارنة SafeKit مع تجميع تجاوز الفشل في Windows و Pacemaker و Veritas InfoScale و NEC EXPRESSCLUSTER."
category: "best-practises"
lang: "ar"
topics: "بنية عدم المشاركة (shared-nothing) مقابل بنية القرص المشترك لمجموعات التوافر العالي, بنية عدم المشاركة (shared-nothing) مقابل بنية القرص المشترك: الإيجابيات والسلبيات, الأسئلة الشائعة: مجموعة عدم المشاركة أم مجموعة القرص المشترك"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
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
schemaFaq: [{"question": "هل يمكن لـ SafeKit أن يحل محل مجموعة تجاوز فشل ذات قرص مشترك مثل Windows Server Failover Clustering أو Pacemaker؟", "answer": "**نعم، بالنسبة إلى تطبيق يعمل على خادمين ويمكن نسخ بياناته.** تعتمد Windows Server Failover Clustering و Pacemaker و Veritas InfoScale عادةً على مصفوفة أقراص مشتركة (SAN)، أو على منتج منفصل لنسخ الأقراص المتماثل، لتخزين بيانات التطبيق. أما SafeKit فينسخ مجلدات التطبيق في الوقت الفعلي بين الأقراص المحلية لخادمين قياسيين، ويدمج في منتج واحد التحويل التلقائي (failover) وعنوان IP الافتراضي ومراقبة التطبيق، دون SAN ودون قرص نصاب. وتظل مجموعة القرص المشترك مناسبة عندما تكون شبكة SAN موجودة بالفعل ويدير فريق تقنية المعلومات قواعد بيانات كبيرة جدًا."}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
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

ومن مجموعات تجاوز الفشل الشائعة الأخرى ذات القرص المشترك مجموعات Pacemaker مثل Red Hat Enterprise Linux High Availability و SUSE Linux Enterprise High Availability، و Veritas InfoScale، و NEC EXPRESSCLUSTER X، و VMware vSphere HA مع مخازن بيانات مشتركة. كما توثّق شركات تصنيع الخوادم مثل Dell تكوينات مجموعات PowerEdge التي تجمع خوادمها ومصفوفات التخزين المشتركة مع ميزة تجميع تجاوز الفشل من Microsoft. وللتوافر العالي للأجهزة الافتراضية بأكملها، راجع [التوافر العالي للأجهزة الافتراضية مقابل التوافر العالي للتطبيقات](</ar/best-practises/vm-ha-vs-application-ha/>).

وتوفر معظم هذه المنتجات أيضًا خيارًا لنسخ الأقراص المتماثل يغني عن التخزين المشترك:

المنتج | تكوين القرص المشترك | خيار نسخ الأقراص المتماثل
---|---|---
Windows Server Failover Clustering | SAN أو Cluster Shared Volumes | Storage Replica أو Storage Spaces Direct أو SIOS DataKeeper Cluster Edition
Pacemaker | وحدات تخزين LVM مشتركة أو GFS2 | DRBD
Veritas InfoScale | مجموعات أقراص مشتركة | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | موارد أقراص على قرص مشترك | موارد الأقراص المعكوسة، أو موارد الأقراص الهجينة التي تعكس قرصًا مشتركًا إلى موقع آخر

تنسخ هذه الخيارات البيانات على مستوى الكتلة. ويتم شرح الاختلافات مع نسخ الملفات على مستوى البايت في SafeKit في [نسخ الملفات على مستوى البايت مقابل نسخ الأقراص على مستوى الكتلة](</ar/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>).

تخضع هذه البنية عادةً لقيود على الأجهزة: تخزين مشترك خارجي محدد، وبطاقات محددة داخل الخوادم، ومحولات محددة بين الخوادم والتخزين المشترك.

تؤثر بنية القرص المشترك بشكل كبير على تنظيم بيانات التطبيق. يجب أن تكون جميع بيانات التطبيق موجودة على القرص المشترك، بحيث يمكن للتطبيق إعادة التشغيل بعد تجاوز الفشل.

علاوة على ذلك، عند حدوث تجاوز الفشل، يتم عادةً تشغيل إجراء استرداد نظام الملفات على القرص المشترك. وهذا يزيد من هدف وقت الاسترداد (RTO).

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

## الأسئلة الشائعة: مجموعة عدم المشاركة أم مجموعة القرص المشترك {#faq-shared-nothing-vs-shared-disk-cluster}

### هل يمكن لـ SafeKit أن يحل محل مجموعة تجاوز فشل ذات قرص مشترك مثل Windows Server Failover Clustering أو Pacemaker؟ {#can-safekit-replace-a-shared-disk-failover-cluster}

**نعم، بالنسبة إلى تطبيق يعمل على خادمين ويمكن نسخ بياناته.** تعتمد Windows Server Failover Clustering و Pacemaker و Veritas InfoScale عادةً على مصفوفة أقراص مشتركة (SAN)، أو على منتج منفصل لنسخ الأقراص المتماثل، لتخزين بيانات التطبيق. أما SafeKit فينسخ مجلدات التطبيق في الوقت الفعلي بين الأقراص المحلية لخادمين قياسيين، ويدمج في منتج واحد التحويل التلقائي (failover) وعنوان IP الافتراضي ومراقبة التطبيق، دون SAN ودون قرص نصاب. وتظل مجموعة القرص المشترك مناسبة عندما تكون شبكة SAN موجودة بالفعل ويدير فريق تقنية المعلومات قواعد بيانات كبيرة جدًا.

Microsoft و Windows Server علامتان تجاريتان لشركة Microsoft Corporation. Red Hat علامة تجارية لشركة Red Hat, Inc. SUSE علامة تجارية لشركة SUSE LLC. Veritas و InfoScale علامتان تجاريتان لمالكيهما. VMware و vSphere علامتان تجاريتان لشركة Broadcom Inc. DRBD علامة تجارية لشركة LINBIT. EXPRESSCLUSTER علامة تجارية لشركة NEC Corporation. Dell و PowerEdge علامتان تجاريتان لشركة Dell Inc. SIOS DataKeeper علامة تجارية لشركة SIOS Technology Corp.


{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}