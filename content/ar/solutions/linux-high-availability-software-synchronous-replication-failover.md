---
title: "برنامج التوافر العالي لـ Linux: مجموعة تجاوز الفشل دون SAN"
canonical: "https://safekit.eviden.com/ar/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "برنامج التوافر العالي لـ Linux لأي تطبيق: مجموعة من عقدتين مع نسخ متماثل متزامن وعنوان IP افتراضي وتجاوز فشل تلقائي، دون SAN أو Pacemaker."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit على Linux, كيف تعمل الوحدة mirror.safe على Linux, كيف تعمل مجموعة mirror من SafeKit لـ Linux؟, التوافر العالي الأصلي لـ Linux وSafeKit, متى لا يكون SafeKit الخيار المناسب لـ Linux, الأسئلة الشائعة حول التوافر العالي لـ Linux, صفحات ذات صلة"
hashpart: "what-safekit-protects-linux, linux-mirror-safe-module, safekit-mirror-cluster, native-linux-high-availability-vs-safekit, safekit-ha-limitations, linux-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 27 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "التوافر العالي لنظام Linux مع SafeKit: خادمان يشغّلان تطبيقات سطر الأوامر مع النسخ المتماثل في الوقت الحقيقي، ومستخدمون متصلون عبر عنوان IP افتراضي"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# برنامج التوافر العالي لـ Linux: مجموعة تجاوز الفشل دون SAN {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit برنامج للتوافر العالي لـ Linux. يحمي أي تطبيق باستخدام مجموعة mirror من خادمين: نسخ متماثل متزامن، وعنوان IP افتراضي، وتجاوز فشل تلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين أو التطبيق، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل التطبيق على الخادم الآخر، مع بياناته المحدَّثة.

</div>

![التوافر العالي لنظام Linux مع SafeKit: خادمان يشغّلان تطبيقات سطر الأوامر مع النسخ المتماثل في الوقت الحقيقي، ومستخدمون متصلون عبر عنوان IP افتراضي](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![مجموعة mirror من SafeKit لـ Linux: عنوان IP افتراضي، وتجاوز فشل تلقائي، واسترجاع تلقائي (failback)، ونسخ متماثل في الوقت الفعلي](/images/ar/safekit-linux-app-1024.svg "w:512")

## ما يحميه SafeKit على Linux {#what-safekit-protects-linux}

يُثبَّت تطبيقك على الخادمين بالطريقة نفسها. لا ينسخ SafeKit برنامج التطبيق ولا نظام التشغيل، بل ينسخ فقط المجلدات التي تتغير أثناء تشغيل التطبيق، مثل `/var/lib/<app>` أو `/etc/<app>` أو `/opt/<app>/data`:

  * **بيانات** التطبيق، بما في ذلك قواعد بياناته،
  * **ملفات التكوين** الخاصة به،
  * **سجلاته** أو أي مجلد آخر يجب أن يبقى بعد تجاوز الفشل.

النسخ المتماثل متزامن ويتم على مستوى البايت، داخل الملفات. لا تُؤكَّد عملية الكتابة إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي بيانات عند تجاوز الفشل (RPO = 0). وتبقى المجلدات حيث يتوقعها التطبيق: لا تحتاج إلى نقلها إلى قرص مشترك.

يتصل العملاء بالتطبيق عبر **عنوان IP افتراضي**. بعد تجاوز الفشل، يعيدون الاتصال بالعنوان نفسه، دون أي تغيير من جهة العميل.

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/">⚡ دليل التثبيت السريع: Linux (mirror.safe) ></a>

## كيف تعمل الوحدة mirror.safe على Linux {#linux-mirror-safe-module}

الوحدة **mirror.safe** هي وحدة SafeKit العامة لأي تطبيق Linux. وهي مرفقة مع SafeKit. إنها وحدة فارغة تخصّصها في وحدة تحكم الويب الخاصة بـ SafeKit: لا تحتوي على أي خدمة أو مجلد منسوخ مُعدّ مسبقًا. تُدخل قيم تطبيقك، دون كتابة أي برنامج نصي:

| الإعداد | القيمة |
|---|---|
| الخدمات التي يبدأها SafeKit (الماكرو SERVICES) | فارغة افتراضيًا. أدخل أسماء خدمات systemd الخاصة بتطبيقك، بترتيب بدئها، مفصولة بفواصل. |
| البدء عند الإقلاع | **يعطّل** SafeKit بدء هذه الخدمات عند الإقلاع: SafeKit وحده يبدأها، على الخادم الأساسي. |
| عنوان IP الافتراضي | عنوان في الشبكة الفرعية نفسها التي يوجد فيها الخادمان. يستخدمه العملاء، أو يستخدمون اسم DNS يشير إليه. في السحابة، يحل محله موازن حمل سحابي. |
| المجلدات المنسوخة | فارغة افتراضيًا. أدخل مجلدات بيانات التطبيق وتكوينه وسجلاته. يجب أن تكون موجودة على الخادمين. |
| مدققات العمليات | لا شيء افتراضيًا. أضف عمليات التطبيق. إذا توقفت عملية مراقَبة، يعيد SafeKit تشغيل التطبيق. |
| البرنامجان النصيان `start_prim` و`stop_prim` | كما في وحدات التطبيقات الأخرى: يبدآن الخدمات بترتيب قائمة SERVICES ويوقفانها بالترتيب العكسي. إذا لم تبدأ إحدى الخدمات، يوقف SafeKit الوحدة ويسجّل الخطأ. يمكنك تعديلهما في وحدة تحكم الويب، مثلًا لتشغيل أوامر البدء والإيقاف الخاصة بك. |

### حماية التطبيق بالكامل {#linux-application-protection}

  * **عدة خدمات:** أدرج جميع خدمات التطبيق في الماكرو SERVICES، مثل خدمة قاعدة بيانات، ثم خادم التطبيق، ثم واجهة ويب أمامية. يبدأها SafeKit بهذا الترتيب وينقلها عند تجاوز الفشل معًا.
  * **التطبيقات التي ليست خدمات systemd:** ضع أوامر بدئها وإيقافها في البرنامجين النصيين `start_prim` و`stop_prim`.
  * **مدققات التطبيق:** إضافةً إلى مدققات العمليات، أضف مدقق TCP على منفذ التطبيق، أو مدققًا مخصصًا: وهو برنامج نصي تكتبه لاختبار التطبيق، مثلًا بطلب HTTP أو استعلام SQL. عندما يكتشف مدققٌ عطلًا، يعيد SafeKit تشغيل التطبيق على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

## كيف تعمل مجموعة mirror من SafeKit لـ Linux؟ {#safekit-mirror-cluster}

  1. **التشغيل العادي:** يعمل التطبيق على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة في المجلدات المنسوخة إلى الخادم الثانوي في الوقت الفعلي وبشكل متزامن (RPO = 0).
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا اكتشف مدققٌ عطلًا في التطبيق، يعيد SafeKit أولًا تشغيل التطبيق على الخادم نفسه.
  3. **تجاوز الفشل:** يتولى الخادم الثانوي عنوان IP الافتراضي ويشغّل `start_prim`، الذي يبدأ خدمات التطبيق.
  4. **الاستعادة:** يبدأ التطبيق كما بعد انقطاع التيار الكهربائي، مع بياناته المحدَّثة. وتنفذ قاعدة البيانات الاستعادة المعتادة بعد الانهيار (crash recovery).
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر التطبيق في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن بدء التطبيق.

لمزيد من التفاصيل حول النسخ المتماثل ونبضات heartbeat والحماية من انقسام الدماغ (split-brain)، راجع [بنية مجموعة mirror](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## التوافر العالي الأصلي لـ Linux وSafeKit {#native-linux-high-availability-vs-safekit}

يوفر Linux أدوات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل تشغيل أكثر من عقدتين أو بناء حزمة مجموعة (cluster stack) مخصصة. أما **SafeKit** فهو أبسط عندما تريد منتجًا واحدًا بعقدتين يحمي التطبيق مع ملفاته، دون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
Pacemaker + Corosync + DRBD | نعم | خادمان (يوصى بجهاز نصاب) | عدة أدوات يجب تكوينها؛ العزل (fencing) إلزامي  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: خدمات التطبيق ومجلدات بياناتها؛ منتج واحد للنسخ المتماثل وعنوان IP الافتراضي وتجاوز الفشل  

DRBD علامة تجارية مسجلة لـ LINBIT.

## متى لا يكون SafeKit الخيار المناسب لـ Linux {#safekit-ha-limitations}

  * **تحتاج إلى أكثر من عقدتين، أو إلى التوسعة الأفقية (scale-out) للتطبيق نفسه:** استخدم حزمة مجموعة (cluster stack) أو التجميع الأصلي للتطبيق. تعمل وحدة mirror من SafeKit على خادمين.
  * **التطبيق لا يحتفظ بأي بيانات:** قد تكفي عدة مثيلات خلف موازن حمل. يوفر SafeKit أيضًا [مجموعات farm](/ar/architectures/network-load-balancing-cluster/) مع موازنة الحمل للتطبيقات عديمة الحالة.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم النسخ المتماثل غير المتزامن.
  * **أحجام البيانات كبيرة جدًا أو تضم ملايين الملفات:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s. وتستغرق أيضًا وقتًا أطول إذا تجاوز عدد الملفات نحو 1,000,000 ملف.
  * **تحتاج إلى أكثر من 32 وحدة مستقلة:** تشغّل مجموعة SafeKit الواحدة 32 وحدة mirror على الأكثر.

إذا كنت لا تعرف التطبيق جيدًا، فإن التوافر العالي على مستوى الأجهزة الافتراضية باستخدام الوحدة [kvm.safe](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) يشكّل بديلًا: ينسخ SafeKit الجهاز الافتراضي بالكامل وينقله عند تجاوز الفشل. ويستغرق تجاوز الفشل وقتًا أطول، لأن الجهاز الافتراضي يُعاد تشغيله بالكامل.

اطلع على جميع القيود في [دليل التثبيت السريع لـ Linux](/ar/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ Linux {#linux-ha-faq}

### هل أحتاج إلى تغيير تطبيقي؟ {#linux-application-changes}

لا. يبقى التطبيق في مجلداته المعتادة. ويتصل العملاء بعنوان IP الافتراضي بدلًا من عنوان أحد الخوادم.

### هل يمكنني حماية تطبيق ليس خدمة systemd؟ {#linux-non-service-application}

نعم. ضع أوامر بدئه وإيقافه في البرنامجين النصيين `start_prim` و`stop_prim` في الوحدة، من وحدة تحكم الويب.

### ماذا لو كان أحد المجلدات المنسوخة نقطة تركيب (mount point)؟ {#linux-mount-point}

قد يفشل التكوين في هذه الحالة. راجع SK-0030 في [قاعدة معارف SafeKit](https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/SafeKit_8.2_Knowledge_Base.pdf) لحل المشكلة.

### هل يمكنني حماية عدة تطبيقات على الخادمين نفسيهما؟ {#linux-several-applications}

نعم. أنشئ وحدة mirror لكل تطبيق، لكل منها عنوان IP افتراضي ومجلدات خاصة بها. ويمكن أن تعمل كل وحدة على خادم أساسي مختلف، مما يعطي [مجموعة نشط-نشط](/ar/architectures/active-active-cluster-real-time-replication/).

### هل يعمل في السحابة؟ {#linux-cloud}

نعم. في AWS أو Azure أو Google Cloud، يحل موازن حمل سحابي محل عنوان IP الافتراضي. راجع [التوافر العالي في السحابة باستخدام مجموعة mirror](/ar/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: Linux (mirror.safe)](/ar/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
  * [التوافر العالي لـ Windows](/ar/solutions/windows-high-availability-software-synchronous-replication-failover/)
  * [موازنة الحمل وتجاوز الفشل لـ Linux](/ar/solutions/linux-load-balancing-failover/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [نبضات heartbeat وتجاوز الفشل والنصاب (quorum) في مجموعة من عقدتين](/ar/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

{{%  insert-safekit-4-buttons-ar  %}}