---
title: "التوافر العالي لـ MySQL دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/mysql-high-availability-synchronous-replication-failover/"
description: "التوافر العالي لـ MySQL مع SafeKit: نسخ متزامن وتجاوز الفشل التلقائي على عقدتين لإصدار Community أو Enterprise، دون InnoDB Cluster أو SAN."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit في نشر MySQL, كيف تعمل الوحدة mysql.safe, ما يحدث أثناء تجاوز الفشل في MySQL, التوافر العالي الأصلي لـ MySQL وSafeKit, متى لا يكون SafeKit الخيار المناسب لـ MySQL, الأسئلة الشائعة حول التوافر العالي لـ MySQL, صفحات ذات صلة"
hashpart: "what-safekit-protects-mysql, mysql-safe-module, mysql-failover-sequence, native-mysql-high-availability-vs-safekit, mysql-safekit-limits, mysql-ha-faq, related-pages"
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
schemaMentions: [{"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "MySQL replication", "maker": "Oracle"}]
schemaApplications: ["MySQL"]
---

# التوافر العالي لـ MySQL دون فقدان البيانات {#mysql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

يحمي SafeKit قاعدة بيانات MySQL باستخدام مجموعة mirror من خادمين يعتمد على النسخ المتماثل المتزامن وتجاوز الفشل التلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل MySQL على الخادم الآخر. يعمل الحل على Windows وLinux.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![مجموعة mirror من SafeKit لـ MySQL: عنوان IP افتراضي، وتجاوز فشل تلقائي، واسترجاع تلقائي (failback)، ونسخ متماثل في الوقت الفعلي](/images/ar/safekit-mysql-1024.svg "w:512")

## ما يحميه SafeKit في نشر MySQL {#what-safekit-protects-mysql}

يُثبَّت MySQL على الخادمين بالطريقة نفسها. لا ينسخ SafeKit برنامج MySQL، بل ينسخ **دليل بيانات MySQL** (data directory)، الذي يحتوي على:

  * **قواعد البيانات** ومساحات جداول InnoDB (tablespaces)،
  * **سجلات الإعادة في InnoDB** (redo logs) و**السجلات الثنائية** (binary logs)،
  * على Windows، ملف التكوين `my.ini`، الموجود في المجلد نفسه افتراضيًا.

النسخ المتماثل متزامن ويتم على مستوى البايت. لا تُؤكَّد عملية الكتابة إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي معاملة مُثبَّتة أبدًا (RPO = 0).

يتصل العملاء بـ MySQL عبر **عنوان IP الافتراضي**. بعد تجاوز الفشل، يعيدون الاتصال بالعنوان نفسه، دون أي تغيير من جهة العميل.

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-mysql/">⚡ دليل التثبيت السريع: MySQL (mysql.safe) ></a>

## كيف تعمل الوحدة mysql.safe {#mysql-safe-module}

الوحدة **mysql.safe** هي تكوين SafeKit جاهز للاستخدام مع MySQL. وهي متوفرة لـ Windows وLinux. تضبط بعض القيم في وحدة تحكم الويب الخاصة بـ SafeKit:

| الإعداد | Windows | Linux |
|---|---|---|
| خدمات MySQL التي يبدأها SafeKit (الماكرو SERVICES) | `mysql` افتراضيًا. أدخل اسم خدمتك، مثل `MySQL80`. | `mysqld` افتراضيًا (عائلة Red Hat). على Debian وUbuntu، اسم الخدمة هو `mysql`. |
| البدء عند الإقلاع | يضبط SafeKit هذه الخدمات على **يدوي** (Manual). | **يعطّل** SafeKit بدء هذه الخدمات عند الإقلاع. |
| مدقق العمليات | يراقب `mysqld.exe`. | يراقب `mysqld`. |
| عنوان IP الافتراضي | يتصل به العملاء والتطبيقات، على المنفذ 3306 افتراضيًا. | كما في Windows. |
| المجلدات المنسوخة | `C:\ProgramData\MySQL\MySQL Server 5.7` افتراضيًا. غيّره بحسب إصدارك، مثل `MySQL Server 8.0`. | `/var/lib/mysql` افتراضيًا. |

لإعادة تشغيل خدمات أخرى مع MySQL، أضفها إلى قائمة SERVICES.

البرنامجان النصيان `start_prim` و`stop_prim` في الوحدة عامّان: يبدآن الخدمات بترتيب قائمة SERVICES ويوقفانها بالترتيب العكسي. إذا لم تبدأ إحدى الخدمات، يوقف SafeKit الوحدة ويسجّل الخطأ. لا تحتاج إلى كتابة برامج نصية. إذا كنت بحاجة إلى تسلسل محدد للبدء أو الإيقاف، يمكنك تخصيص `start_prim` و`stop_prim` من وحدة تحكم الويب.

### حماية تطبيق قائم على MySQL {#mysql-based-application}

إذا كان تطبيقك يستخدم MySQL، يمكن لـ SafeKit حماية التطبيق بالكامل، وليس قاعدة البيانات فقط:

  * **خدمات التطبيق:** أضف خدمات تطبيقك إلى قائمة SERVICES، بعد خدمات MySQL. يبدأها SafeKit بعد MySQL، ويوقفها قبل MySQL، وينقلها عند تجاوز الفشل مع قاعدة البيانات.
  * **مجلدات التطبيق:** أضف مجلدات تطبيقك (الملفات والتكوين والمستندات) إلى المجلدات المنسوخة، إضافةً إلى مجلدات قاعدة بيانات MySQL. ينسخها SafeKit بشكل متزامن، مثل قاعدة البيانات.
  * **مدققات التطبيق:** أضف مدقق عمليات لكل عملية من عمليات تطبيقك، مثل مدقق `mysqld` في الوحدة. لاختبار أعمق، أضف مدقق TCP على منفذ تطبيقك، أو مدققاً مخصصاً: وهو برنامج نصي تكتبه لاختبار التطبيق، مثلاً باستعلام SQL أو طلب HTTP. عندما يكتشف المدقق عطلاً، يعيد SafeKit تشغيل التطبيق على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

هذا فرق حقيقي عن حلول MySQL الأصلية. يحمي النسخ المتماثل في MySQL (MySQL replication) وInnoDB Cluster قاعدة MySQL فقط: تحتاج خوادم التطبيقات وخدماتها وملفاتها إلى حل آخر للتوافر العالي.

## ما يحدث أثناء تجاوز الفشل في MySQL {#mysql-failover-sequence}

  1. **التشغيل العادي:** يعمل MySQL على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة في المجلدات المنسوخة إلى الخادم الثانوي في الوقت الفعلي.
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا تعطلت إحدى عمليات MySQL، يعيد SafeKit أولًا تشغيل MySQL على الخادم نفسه.
  3. **تجاوز الفشل:** يتولى الخادم الثانوي عنوان IP الافتراضي ويبدأ خدمات MySQL.
  4. **الاستعادة:** يبدأ MySQL وينفذ InnoDB الاستعادة المعتادة بعد الانهيار (crash recovery) انطلاقًا من سجلات الإعادة. ولأن سجلات الإعادة نُسخت بشكل متزامن، فإن كل معاملة مُثبَّتة موجودة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر MySQL في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن بدء MySQL والاستعادة.

لمزيد من التفاصيل حول النسخ المتماثل ونبضات heartbeat والحماية من انقسام الدماغ (split-brain)، راجع [بنية مجموعة mirror](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## التوافر العالي الأصلي لـ MySQL وSafeKit {#native-mysql-high-availability-vs-safekit}

يوفر MySQL خيارات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل الحاجة إلى نسخ متماثلة قابلة للقراءة أو أكثر من عقدتين أو تجاوز فشل سريع جدًا لقاعدة البيانات. أما **SafeKit** فهو أبسط عندما تريد حلًا واحدًا بعقدتين يحمي قاعدة البيانات أو التطبيق مع ملفاته، مع أي إصدار ودون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
MySQL replication | لا: يدوي أو بأداة خارجية | خادمان | قاعدة البيانات فقط  
MySQL InnoDB Cluster | نعم | 3 خوادم | قاعدة البيانات فقط  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: قاعدة البيانات وخدمات التطبيق الأخرى ومجلدات بياناتها؛ جميع الإصدارات  

## متى لا يكون SafeKit الخيار المناسب لـ MySQL {#mysql-safekit-limits}

  * **تحتاج إلى نسخ متماثلة للقراءة** (read replicas) لتوزيع حمل القراءة: استخدم النسخ المتماثل في MySQL. مع SafeKit، يكون الخادم الثانوي نسخة احتياطية لا يفتحها MySQL.
  * **تحتاج إلى أكثر من عقدتين أو إلى الكتابة على عدة خوادم أساسية (multi-primary):** استخدم MySQL InnoDB Cluster.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم نسخًا متماثلًا غير متزامن.
  * **قاعدة البيانات كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s.

إذا كنت تستخدم MySQL Enterprise Edition، فتحقق من شروط ترخيص Oracle بالنسبة إلى الخادم الثانوي. ويتمثل البديل في التوافر العالي على مستوى الأجهزة الافتراضية باستخدام الوحدة [hyperv.safe](/ar/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) أو [kvm.safe](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): يُثبَّت MySQL مرة واحدة فقط، داخل جهاز افتراضي، وينسخ SafeKit الجهاز الافتراضي بالكامل وينقله عند تجاوز الفشل. لا تحتاج إلى تكوين خدمات MySQL ومدققاته ومجلداته: يُحمى الخادم بالكامل كما هو. يستغرق تجاوز الفشل وقتاً أطول، لأن الآلة الافتراضية بأكملها تُعاد تشغيلها.

اطلع على جميع القيود في [دليل التثبيت السريع لـ MySQL](/ar/quick-install/safekit-quick-installation-guide-with-mysql/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ MySQL {#mysql-ha-faq}

### هل يعمل SafeKit مع MySQL Community Edition؟ {#mysql-community}

نعم. ينسخ SafeKit ملفات قواعد البيانات، لذا فهو يعمل مع MySQL Community Edition وMySQL Enterprise Edition.

### هل أحتاج إلى خادم ثالث؟ {#mysql-no-third-server}

لا. يحتاج InnoDB Cluster إلى ثلاثة خوادم على الأقل. أما SafeKit فيحتاج إلى خادمين، دون شاهد.

### هل يعمل SafeKit أيضًا مع MariaDB؟ {#mysql-mariadb}

نعم. تحمي الوحدة mysql.safe نفسها MariaDB. راجع [التوافر العالي لـ MariaDB](/ar/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/).

### هل يمكن لـ SafeKit أيضًا حماية التطبيق الذي يستخدم MySQL؟ {#mysql-application-protection}

نعم. راجع [حماية تطبيق قائم على MySQL](#mysql-based-application).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: MySQL (mysql.safe)](/ar/quick-install/safekit-quick-installation-guide-with-mysql/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي لـ SQL Server](/ar/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MariaDB](/ar/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [التوافر العالي لـ Firebird](/ar/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ Oracle](/ar/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

Oracle وMySQL علامتان تجاريتان مسجلتان لشركة Oracle و/أو الشركات التابعة لها.

{{%  insert-safekit-4-buttons-ar  %}}