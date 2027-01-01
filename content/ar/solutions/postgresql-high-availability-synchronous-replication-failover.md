---
title: "التوافر العالي لـ PostgreSQL دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "التوافر العالي لـ PostgreSQL مع SafeKit: نسخ متزامن وتجاوز الفشل التلقائي على عقدتين لقاعدة البيانات وتطبيقها، دون Patroni أو etcd أو SAN."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit في نشر PostgreSQL, كيف تعمل الوحدة postgresql.safe, ما يحدث أثناء تجاوز الفشل في PostgreSQL, التوافر العالي الأصلي لـ PostgreSQL وSafeKit, متى لا يكون SafeKit الخيار المناسب لـ PostgreSQL, الأسئلة الشائعة حول التوافر العالي لـ PostgreSQL, صفحات ذات صلة"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# التوافر العالي لـ PostgreSQL دون فقدان البيانات {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

يحمي SafeKit قاعدة بيانات PostgreSQL باستخدام مجموعة mirror من خادمين يعتمد على النسخ المتماثل المتزامن وتجاوز الفشل التلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل PostgreSQL على الخادم الآخر. يعمل الحل على Windows وLinux.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![مجموعة mirror من SafeKit لـ PostgreSQL: عنوان IP افتراضي، وتجاوز فشل تلقائي، واسترجاع تلقائي (failback)، ونسخ متماثل في الوقت الفعلي](/images/ar/safekit-postgresql-1024.svg "w:512")

## ما يحميه SafeKit في نشر PostgreSQL {#safekit-mirror-ha-cluster}

يُثبَّت PostgreSQL على الخادمين بالطريقة نفسها. لا ينسخ SafeKit برنامج PostgreSQL، بل ينسخ **دليل البيانات** (data directory) الخاص بمجموعة قواعد البيانات (`PGDATA`)، والذي يحتوي على:

  * **قواعد البيانات**،
  * **سجل الكتابة المسبقة** (WAL، `pg_wal`)،
  * ملفات التكوين المخزنة في دليل البيانات (`postgresql.conf` و`pg_hba.conf`).

إذا كنت تستخدم مساحات جداول (tablespaces) خارج دليل البيانات، فأضف مجلداتها إلى المجلدات المنسوخة.

النسخ المتماثل متزامن ويتم على مستوى البايت. لا تُؤكَّد عملية الكتابة إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي معاملة مُثبَّتة أبدًا (RPO = 0).

يتصل العملاء بـ PostgreSQL عبر **عنوان IP الافتراضي**. بعد تجاوز الفشل، يعيدون الاتصال بالعنوان نفسه، دون أي تغيير من جهة العميل.

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ دليل التثبيت السريع: PostgreSQL (postgresql.safe) ></a>

## كيف تعمل الوحدة postgresql.safe {#postgresql-safe-module}

الوحدة **postgresql.safe** هي تكوين SafeKit جاهز للاستخدام مع PostgreSQL. وهي متوفرة لـ Windows وLinux. تضبط بعض القيم في وحدة تحكم الويب الخاصة بـ SafeKit:

| الإعداد | Windows | Linux |
|---|---|---|
| خدمات PostgreSQL التي يبدأها SafeKit (الماكرو SERVICES) | `postgresql-9.5` افتراضيًا. أدخل اسم خدمتك، مثل `postgresql-x64-16`. | `postgresql` افتراضيًا. أدخل اسم خدمة systemd الخاصة بك إذا كان مختلفًا. |
| البدء عند الإقلاع | يضبط SafeKit هذه الخدمات على **يدوي** (Manual). | **يعطّل** SafeKit بدء هذه الخدمات عند الإقلاع. |
| مدقق العمليات | يراقب `pg_ctl.exe`. | يراقب حالة خدمة systemd `postgresql`. |
| عنوان IP الافتراضي | يتصل به العملاء والتطبيقات، على المنفذ 5432 افتراضيًا. | كما في Windows. |
| المجلدات المنسوخة | دليل البيانات، المحدد في الماكرو POSTGRESQLDIR (`C:\Program Files\PostgreSQL\9.5\data\` افتراضيًا؛ غيّره بحسب إصدارك). لا يُنسخ `pg_stat_tmp` و`postmaster.pid`. | `/var/lib/pgsql/data` افتراضيًا (عائلة Red Hat). لا يُنسخ `pg_stat_tmp`. على Debian وUbuntu، أدخل `/var/lib/postgresql/<version>/main` وأضف `/etc/postgresql/<version>/main` الذي يحتوي على التكوين. |
| الإيقاف القسري | إذا لم تتوقف الخدمة، يحذف `stop_prim` الملف `postmaster.pid` ويوقف عمليات `postgres` المتبقية. | إيقاف عادي للخدمة. |

لإعادة تشغيل خدمات أخرى مع PostgreSQL، مثل pgBouncer، أضفها إلى قائمة SERVICES.

البرنامجان النصيان `start_prim` و`stop_prim` في الوحدة عامّان: يبدآن الخدمات بترتيب قائمة SERVICES ويوقفانها بالترتيب العكسي. إذا لم تبدأ إحدى الخدمات، يوقف SafeKit الوحدة ويسجّل الخطأ. لا تحتاج إلى كتابة برامج نصية. إذا كنت بحاجة إلى تسلسل محدد للبدء أو الإيقاف، يمكنك تخصيص `start_prim` و`stop_prim` من وحدة تحكم الويب.

### حماية تطبيق قائم على PostgreSQL {#postgresql-based-application}

إذا كان تطبيقك يستخدم PostgreSQL، يمكن لـ SafeKit حماية التطبيق بالكامل، وليس قاعدة البيانات فقط:

  * **خدمات التطبيق:** أضف خدمات تطبيقك إلى قائمة SERVICES، بعد خدمات PostgreSQL. يبدأها SafeKit بعد PostgreSQL، ويوقفها قبل PostgreSQL، وينقلها عند تجاوز الفشل مع قاعدة البيانات.
  * **مجلدات التطبيق:** أضف مجلدات تطبيقك (الملفات والتكوين والمستندات) إلى المجلدات المنسوخة، إضافةً إلى مجلدات قاعدة بيانات PostgreSQL. ينسخها SafeKit بشكل متزامن، مثل قاعدة البيانات.
  * **مدققات التطبيق:** أضف مدقق عمليات لكل عملية من عمليات تطبيقك، مثل مدقق `pg_ctl.exe` (Windows) أو مدقق الخدمة `postgresql` (Linux) في الوحدة. لاختبار أعمق، أضف مدقق TCP على منفذ تطبيقك، أو مدققاً مخصصاً: وهو برنامج نصي تكتبه لاختبار التطبيق، مثلاً باستعلام SQL أو طلب HTTP. عندما يكتشف المدقق عطلاً، يعيد SafeKit تشغيل التطبيق على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

هذا فرق حقيقي عن حلول PostgreSQL الأصلية. يحمي النسخ المتماثل المتدفق (streaming replication) وPatroni قاعدة PostgreSQL فقط: تحتاج خوادم التطبيقات وخدماتها وملفاتها إلى حل آخر للتوافر العالي.

## ما يحدث أثناء تجاوز الفشل في PostgreSQL {#safekit-mirror-cluster}

  1. **التشغيل العادي:** يعمل PostgreSQL على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة في المجلدات المنسوخة إلى الخادم الثانوي في الوقت الفعلي.
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا تعطلت إحدى عمليات PostgreSQL، يعيد SafeKit أولًا تشغيل PostgreSQL على الخادم نفسه.
  3. **تجاوز الفشل:** يتولى الخادم الثانوي عنوان IP الافتراضي ويبدأ خدمات PostgreSQL.
  4. **الاستعادة:** يبدأ PostgreSQL ويعيد تطبيق سجل الكتابة المسبقة، كما يحدث بعد انقطاع التيار الكهربائي. ولأن WAL نُسخ بشكل متزامن، فإن كل معاملة مُثبَّتة موجودة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر PostgreSQL في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن بدء PostgreSQL والاستعادة.

لمزيد من التفاصيل حول النسخ المتماثل ونبضات heartbeat والحماية من انقسام الدماغ (split-brain)، راجع [بنية مجموعة mirror](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## التوافر العالي الأصلي لـ PostgreSQL وSafeKit {#native-postgresql-high-availability-vs-safekit}

يوفر PostgreSQL خيارات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل الحاجة إلى نسخ متماثلة قابلة للقراءة أو أكثر من عقدتين أو تجاوز فشل سريع جدًا لقاعدة البيانات. أما **SafeKit** فهو أبسط عندما تريد حلًا واحدًا بعقدتين يحمي قاعدة البيانات أو التطبيق مع ملفاته، مع أي إصدار ودون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
PostgreSQL streaming replication | لا: يدوي أو بأداة خارجية | خادمان | قاعدة البيانات فقط  
Patroni | نعم | خادما قاعدة بيانات + مجموعة etcd من 3 عقد | قاعدة البيانات فقط؛ عدة مكونات (Patroni وetcd ووكيل)  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: قاعدة البيانات وخدمات التطبيق الأخرى ومجلدات بياناتها؛ جميع الإصدارات  

## متى لا يكون SafeKit الخيار المناسب لـ PostgreSQL {#safekit-ha-limitations}

  * **تحتاج إلى خادم احتياطي قابل للقراءة** (hot standby) للتقارير: استخدم النسخ المتماثل المتدفق في PostgreSQL (streaming replication). مع SafeKit، يكون الخادم الثانوي نسخة احتياطية لا يفتحها PostgreSQL.
  * **تحتاج إلى أكثر من عقدتين:** استخدم النسخ المتماثل المتدفق مع Patroni.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم نسخًا متماثلًا غير متزامن.
  * **قاعدة البيانات كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s.

يتمثل أحد البدائل في التوافر العالي على مستوى الأجهزة الافتراضية باستخدام الوحدة [hyperv.safe](/ar/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) أو [kvm.safe](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): يُثبَّت PostgreSQL مرة واحدة فقط، داخل جهاز افتراضي، وينسخ SafeKit الجهاز الافتراضي بالكامل وينقله عند تجاوز الفشل. لا تحتاج إلى تكوين خدمات PostgreSQL ومدققاته ومجلداته: يُحمى الخادم بالكامل كما هو. يستغرق تجاوز الفشل وقتاً أطول، لأن الآلة الافتراضية بأكملها تُعاد تشغيلها.

اطلع على جميع القيود في [دليل التثبيت السريع لـ PostgreSQL](/ar/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ PostgreSQL {#postgresql-ha-faq}

### ما إصدارات PostgreSQL التي يدعمها SafeKit؟ {#postgresql-versions}

لا يعتمد SafeKit على إصدار PostgreSQL. فهو يبدأ خدمة PostgreSQL وينسخ دليل بياناتها. تُدخل اسم الخدمة ودليل البيانات الخاصين بإصدارك.

### هل أحتاج إلى Patroni أو etcd أو وكيل (proxy)؟ {#postgresql-no-patroni}

لا. يوفر SafeKit تجاوز الفشل والنسخ المتماثل وعنوان IP الافتراضي باستخدام خادمين. لا توجد مجموعة etcd ولا عقدة ثالثة ولا وكيل اتصال يلزم تثبيته.

### هل يمكنني حماية عدة مجموعات PostgreSQL (clusters) على الخوادم نفسها؟ {#postgresql-several-clusters}

نعم. أدرج خدمة كل مجموعة في قائمة SERVICES، وأضف دليل بيانات كل مجموعة إلى المجلدات المنسوخة.

### هل يمكن لـ SafeKit أيضًا حماية التطبيق الذي يستخدم PostgreSQL؟ {#postgresql-application-protection}

نعم. راجع [حماية تطبيق قائم على PostgreSQL](#postgresql-based-application).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: PostgreSQL (postgresql.safe)](/ar/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي لـ SQL Server](/ar/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MySQL](/ar/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MariaDB](/ar/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [التوافر العالي لـ Firebird](/ar/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ Oracle](/ar/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

{{%  insert-safekit-4-buttons-ar  %}}