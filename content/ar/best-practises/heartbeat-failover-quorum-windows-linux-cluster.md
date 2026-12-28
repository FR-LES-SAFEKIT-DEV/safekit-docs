---
title: "نبضة heartbeat وتجاوز الفشل والنصاب في مجموعة"
canonical: "https://safekit.eviden.com/ar/best-practises/heartbeat-failover-quorum-windows-linux-cluster/"
description: "كيف تعمل نبضة heartbeat، وتجاوز الفشل، والنصاب في مجموعات Windows و Linux، وكيف يتجنب SafeKit مشكلة انقسام الدماغ بدون قرص نصاب."
category: "best-practises"
lang: "ar"
topics: "ما هي السيناريوهات المختلفة في حالة عزل الشبكة في مجموعة؟, كيف تعمل نبضات heartbeat والتحويل التلقائي (failover) في مجموعة حواسيب تعمل بنظام Windows أو Linux؟, Split-brain والنصاب (quorum) مع الخوادم في غرفتي حاسوب منفصلتين, نظام نصاب بسيط للمجموعات باستخدام أداة SafeKit مدقق split-brain"
hashpart: "isolation, how-heartbeats-and-failover-work-in-a-windows-or-linux-cluster, split-brain-problem-and-quorum-when-servers-are-in-two-remote-computer-rooms, simple-cluster-quorum-with-the-safekit-split-brain-checker"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.19 | Translation LLM | 44 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-heartbeat-failover-quorum-windows-linux-cluster.jpg"
display_image: "/images/en/safekit-heartbeat-failover-quorum-windows-linux-cluster.webp"
image_alt: "خادما عنقود مرتبطان بوصلات heartbeat إحداها منقطعة، مع عقدة شاهد توفر النصاب لتجنب split brain"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# نبضة heartbeat وتجاوز الفشل والنصاب في مجموعة {#heartbeat-failover-and-quorum-in-a-cluster}

<div class="hero">

<div class="hero-copy">

كيف تعمل نبضة heartbeat وتجاوز الفشل والنصاب في مجموعات Windows و Linux، وكيف يتجنب SafeKit حالة split-brain دون قرص نصاب أو خادم ثالث.

</div>

![خادما عنقود مرتبطان بوصلات heartbeat إحداها منقطعة، مع عقدة شاهد توفر النصاب لتجنب split brain](/images/en/safekit-heartbeat-failover-quorum-windows-linux-cluster.webp)

</div>

![عنقود SafeKit: نبضات المراقبة وتجاوز الفشل والحماية من split-brain](/images/ar/heartbeat-failover-quorum-cluster.svg "w:512")

{{%  insert-safekit-network-isolation-ar  %}}
 

## كيف تعمل نبضات heartbeat والتحويل التلقائي (failover) في مجموعة حواسيب تعمل بنظام Windows أو Linux؟ {#how-heartbeats-and-failover-work-in-a-windows-or-linux-cluster}

### ما هو نبضة heartbeat؟ {#what-is-a-heartbeat}

الآلية الأساسية لمزامنة خادمين واكتشاف أعطال الخادم هي **نبضة heartbeat**. وهو تدفق بيانات المراقبة على شبكة مشتركة بين الخادمين.

يدعم برنامج SafeKit العديد من نبضات heartbeat. يمكن لكل شبكة مشتركة بين الخادمين أن تحمل نبضة heartbeat واحدة.

تُستخدم آلية نبضة heartbeat لتنفيذ مجموعات Windows و Linux. وهي مدمجة في مجموعة mirror SafeKit المتطابقة مع النسخ المتماثل للملفات في الوقت الفعلي وتجاوز الأعطال.

### نبضات heartbeat SafeKit {#safekit-heartbeats}

في التشغيل العادي، يتبادل الخادمان حالتهما من خلال قنوات نبضة heartbeat. وتتمثل هذه الحالات في PRIM، SECOND، وحالات الموارد. كما يقومان بمزامنة إجراءات بدء التطبيق وإيقافه.

على سبيل المثال، أثناء عملية تجاوز الفشل المجدولة، يتم تنفيذ البرنامج النصي لإيقاف التطبيق أولاً على الخادم الأساسي. ثم يتم تنفيذ البرنامج النصي لبدء التشغيل على الخادم الثانوي. وبالتالي، تكون البيانات المنسوخة على الخادم الثانوي في حالة آمنة. تتوافق هذه الحالة مع إيقاف نظيف للتطبيق.

### ماذا يحدث عندما تضيع كل نبضات heartbeat؟ {#loss-of-all-heartbeats}

عندما يفقد الخادم جميع نبضات heartbeat، فإنه يعتبر أن الخادم الآخر قد تعطل. ثم ينتقل إلى حالة ALONE.

إذا انتقل الخادم في الحالة SECOND إلى حالة ALONE، فستتم إعادة تشغيل التطبيق على هذا الخادم. وهذا ما يسمى بتحويل التطبيق عند الفشل.

يُوصى بوجود قناتي نبضة heartbeat على شبكتين مختلفتين، ولكن هذا ليس إلزاميًا. فباستخدام شبكتين، لا يتم الخلط بين فشل الشبكة وفشل الخادم.

## Split-brain والنصاب (quorum) مع الخوادم في غرفتي حاسوب منفصلتين {#split-brain-problem-and-quorum-when-servers-are-in-two-remote-computer-rooms}


![نبضة heartbeat، وتجاوز الفشل، والنصاب في مجموعة Windows أو Linux](/images/en/quorum-with-remote-sites.png "w:200")


### غرفتا حاسوب عن بعد {#remote-computer-rooms}

باستخدام خادمين في غرفتي حاسوب منفصلتين، يمكن لمجموعة عالية التوافر حماية تطبيق مهم.

وبالتالي، يظل التطبيق متاحًا حتى لو دمرت كارثة غرفة حاسوب بأكملها.

### انقسام الدماغ {#split-brain}

إذا كانت الشبكة بين غرفتي الحاسوب معزولة، فستُفقد جميع نبضات heartbeat. هذه هي مشكلة انقسام الدماغ: يبدأ كلا الخادمين التطبيق الحرج.

### تعقيد الحلول المعتادة {#complexity-of-solutions}

في أغلب الأحيان، يُستخدم النصاب لحل مشكلة انقسام الدماغ. يستخدم النصاب خادم نصاب ثالث أو قرص نصاب خاص. وهو يتجنب وجود خادمين أساسيين في نفس الوقت.

للأسف، تضيف أجهزة النصاب القانوني هذه تكلفة وتعقيدًا إلى بنية التجميع.

## نظام نصاب بسيط للمجموعات باستخدام أداة SafeKit مدقق split-brain {#simple-cluster-quorum-with-the-safekit-split-brain-checker}

### مدقق split-brain SafeKit {#safekit-split-brain-checker}

باستخدام برنامج SafeKit عالي التوافر، لا يتطلب نصاب مجموعة Windows أو Linux خادم نصاب ثالث ولا قرص نصاب. يكفي 🛠️ [مدقق split-brain](</ar/resources/safekit-user-guide-82/#check_splitbrain>) لتجنب تشغيل التطبيق على كلا الخادمين.

عندما تُفقد جميع نبضات heartbeat بين الخوادم، يختار مدقق split-brain خادمًا واحدًا فقط ليصبح الخادم الأساسي. ينتقل الخادم الآخر إلى حالة WAIT. ينتظر حتى يستقبل نبضات heartbeat من الخادم الآخر مرة أخرى. ثم يقوم بمزامنة البيانات المكررة من الخادم الأساسي ويعود إلى الحالة الثانوية.

### كيف يعمل مدقق split-brain؟ {#how-the-split-brain-checker-works}

يتم اختيار الخادم الأساسي عن طريق إرسال طلب "بينغ" (ping) إلى عنوان بروتوكول الإنترنت (IP)، ويُطلق عليه اسم "الشاهد". وعادةً ما يكون الشاهد عبارة عن جهاز توجيه (راوتر) متاح دائمًا. في حالة عزل الشبكة، يصبح الخادم الذي يمكنه الوصول إلى الشاهد هو الأساسي في حالة ALONE. أما الخادم الآخر فيدخل في حالة WAIT.

لا يتم اختبار الشاهد بشكل دائم. يتم اختباره فقط عند فقدان جميع نبضات heartbeat. إذا كان الشاهد معطلاً في ذلك الوقت، تنتقل المجموعة إلى حالة WAIT-WAIT. يمكن للمسؤول بعد ذلك إعادة تشغيل أحد الخوادم كخادم أساسي باستخدام وحدة تحكم SafeKit على الويب.

### ماذا يحدث بدون مدقق split-brain؟ {#what-happens-without-a-split-brain-checker}

في حالة عزل الشبكة، ينتقل كلا الخادمين إلى حالة ALONE ويشغلان التطبيق الحرج. يتم عزل الدلائل المكررة. يعمل كل تطبيق على بياناته الخاصة في دليله الخاص.

عند إعادة توصيل الشبكة، يختار SafeKit افتراضيًا الخادم الذي كان PRIM قبل العزل ليكون الخادم الأساسي الجديد. ويُجبر الخادم الآخر على حالة SECOND. وتتم إعادة مزامنة جميع بياناته من الخادم PRIM.

ملاحظة: في Windows، يمكن للخادم اكتشاف عنوان IP مكرر وإزالة عنوان IP الظاهري الخاص به. في هذه الحالة، يجبر مدقق SafeKit على إعادة التشغيل.


{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}
