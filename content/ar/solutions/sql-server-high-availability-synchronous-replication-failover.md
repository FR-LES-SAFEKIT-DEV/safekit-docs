---
title: "التوافر العالي لـ SQL Server دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "التوافر العالي لـ SQL Server مع SafeKit: نسخ متزامن وتجاوز الفشل التلقائي على عقدتين لجميع الإصدارات، بما فيها Express وStandard، دون SAN."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit في نشر SQL Server, كيف تعمل الوحدة sqlserver.safe, ما يحدث أثناء تجاوز الفشل في SQL Server, التوافر العالي الأصلي لـ SQL Server وSafeKit, متى لا يكون SafeKit الخيار المناسب لـ SQL Server, الأسئلة الشائعة حول التوافر العالي لـ SQL Server, صفحات ذات صلة"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# التوافر العالي لـ SQL Server دون فقدان البيانات {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

يحمي SafeKit قاعدة بيانات Microsoft SQL Server باستخدام مجموعة mirror من خادمين يعتمد على النسخ المتماثل المتزامن وتجاوز الفشل التلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل SQL Server على الخادم الآخر. يعمل الحل مع جميع إصدارات SQL Server.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![مجموعة mirror من SafeKit لـ Microsoft SQL Server: عنوان IP افتراضي، وتجاوز فشل تلقائي، واسترجاع تلقائي (failback)، ونسخ متماثل في الوقت الفعلي](/images/ar/safekit-sql-server-6-1024.svg "w:512")

## ما يحميه SafeKit في نشر SQL Server {#what-safekit-protects-sqlserver}

يُثبَّت SQL Server على الخادمين بالطريقة نفسها. لا ينسخ SafeKit برنامج SQL Server، بل ينسخ فقط المجلدات التي تتغير أثناء تشغيل SQL Server:

  * **ملفات البيانات** (`.mdf` و`.ndf`) الخاصة بقواعد بياناتك،
  * **ملفات سجل المعاملات** (`.ldf`)،
  * **قواعد بيانات النظام** (`master` و`msdb` و`model`)، بحيث تكون تسجيلات الدخول ومهام SQL Server Agent والإعدادات موجودة أيضًا على الخادم الآخر.

النسخ المتماثل متزامن ويتم على مستوى البايت. لا تُؤكَّد عملية الكتابة إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي معاملة مُثبَّتة أبدًا (RPO = 0).

يتصل العملاء بـ SQL Server عبر **عنوان IP الافتراضي**. بعد تجاوز الفشل، يعيدون الاتصال بالعنوان نفسه، دون أي تغيير من جهة العميل.

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ دليل التثبيت السريع: SQL Server (sqlserver.safe) ></a>

## كيف تعمل الوحدة sqlserver.safe {#sqlserver-safe-module}

الوحدة **sqlserver.safe** هي تكوين SafeKit جاهز للاستخدام مع Microsoft SQL Server على Windows. تضبط بعض القيم في وحدة تحكم الويب الخاصة بـ SafeKit:

| الإعداد | القيمة في sqlserver.safe |
|---|---|
| خدمات SQL Server التي يبدأها SafeKit (الماكرو SERVICES) | `MSSQLServer` افتراضيًا، للمثيل الافتراضي. بالنسبة إلى مثيل مسمّى، أدخل `MSSQL$<instance>`. |
| البدء عند الإقلاع | يضبط SafeKit هذه الخدمات على **يدوي** (Manual). |
| مدقق العمليات | يراقب `sqlservr.exe`. إذا توقفت هذه العملية، يعيد SafeKit تشغيل SQL Server. |
| عنوان IP الافتراضي | يتصل به العملاء والتطبيقات، مثلًا على المنفذ 1433 للمثيل الافتراضي. |
| المجلدات المنسوخة | افتراضيًا، المجلدان `DATA` و`Log` لمثيل افتراضي من SQL Server 2022 (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` و`...\MSSQL\Log`). غيّرهما بحسب إصدارك ومثيلك ومجلدات قواعد بياناتك. |

لإعادة تشغيل خدمات أخرى مع SQL Server، مثل SQL Server Agent (`SQLSERVERAGENT`، أو `SQLAgent$<instance>` لمثيل مسمّى)، أضفها إلى قائمة SERVICES.

البرنامجان النصيان `start_prim` و`stop_prim` في الوحدة عامّان: يبدآن الخدمات بترتيب قائمة SERVICES ويوقفانها بالترتيب العكسي. إذا لم تبدأ إحدى الخدمات، يوقف SafeKit الوحدة ويسجّل الخطأ. لا تحتاج إلى كتابة برامج نصية. إذا كنت بحاجة إلى تسلسل محدد للبدء أو الإيقاف، يمكنك تخصيص `start_prim` و`stop_prim` من وحدة تحكم الويب.

### حماية تطبيق قائم على SQL Server {#sqlserver-based-application}

إذا كان تطبيقك يستخدم SQL Server، يمكن لـ SafeKit حماية التطبيق بالكامل، وليس قاعدة البيانات فقط:

  * **خدمات التطبيق:** أضف خدمات تطبيقك إلى قائمة SERVICES، بعد خدمات SQL Server. يبدأها SafeKit بعد SQL Server، ويوقفها قبل SQL Server، وينقلها عند تجاوز الفشل مع قاعدة البيانات.
  * **مجلدات التطبيق:** أضف مجلدات تطبيقك (الملفات والتكوين والمستندات) إلى المجلدات المنسوخة، إضافةً إلى مجلدات قاعدة بيانات SQL Server. ينسخها SafeKit بشكل متزامن، مثل قاعدة البيانات.
  * **مدققات التطبيق:** أضف مدقق عمليات لكل عملية من عمليات تطبيقك، مثل مدقق `sqlservr.exe` في الوحدة. لاختبار أعمق، أضف مدقق TCP على منفذ تطبيقك، أو مدققاً مخصصاً: وهو برنامج نصي تكتبه لاختبار التطبيق، مثلاً باستعلام SQL أو طلب HTTP. عندما يكتشف المدقق عطلاً، يعيد SafeKit تشغيل التطبيق على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

هذا فرق حقيقي عن حلول SQL Server الأصلية. تحمي مجموعات التوافر Always On (availability groups) ومثيلات مجموعة تجاوز الفشل (failover cluster instances) SQL Server فقط: تحتاج خوادم التطبيقات وخدماتها وملفاتها إلى حل آخر للتوافر العالي.

## ما يحدث أثناء تجاوز الفشل في SQL Server {#sqlserver-failover-sequence}

  1. **التشغيل العادي:** يعمل SQL Server على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة في المجلدات المنسوخة إلى الخادم الثانوي في الوقت الفعلي.
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا تعطلت إحدى عمليات SQL Server، يعيد SafeKit أولًا تشغيل SQL Server على الخادم نفسه.
  3. **تجاوز الفشل:** يتولى الخادم الثانوي عنوان IP الافتراضي ويبدأ خدمات SQL Server.
  4. **الاستعادة:** يبدأ SQL Server وينفذ الاستعادة المعتادة بعد الانهيار (crash recovery) انطلاقًا من سجلات المعاملات. ولأن السجلات نُسخت بشكل متزامن، فإن كل معاملة مُثبَّتة موجودة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر SQL Server في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن بدء SQL Server والاستعادة.

لمزيد من التفاصيل حول النسخ المتماثل ونبضات heartbeat والحماية من انقسام الدماغ (split-brain)، راجع [بنية مجموعة mirror](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## التوافر العالي الأصلي لـ SQL Server وSafeKit {#native-sqlserver-high-availability-vs-safekit}

يوفر SQL Server خيارات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل الحاجة إلى نسخ متماثلة قابلة للقراءة أو أكثر من عقدتين أو تجاوز فشل سريع جدًا لقاعدة البيانات. أما **SafeKit** فهو أبسط عندما تريد حلًا واحدًا بعقدتين يحمي قاعدة البيانات أو التطبيق مع ملفاته، مع أي إصدار ودون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
SQL Server Always On availability groups | نعم | خادمان + شاهد النصاب | Enterprise Edition (مجموعات توافر أساسية في Standard Edition: قاعدة بيانات واحدة لكل مجموعة)  
SQL Server Always On failover cluster instances | نعم | خادمان + شاهد النصاب | تخزين مشترك  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: قاعدة البيانات وخدمات التطبيق الأخرى ومجلدات بياناتها؛ جميع الإصدارات  

لمعرفة المزيد: [SafeKit، بديل لـ Always On لإصداري SQL Server Express وStandard](</ar/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## متى لا يكون SafeKit الخيار المناسب لـ SQL Server {#sqlserver-safekit-limits}

  * **تحتاج إلى نسخة ثانوية قابلة للقراءة** للتقارير أو النسخ الاحتياطي: استخدم مجموعات التوافر Always On (Enterprise Edition).
  * **تحتاج إلى أكثر من عقدتين:** استخدم مجموعات التوافر Always On أو مثيل مجموعة تجاوز الفشل (failover cluster instance).
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم نسخًا متماثلًا غير متزامن.
  * **قاعدة البيانات كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s.

تحقق من شروط ترخيص Microsoft بالنسبة إلى الخادم الثانوي. ويتمثل البديل في التوافر العالي على مستوى الأجهزة الافتراضية باستخدام الوحدة [hyperv.safe](/ar/solutions/hyper-v-replication-automatic-failover-load-balancing/): يُثبَّت SQL Server مرة واحدة فقط، داخل جهاز افتراضي، وينسخ SafeKit الجهاز الافتراضي بالكامل وينقله عند تجاوز الفشل. يستغرق تجاوز الفشل وقتاً أطول، لأن الآلة الافتراضية بأكملها تُعاد تشغيلها.

اطلع على جميع القيود في [دليل التثبيت السريع لـ SQL Server](/ar/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ SQL Server {#sqlserver-ha-faq}

### هل يعمل SafeKit مع SQL Server Express وStandard؟ {#sqlserver-express-standard}

نعم. ينسخ SafeKit ملفات قواعد البيانات، لذا فهو يعمل مع جميع إصدارات SQL Server، بما فيها Express. أما مجموعات التوافر Always On التي تضم عدة قواعد بيانات ونسخًا ثانوية قابلة للقراءة فتتطلب Enterprise Edition. راجع أيضًا [SafeKit، بديل لـ Always On لإصداري SQL Server Express وStandard](/ar/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### هل يمكنني حماية مثيل مسمّى أو عدة مثيلات؟ {#sqlserver-named-instances}

نعم. أدخل خدمة كل مثيل (`MSSQL$<instance>`) في قائمة SERVICES، وأضف مجلدات كل مثيل إلى المجلدات المنسوخة.

### هل تُنقل مهام SQL Server Agent وتسجيلات الدخول عند تجاوز الفشل؟ {#sqlserver-agent-logins}

نعم، إذا كانت قواعد بيانات النظام ضمن المجلدات المنسوخة. أضف خدمة SQL Server Agent إلى قائمة SERVICES حتى تعمل المهام على الخادم الأساسي الجديد.

### هل أحتاج إلى Active Directory أو إلى مجموعة تجاوز فشل Windows؟ {#sqlserver-no-ad}

لا. لا يستخدم SafeKit Windows Server Failover Clustering، ولا يحتاج إلى مجال (domain) أو شاهد نصاب أو تخزين مشترك.

### هل يمكن لـ SafeKit حماية SQL Server على Linux؟ {#sqlserver-linux}

نعم. الوحدة sqlserver.safe مخصصة لـ Windows. على Linux، ابدأ من الوحدة العامة **mirror.safe**: أدخل الخدمة `mssql-server` في قائمة SERVICES، وأضف مدققًا على العملية `sqlservr`، وانسخ المجلد `/var/opt/mssql` الذي يحتوي على قواعد البيانات وسجلاتها.

### هل يمكن لـ SafeKit أيضًا حماية التطبيق الذي يستخدم SQL Server؟ {#sqlserver-application-protection}

نعم. راجع [حماية تطبيق قائم على SQL Server](#sqlserver-based-application).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: SQL Server (sqlserver.safe)](/ar/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي لـ PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MySQL](/ar/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MariaDB](/ar/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [التوافر العالي لـ Firebird](/ar/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ Oracle](/ar/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

Microsoft وSQL Server علامتان تجاريتان لمجموعة شركات Microsoft.

{{%  insert-safekit-4-buttons-ar  %}}