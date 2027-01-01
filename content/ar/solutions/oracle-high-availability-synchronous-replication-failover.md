---
title: "التوافر العالي لـ Oracle دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "التوافر العالي لـ Oracle مع SafeKit: نسخ متزامن وتجاوز الفشل التلقائي على عقدتين لجميع الإصدارات بما فيها SE2، دون RAC أو Data Guard أو SAN."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit في نشر Oracle, كيف تعمل الوحدة oracle.safe, ما يحدث أثناء تجاوز الفشل في Oracle, التوافر العالي الأصلي لـ Oracle وSafeKit, متى لا يكون SafeKit الخيار المناسب لـ Oracle, الأسئلة الشائعة حول التوافر العالي لـ Oracle, صفحات ذات صلة"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# التوافر العالي لـ Oracle دون فقدان البيانات {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

يحمي SafeKit قاعدة بيانات Oracle باستخدام مجموعة mirror من خادمين يعتمد على النسخ المتماثل المتزامن وتجاوز الفشل التلقائي، دون تخزين مشترك.

إذا تعطل أحد الخادمين، ينقل SafeKit عنوان IP الافتراضي ويعيد تشغيل Oracle على الخادم الآخر. يعمل الحل على Windows وLinux.

</div>

![التوافر العالي لقواعد البيانات مع SafeKit: خادما قاعدة بيانات مع النسخ المتزامن والتبديل التلقائي، وتطبيقات متصلة أسفلهما](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![مجموعة mirror من SafeKit لـ Oracle: عنوان IP افتراضي، وتجاوز فشل تلقائي، واسترجاع تلقائي (failback)، ونسخ متماثل في الوقت الفعلي](/images/ar/safekit-oracle-1024.svg "w:512")

## ما يحميه SafeKit في نشر Oracle {#what-safekit-protects-oracle}

يُثبَّت Oracle على الخادمين بالطريقة نفسها. لا ينسخ SafeKit برنامج Oracle، بل ينسخ فقط المجلدات التي تتغير أثناء تشغيل قاعدة البيانات:

  * **ملفات البيانات** (datafiles) الخاصة بقاعدة بياناتك،
  * **ملفات التحكم** (control files)،
  * **سجلات الإعادة المتصلة** (online redo logs)، وسجلات الإعادة المؤرشفة إذا كنت تستخدم وضع ARCHIVELOG.

النسخ المتماثل متزامن ويتم على مستوى البايت. لا تُؤكَّد عملية الكتابة إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي معاملة مُثبَّتة أبدًا (RPO = 0).

يتصل العملاء بـ Oracle عبر **عنوان IP الافتراضي**. بعد تجاوز الفشل، يعيدون الاتصال بالعنوان نفسه، دون أي تغيير من جهة العميل.

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ دليل التثبيت السريع: Oracle (oracle.safe) ></a>

## كيف تعمل الوحدة oracle.safe {#oracle-safe-module}

الوحدة **oracle.safe** هي تكوين SafeKit جاهز للاستخدام مع Oracle. وهي متوفرة لـ Windows وLinux. تضبط بعض القيم في وحدة تحكم الويب الخاصة بـ SafeKit:

| الإعداد | Windows | Linux |
|---|---|---|
| خدمات Oracle التي يبدأها SafeKit (الماكرو SERVICES) | `OracleService` افتراضيًا. أدخل اسم خدمة المثيل، مثل `OracleServiceORCL`. يمكنك إضافة خدمة المستمع (listener) إلى القائمة. | `oracle` افتراضيًا. أدخل اسم خدمة systemd الخاصة بـ Oracle، وهي عادةً `dbora`، التي تبدأ المستمع وقواعد البيانات باستخدام `dbstart` و`dbshut`. إذا لم تكن موجودة، فأنشئها قبل تكوين الوحدة. |
| البدء عند الإقلاع | يضبط SafeKit هذه الخدمات على **يدوي** (Manual). | **يعطّل** SafeKit بدء هذه الخدمات عند الإقلاع. |
| مدقق العمليات | يراقب `oracle.exe`. لمراقبة مثيل واحد فقط، أضف SID الخاص به إلى المدقق. | يراقب عمليات Oracle الخلفية (`ora_*`). لمراقبة مثيل واحد فقط، أضف SID الخاص به إلى المدقق. |
| مدقق المستمع | اختياري (`tnslsnr.exe`)، ومعطّل افتراضيًا. | اختياري (`tnslsnr`)، ومعطّل افتراضيًا. |
| عنوان IP الافتراضي | يستخدمه مستمع Oracle Net (SQL\*Net). اجعل `tnsnames.ora` أو سلاسل الاتصال تشير إليه. | كما في Windows. |
| المجلدات المنسوخة | فارغة افتراضيًا: أدخل مجلدات ملفات البيانات وملفات التحكم وسجلات الإعادة. | كما في Windows. |

لإعادة تشغيل خدمات أخرى مع Oracle، مثل المستمع، أضفها إلى قائمة SERVICES.

البرنامجان النصيان `start_prim` و`stop_prim` في الوحدة عامّان: يبدآن الخدمات بترتيب قائمة SERVICES ويوقفانها بالترتيب العكسي. إذا لم تبدأ إحدى الخدمات، يوقف SafeKit الوحدة ويسجّل الخطأ. لا تحتاج إلى كتابة برامج نصية. إذا كنت بحاجة إلى تسلسل محدد للبدء أو الإيقاف، يمكنك تخصيص `start_prim` و`stop_prim` من وحدة تحكم الويب.

### حماية تطبيق قائم على Oracle {#oracle-based-application}

إذا كان تطبيقك يستخدم Oracle، يمكن لـ SafeKit حماية التطبيق بالكامل، وليس قاعدة البيانات فقط:

  * **خدمات التطبيق:** أضف خدمات تطبيقك إلى قائمة SERVICES، بعد خدمات Oracle. يبدأها SafeKit بعد Oracle، ويوقفها قبل Oracle، وينقلها عند تجاوز الفشل مع قاعدة البيانات.
  * **مجلدات التطبيق:** أضف مجلدات تطبيقك (الملفات والتكوين والمستندات) إلى المجلدات المنسوخة، إضافةً إلى مجلدات قاعدة بيانات Oracle. ينسخها SafeKit بشكل متزامن، مثل قاعدة البيانات.
  * **مدققات التطبيق:** أضف مدقق عمليات لكل عملية من عمليات تطبيقك، مثل مدقق `oracle.exe` (Windows) أو `ora_*` (Linux) في الوحدة. لاختبار أعمق، أضف مدقق TCP على منفذ تطبيقك، أو مدققاً مخصصاً: وهو برنامج نصي تكتبه لاختبار التطبيق، مثلاً باستعلام SQL أو طلب HTTP. عندما يكتشف المدقق عطلاً، يعيد SafeKit تشغيل التطبيق على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

هذا فرق حقيقي عن حلول Oracle الأصلية. يحمي Data Guard وRAC قاعدة البيانات فقط: تحتاج خوادم التطبيقات وخدماتها وملفاتها إلى حل آخر للتوافر العالي.

## ما يحدث أثناء تجاوز الفشل في Oracle {#oracle-failover-sequence}

  1. **التشغيل العادي:** يعمل Oracle على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة في ملفات البيانات وملفات التحكم وسجلات الإعادة إلى الخادم الثانوي في الوقت الفعلي.
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا تعطلت إحدى عمليات Oracle، يعيد SafeKit أولًا تشغيل Oracle على الخادم نفسه.
  3. **تجاوز الفشل:** يتولى الخادم الثانوي عنوان IP الافتراضي ويبدأ خدمات Oracle.
  4. **الاستعادة:** يفتح Oracle قاعدة البيانات وينفذ الاستعادة المعتادة بعد الانهيار (crash recovery) انطلاقًا من سجلات الإعادة. ولأن سجلات الإعادة نُسخت بشكل متزامن، فإن كل معاملة مُثبَّتة موجودة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر Oracle في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن بدء Oracle والاستعادة بعد الانهيار.

لمزيد من التفاصيل حول النسخ المتماثل ونبضات heartbeat والحماية من انقسام الدماغ (split-brain)، راجع [بنية مجموعة mirror](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## التوافر العالي الأصلي لـ Oracle وSafeKit {#native-oracle-high-availability-vs-safekit}

يوفر Oracle خيارات أصلية للتوافر العالي. وهي الخيار الصحيح في بعض الحالات، مثل الحاجة إلى نسخ متماثلة قابلة للقراءة أو أكثر من عقدتين أو تجاوز فشل سريع جدًا لقاعدة البيانات. أما **SafeKit** فهو أبسط عندما تريد حلًا واحدًا بعقدتين يحمي قاعدة البيانات أو التطبيق مع ملفاته، مع أي إصدار ودون تخزين مشترك.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
Oracle Data Guard | نعم، مع مراقب (Fast-Start Failover) | خادمان + مراقب | Enterprise Edition  
Oracle Real Application Clusters (RAC) | نعم | خادمان + تخزين مشترك | تخزين مشترك؛ خيار في Enterprise Edition  
Oracle Standard Edition High Availability | نعم | خادمان + تخزين مشترك | تخزين مشترك (Oracle ASM)؛ Standard Edition 2  
SafeKit | نعم | خادمان | ينقل التطبيق بالكامل عند الفشل: قاعدة البيانات وخدمات التطبيق الأخرى ومجلدات بياناتها؛ جميع الإصدارات  

## متى لا يكون SafeKit الخيار المناسب لـ Oracle {#oracle-safekit-limits}

  * **تحتاج إلى قاعدة بيانات احتياطية قابلة للقراءة** للتقارير أو النسخ الاحتياطي: استخدم Oracle Active Data Guard. مع SafeKit، يكون الخادم الثانوي نسخة احتياطية لا يفتحها Oracle.
  * **تحتاج إلى أكثر من عقدتين أو إلى موازنة تحميل قاعدة البيانات:** استخدم Oracle RAC.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم النسخ المتماثل غير المتزامن، مثل Data Guard.
  * **قاعدة البيانات كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s.
  * **قاعدة البيانات مخزنة في Oracle ASM:** لا يدعم SafeKit Oracle ASM. فهو ينسخ مجلدات من الملفات، لذا يجب تخزين قاعدة البيانات في نظام ملفات.

تحقق من شروط ترخيص Oracle بالنسبة إلى الخادم الثانوي. ويتمثل البديل في التوافر العالي على مستوى الأجهزة الافتراضية باستخدام الوحدة [hyperv.safe](/ar/solutions/hyper-v-replication-automatic-failover-load-balancing/) أو [kvm.safe](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): يُثبَّت Oracle مرة واحدة فقط، داخل جهاز افتراضي، وينسخ SafeKit الجهاز الافتراضي بالكامل وينقله عند تجاوز الفشل. يستغرق تجاوز الفشل وقتاً أطول، لأن الآلة الافتراضية بأكملها تُعاد تشغيلها.

اطلع على جميع القيود في [دليل التثبيت السريع لـ Oracle](/ar/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ Oracle {#oracle-ha-faq}

### هل يعمل SafeKit مع Oracle Standard Edition 2؟ {#oracle-se2}

نعم. ينسخ SafeKit ملفات قاعدة البيانات، لذا فهو يعمل مع جميع إصدارات Oracle. لا تحتاج إلى Enterprise Edition، الذي يتطلبه Data Guard.

### هل يمكنني حماية عدة مثيلات Oracle على الخوادم نفسها؟ {#oracle-several-instances}

نعم. أدرج خدمات كل مثيل في الماكرو SERVICES، وأضف مدققًا لكل SID، وأضف مجلدات كل قاعدة بيانات إلى المجلدات المنسوخة.

### هل أحتاج إلى تغيير تطبيقي؟ {#oracle-application-changes}

لا. يتصل التطبيق بعنوان IP الافتراضي بدلًا من عنوان أحد الخوادم. وتبقى قاعدة البيانات في مجلداتها المعتادة.

### هل يمكن لـ SafeKit أيضًا حماية التطبيق الذي يستخدم Oracle؟ {#oracle-application-protection}

نعم. راجع [حماية تطبيق قائم على Oracle](#oracle-based-application).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: Oracle (oracle.safe)](/ar/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي لـ SQL Server](/ar/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ MySQL](/ar/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

Oracle وMySQL علامتان تجاريتان مسجلتان لشركة Oracle و/أو الشركات التابعة لها.

{{%  insert-safekit-4-buttons-ar  %}}