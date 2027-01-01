---
title: "التوافر العالي لـ MariaDB دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "التوافر العالي لـ MariaDB مع SafeKit: نسخ متزامن وتجاوز الفشل التلقائي على عقدتين، دون عقدة Galera ثالثة ودون MaxScale أو SAN."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit في نشر MariaDB, كيف تعمل الوحدة mysql.safe مع MariaDB, ما يحدث أثناء تجاوز الفشل في MariaDB, التوافر العالي الأصلي لـ MariaDB وSafeKit, متى لا يكون SafeKit الخيار المناسب لـ MariaDB, الأسئلة الشائعة حول التوافر العالي لـ MariaDB, صفحات ذات صلة"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# التوافر العالي لـ MariaDB دون فقدان البيانات {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

يحمي SafeKit قاعدة بيانات MariaDB باستخدام مجموعة mirror من خادمين يعتمد على النسخ المتماثل المتزامن وتجاوز الفشل التلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل MariaDB على الخادم الآخر. يعمل الحل على Windows وLinux.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![مجموعة mirror من SafeKit لـ MariaDB: عنوان IP افتراضي، وتجاوز فشل تلقائي، واسترجاع تلقائي (failback)، ونسخ متماثل في الوقت الفعلي](/images/ar/safekit-mariadb-1024.svg "w:512")

## ما يحميه SafeKit في نشر MariaDB {#what-safekit-protects-mariadb}

يُثبَّت MariaDB على الخادمين بالطريقة نفسها. لا ينسخ SafeKit برنامج MariaDB، بل ينسخ **دليل بيانات MariaDB** (data directory)، الذي يحتوي على:

  * **قواعد البيانات** ومساحات جداول InnoDB (tablespaces)،
  * **سجل الإعادة في InnoDB** (redo log) و**السجلات الثنائية** (binary logs)،
  * على Windows، ملف التكوين `my.ini`، الموجود في مجلد البيانات افتراضيًا.

النسخ المتماثل متزامن ويتم على مستوى البايت. لا تُؤكَّد عملية الكتابة إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي معاملة مُثبَّتة أبدًا (RPO = 0).

يتصل العملاء بـ MariaDB عبر **عنوان IP الافتراضي**. بعد تجاوز الفشل، يعيدون الاتصال بالعنوان نفسه، دون أي تغيير من جهة العميل.

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ دليل التثبيت السريع: MariaDB (mysql.safe) ></a>

## كيف تعمل الوحدة mysql.safe مع MariaDB {#mariadb-safe-module}

يستخدم MariaDB الوحدة **mysql.safe**، وهي تكوين SafeKit جاهز للاستخدام مع MySQL وMariaDB. وهي متوفرة لـ Windows وLinux. تضبط بعض القيم في وحدة تحكم الويب الخاصة بـ SafeKit:

| الإعداد | Windows | Linux |
|---|---|---|
| خدمات MariaDB التي يبدأها SafeKit (الماكرو SERVICES) | أدخل اسم خدمة MariaDB الخاصة بك، وهو `MariaDB` افتراضيًا. | أدخل `mariadb`، وهو اسم خدمة systemd الخاصة بـ MariaDB. |
| البدء عند الإقلاع | يضبط SafeKit هذه الخدمات على **يدوي** (Manual). | **يعطّل** SafeKit بدء هذه الخدمات عند الإقلاع. |
| مدقق العمليات | أدخل `mariadbd.exe` (MariaDB 10.5 والإصدارات الأحدث) أو `mysqld.exe`. | أدخل `mariadbd` (MariaDB 10.5 والإصدارات الأحدث) أو `mysqld`. |
| عنوان IP الافتراضي | يتصل به العملاء والتطبيقات، على المنفذ 3306 افتراضيًا. | كما في Windows. |
| المجلدات المنسوخة | أدخل مجلد البيانات، مثل `C:\Program Files\MariaDB <version>\data`. | `/var/lib/mysql` افتراضيًا. |

لإعادة تشغيل خدمات أخرى مع MariaDB، أضفها إلى قائمة SERVICES.

البرنامجان النصيان `start_prim` و`stop_prim` في الوحدة عامّان: يبدآن الخدمات بترتيب قائمة SERVICES ويوقفانها بالترتيب العكسي. إذا لم تبدأ إحدى الخدمات، يوقف SafeKit الوحدة ويسجّل الخطأ. لا تحتاج إلى كتابة برامج نصية. إذا كنت بحاجة إلى تسلسل محدد للبدء أو الإيقاف، يمكنك تخصيص `start_prim` و`stop_prim` من وحدة تحكم الويب.

### حماية تطبيق قائم على MariaDB {#mariadb-based-application}

إذا كان تطبيقك يستخدم MariaDB، يمكن لـ SafeKit حماية التطبيق بالكامل، وليس قاعدة البيانات فقط:

  * **خدمات التطبيق:** أضف خدمات تطبيقك إلى قائمة SERVICES، بعد خدمات MariaDB. يبدأها SafeKit بعد MariaDB، ويوقفها قبل MariaDB، وينقلها عند تجاوز الفشل مع قاعدة البيانات.
  * **مجلدات التطبيق:** أضف مجلدات تطبيقك (الملفات والتكوين والمستندات) إلى المجلدات المنسوخة، إضافةً إلى مجلدات قاعدة بيانات MariaDB. ينسخها SafeKit بشكل متزامن، مثل قاعدة البيانات.
  * **مدققات التطبيق:** أضف مدقق عمليات لكل عملية من عمليات تطبيقك، مثل مدقق `mariadbd` في الوحدة. لاختبار أعمق، أضف مدقق TCP على منفذ تطبيقك، أو مدققاً مخصصاً: وهو برنامج نصي تكتبه لاختبار التطبيق، مثلاً باستعلام SQL أو طلب HTTP. عندما يكتشف المدقق عطلاً، يعيد SafeKit تشغيل التطبيق على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

هذا فرق حقيقي عن حلول MariaDB الأصلية. يحمي النسخ المتماثل في MariaDB (MariaDB replication) وMaxScale وGalera Cluster قاعدة MariaDB فقط: تحتاج خوادم التطبيقات وخدماتها وملفاتها إلى حل آخر للتوافر العالي.

## ما يحدث أثناء تجاوز الفشل في MariaDB {#mariadb-failover-sequence}

  1. **التشغيل العادي:** يعمل MariaDB على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة في المجلدات المنسوخة إلى الخادم الثانوي في الوقت الفعلي.
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا تعطلت إحدى عمليات MariaDB، يعيد SafeKit أولًا تشغيل MariaDB على الخادم نفسه.
  3. **تجاوز الفشل:** يتولى الخادم الثانوي عنوان IP الافتراضي ويبدأ خدمات MariaDB.
  4. **الاستعادة:** يبدأ MariaDB وينفذ InnoDB الاستعادة المعتادة بعد الانهيار (crash recovery) انطلاقًا من سجل الإعادة. ولأن سجل الإعادة نُسخ بشكل متزامن، فإن كل معاملة مُثبَّتة موجودة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر MariaDB في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن بدء MariaDB والاستعادة.

لمزيد من التفاصيل حول النسخ المتماثل ونبضات heartbeat والحماية من انقسام الدماغ (split-brain)، راجع [بنية مجموعة mirror](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## التوافر العالي الأصلي لـ MariaDB وSafeKit {#native-mariadb-high-availability-vs-safekit}

يوفر MariaDB خيارات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل الحاجة إلى نسخ متماثلة قابلة للقراءة أو أكثر من عقدتين أو تجاوز فشل سريع جدًا لقاعدة البيانات. أما **SafeKit** فهو أبسط عندما تريد حلًا واحدًا بعقدتين يحمي قاعدة البيانات أو التطبيق مع ملفاته، مع أي إصدار ودون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
MariaDB replication + MaxScale | نعم، مع MariaDB MaxScale | خادمان + MaxScale | قاعدة البيانات فقط  
MariaDB Galera Cluster | نعم | 3 خوادم | قاعدة البيانات فقط؛ متعدد الأساسي  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: قاعدة البيانات وخدمات التطبيق الأخرى ومجلدات بياناتها؛ جميع الإصدارات  

## متى لا يكون SafeKit الخيار المناسب لـ MariaDB {#mariadb-safekit-limits}

  * **تحتاج إلى نسخ متماثلة للقراءة** (read replicas) لتوزيع حمل القراءة: استخدم النسخ المتماثل في MariaDB. مع SafeKit، يكون الخادم الثانوي نسخة احتياطية لا يفتحها MariaDB.
  * **تحتاج إلى أكثر من عقدتين أو إلى الكتابة على عدة خوادم أساسية (multi-primary):** استخدم MariaDB Galera Cluster.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم نسخًا متماثلًا غير متزامن.
  * **قاعدة البيانات كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s.

يتمثل أحد البدائل في التوافر العالي على مستوى الأجهزة الافتراضية باستخدام الوحدة [hyperv.safe](/ar/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) أو [kvm.safe](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): يُثبَّت MariaDB مرة واحدة فقط، داخل جهاز افتراضي، وينسخ SafeKit الجهاز الافتراضي بالكامل وينقله عند تجاوز الفشل. لا تحتاج إلى تكوين خدمات MariaDB ومدققاته ومجلداته: يُحمى الخادم بالكامل كما هو. يستغرق تجاوز الفشل وقتاً أطول، لأن الآلة الافتراضية بأكملها تُعاد تشغيلها.

اطلع على جميع القيود في [دليل التثبيت السريع لـ MariaDB](/ar/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ MariaDB {#mariadb-ha-faq}

### لماذا يستخدم MariaDB الوحدة mysql.safe؟ {#mariadb-mysql-module}

MariaDB متوافق مع MySQL ويُدار بالطريقة نفسها: خدمة وعملية ودليل بيانات. لا تغيّر في الوحدة سوى اسم الخدمة والمدقق ومجلد البيانات.

### هل أحتاج إلى خادم ثالث أو إلى MaxScale؟ {#mariadb-no-third-server}

لا. يحتاج Galera Cluster إلى ثلاثة خوادم على الأقل، ويحتاج تجاوز الفشل التلقائي مع النسخ المتماثل إلى MaxScale. أما SafeKit فيحتاج إلى خادمين ويوفر عنوان IP الافتراضي بنفسه.

### هل يمكن لـ SafeKit أيضًا حماية التطبيق الذي يستخدم MariaDB؟ {#mariadb-application-protection}

نعم. راجع [حماية تطبيق قائم على MariaDB](#mariadb-based-application).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: MariaDB (mysql.safe)](/ar/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي لـ SQL Server](/ar/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MySQL](/ar/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ Firebird](/ar/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ Oracle](/ar/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

{{%  insert-safekit-4-buttons-ar  %}}