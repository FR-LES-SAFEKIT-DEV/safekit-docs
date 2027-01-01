---
title: "التوافر العالي لـ Firebird دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "التوافر العالي لـ Firebird مع SafeKit: نسخ متزامن وتجاوز الفشل التلقائي على عقدتين للخادم وقواعد بياناته على Windows أو Linux، دون SAN."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit في نشر Firebird, كيف تعمل الوحدة firebird.safe, ما يحدث أثناء تجاوز الفشل في Firebird, التوافر العالي الأصلي لـ Firebird وSafeKit, متى لا يكون SafeKit الخيار المناسب لـ Firebird, الأسئلة الشائعة حول التوافر العالي لـ Firebird, صفحات ذات صلة"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 27 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# التوافر العالي لـ Firebird دون فقدان البيانات {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

يحمي SafeKit قاعدة بيانات Firebird باستخدام مجموعة mirror من خادمين يعتمد على النسخ المتماثل المتزامن وتجاوز الفشل التلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل Firebird على الخادم الآخر. يعمل الحل على Windows وLinux.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![مجموعة mirror من SafeKit لـ Firebird: عنوان IP افتراضي، وتجاوز فشل تلقائي، واسترجاع تلقائي (failback)، ونسخ متماثل في الوقت الفعلي](/images/ar/safekit-firebird-1024.svg "w:512")

## ما يحميه SafeKit في نشر Firebird {#what-safekit-protects-firebird}

يُثبَّت Firebird على الخادمين بالطريقة نفسها. لا ينسخ SafeKit برنامج Firebird، بل ينسخ المجلدات التي تحتوي على:

  * **ملفات قواعد بياناتك** (`.fdb`)،
  * ملفات التكوين التي تعدّلها، مثل `databases.conf`، إذا أضفت مجلدها.

قاعدة بيانات Firebird ملف واحد يتغير مع كل عملية كتابة. ينسخ SafeKit كل عملية كتابة بشكل متزامن، على مستوى البايت.

النسخ المتماثل متزامن ويتم على مستوى البايت. لا تُؤكَّد عملية الكتابة إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي معاملة مُثبَّتة أبدًا (RPO = 0).

يتصل العملاء بـ Firebird عبر **عنوان IP الافتراضي**. بعد تجاوز الفشل، يعيدون الاتصال بالعنوان نفسه، دون أي تغيير من جهة العميل.

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ دليل التثبيت السريع: Firebird (firebird.safe) ></a>

## كيف تعمل الوحدة firebird.safe {#firebird-safe-module}

الوحدة **firebird.safe** هي تكوين SafeKit جاهز للاستخدام مع Firebird. وهي متوفرة لـ Windows وLinux. تضبط بعض القيم في وحدة تحكم الويب الخاصة بـ SafeKit:

| الإعداد | Windows | Linux |
|---|---|---|
| خدمات Firebird التي يبدأها SafeKit (الماكرو SERVICES) | `Firebird Server - DefaultInstance` افتراضيًا. | `firebird` افتراضيًا. أدخل اسم خدمة systemd الخاصة بك إذا كان مختلفًا. |
| البدء عند الإقلاع | يضبط SafeKit هذه الخدمات على **يدوي** (Manual). | **يعطّل** SafeKit بدء هذه الخدمات عند الإقلاع. |
| مدقق العمليات | يراقب `firebird.exe`. | يراقب `firebird`. |
| عنوان IP الافتراضي | يتصل به العملاء والتطبيقات، على المنفذ 3050 افتراضيًا. | كما في Windows. |
| المجلدات المنسوخة | مجلد قاعدة البيانات النموذجية لـ Firebird 3.0 افتراضيًا (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). استبدله بمجلدات قواعد بياناتك. | `/opt/firebird/examples/empbuild` افتراضيًا. استبدله بمجلدات قواعد بياناتك. |

لإعادة تشغيل خدمات أخرى مع Firebird، أضفها إلى قائمة SERVICES.

البرنامجان النصيان `start_prim` و`stop_prim` في الوحدة عامّان: يبدآن الخدمات بترتيب قائمة SERVICES ويوقفانها بالترتيب العكسي. إذا لم تبدأ إحدى الخدمات، يوقف SafeKit الوحدة ويسجّل الخطأ. لا تحتاج إلى كتابة برامج نصية. إذا كنت بحاجة إلى تسلسل محدد للبدء أو الإيقاف، يمكنك تخصيص `start_prim` و`stop_prim` من وحدة تحكم الويب.

### حماية تطبيق قائم على Firebird {#firebird-based-application}

إذا كان تطبيقك يستخدم Firebird، يمكن لـ SafeKit حماية التطبيق بالكامل، وليس قاعدة البيانات فقط:

  * **خدمات التطبيق:** أضف خدمات تطبيقك إلى قائمة SERVICES، بعد خدمات Firebird. يبدأها SafeKit بعد Firebird، ويوقفها قبل Firebird، وينقلها عند تجاوز الفشل مع قاعدة البيانات.
  * **مجلدات التطبيق:** أضف مجلدات تطبيقك (الملفات والتكوين والمستندات) إلى المجلدات المنسوخة، إضافةً إلى مجلدات قاعدة بيانات Firebird. ينسخها SafeKit بشكل متزامن، مثل قاعدة البيانات.
  * **مدققات التطبيق:** أضف مدقق عمليات لكل عملية من عمليات تطبيقك، مثل مدقق `firebird` في الوحدة. لاختبار أعمق، أضف مدقق TCP على منفذ تطبيقك، أو مدققاً مخصصاً: وهو برنامج نصي تكتبه لاختبار التطبيق، مثلاً باستعلام SQL أو طلب HTTP. عندما يكتشف المدقق عطلاً، يعيد SafeKit تشغيل التطبيق على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

هذا فرق حقيقي عن حلول Firebird الأصلية. يحمي النسخ المتماثل في Firebird (Firebird replication) قاعدة البيانات فقط، ولا يوفر تجاوز فشل تلقائيًا: تحتاج خوادم التطبيقات وخدماتها وملفاتها إلى حل آخر للتوافر العالي.

## ما يحدث أثناء تجاوز الفشل في Firebird {#firebird-failover-sequence}

  1. **التشغيل العادي:** يعمل Firebird على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة في المجلدات المنسوخة إلى الخادم الثانوي في الوقت الفعلي.
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا تعطلت إحدى عمليات Firebird، يعيد SafeKit أولًا تشغيل Firebird على الخادم نفسه.
  3. **تجاوز الفشل:** يتولى الخادم الثانوي عنوان IP الافتراضي ويبدأ خدمات Firebird.
  4. **الاستعادة:** يبدأ Firebird ويفتح قواعد البيانات. ولأن كل عملية كتابة نُسخت بشكل متزامن، فإن كل معاملة مُثبَّتة موجودة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر Firebird في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن بدء Firebird والاستعادة.

لمزيد من التفاصيل حول النسخ المتماثل ونبضات heartbeat والحماية من انقسام الدماغ (split-brain)، راجع [بنية مجموعة mirror](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## التوافر العالي الأصلي لـ Firebird وSafeKit {#native-firebird-high-availability-vs-safekit}

يوفر Firebird خيارات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل الحاجة إلى نسخ متماثلة قابلة للقراءة أو أكثر من عقدتين أو تجاوز فشل سريع جدًا لقاعدة البيانات. أما **SafeKit** فهو أبسط عندما تريد حلًا واحدًا بعقدتين يحمي قاعدة البيانات أو التطبيق مع ملفاته، مع أي إصدار ودون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
Firebird replication | لا: يدوي أو بأداة خارجية | خادمان | قاعدة البيانات فقط؛ متزامن أو غير متزامن (Firebird 4 والإصدارات الأحدث)  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: قاعدة البيانات وخدمات التطبيق الأخرى ومجلدات بياناتها؛ جميع الإصدارات  

## متى لا يكون SafeKit الخيار المناسب لـ Firebird {#firebird-safekit-limits}

  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم نسخًا متماثلًا غير متزامن.
  * **قاعدة البيانات كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s.

يتمثل أحد البدائل في التوافر العالي على مستوى الأجهزة الافتراضية باستخدام الوحدة [hyperv.safe](/ar/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) أو [kvm.safe](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): يُثبَّت Firebird مرة واحدة فقط، داخل جهاز افتراضي، وينسخ SafeKit الجهاز الافتراضي بالكامل وينقله عند تجاوز الفشل. لا تحتاج إلى تكوين خدمات Firebird ومدققاته ومجلداته: يُحمى الخادم بالكامل كما هو. يستغرق تجاوز الفشل وقتاً أطول، لأن الآلة الافتراضية بأكملها تُعاد تشغيلها.

اطلع على جميع القيود في [دليل التثبيت السريع لـ Firebird](/ar/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ Firebird {#firebird-ha-faq}

### ما إصدارات Firebird التي يدعمها SafeKit؟ {#firebird-versions}

لا يعتمد SafeKit على إصدار Firebird. فهو يبدأ خدمة Firebird وينسخ ملفات قواعد البيانات. القيم الافتراضية للوحدة مخصصة لـ Firebird 3.0: غيّر اسم الخدمة والمجلدات بحسب إصدارك.

### هل يوفر النسخ المتماثل في Firebird تجاوز فشل تلقائيًا؟ {#firebird-native-failover}

لا. ينسخ Firebird 4 والإصدارات الأحدث قاعدة البيانات، لكن التبديل إلى النسخة المتماثلة يتم يدويًا أو يتطلب أداة خارجية. يضيف SafeKit تجاوز الفشل التلقائي وعنوان IP الافتراضي ونسخ التطبيق.

### هل يمكن لـ SafeKit أيضًا حماية التطبيق الذي يستخدم Firebird؟ {#firebird-application-protection}

نعم. راجع [حماية تطبيق قائم على Firebird](#firebird-based-application).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: Firebird (firebird.safe)](/ar/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي لـ SQL Server](/ar/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MySQL](/ar/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MariaDB](/ar/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [التوافر العالي لـ Oracle](/ar/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

{{%  insert-safekit-4-buttons-ar  %}}