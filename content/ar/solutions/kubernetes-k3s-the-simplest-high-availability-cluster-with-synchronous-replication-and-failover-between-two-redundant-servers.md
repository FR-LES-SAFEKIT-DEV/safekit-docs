---
title: "التوافر العالي لـ Kubernetes K3s بعقدتين فقط"
canonical: "https://safekit.eviden.com/ar/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "التوافر العالي لـ K3s على عقدتين مع SafeKit: نسخ مخزن بيانات MariaDB ووحدات تخزين NFS، وIP افتراضي وتجاوز فشل تلقائي، دون نصاب etcd ودون Longhorn."
category: "solutions"
lang: "ar"
topics: "توافر عالٍ بسيط لـ K3s: لماذا تختار SafeKit بدلًا من MetalLB وLonghorn؟, كيف تعمل مجموعة mirror من SafeKit مع Kubernetes K3s؟, كيف تعمل الوحدة k3s.safe, مقارنة: SafeKit مقابل حزمة K3s القياسية (MetalLB وLonghorn), متى لا يكون SafeKit الخيار المناسب لـ K3s, الأسئلة الشائعة: كيف يطبّق SafeKit مجموعة توافر عالٍ لـ Kubernetes K3s؟, صفحات ذات صلة"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "التوافر العالي للحاويات مع SafeKit: نسخ الحاويات في الوقت الحقيقي بين خادمين مع التبديل التلقائي"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["K3s"]
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# التوافر العالي لـ Kubernetes K3s بعقدتين فقط {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

التوافر العالي لـ Kubernetes K3s على عقدتين مع SafeKit: نسخ متزامن وتجاوز فشل تلقائي، دون تخزين خارجي ودون نصاب etcd.

</div>

![التوافر العالي للحاويات مع SafeKit: نسخ الحاويات في الوقت الحقيقي بين خادمين مع التبديل التلقائي](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![بنية SafeKit للتوافر العالي لـ K3s بعقدتين: IP افتراضي، نسخ في الوقت الفعلي وتجاوز فشل تلقائي](/images/ar/safekit-mirror-k3s-1024.svg "w:512")

**توافر عالٍ (HA) بدون مشاركة لمجموعات K3s من عقدتين**

## توافر عالٍ بسيط لـ K3s: لماذا تختار SafeKit بدلًا من MetalLB وLonghorn؟ {#safekit-k3s-ha-introduction}

الإضافات مفتوحة المصدر المعتادة لتحقيق التوافر العالي في K3s (MetalLB أو kube-vip لعنوان IP الافتراضي، وLonghorn للتخزين المنسوخ) تعمل جيدًا في مراكز البيانات الكبيرة، لكنها معقدة للمواقع المحلية ذات العقدتين. يستبدل **SafeKit** أدوات الشبكة والتخزين المنفصلة هذه بمحرك واحد للتوافر العالي.

### لماذا تستخدم SafeKit للتوافر العالي (HA) لـ K3s بعقدتين؟ {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **توافر عالٍ حقيقي بعقدتين:** يوفر SafeKit تكرارًا كاملًا باستخدام **عقدتين** فقط. لا حاجة إلى عقدة ثالثة لنصاب _etcd_.
  * **لا فقدان للبيانات (RPO=0):** يحل **النسخ المتزامن على مستوى البايت** محل التخزين الثقيل على مستوى الكتل، بأداء أقراص SSD المحلية.
  * **النسخ على مستوى الملفات:** النسخ شفاف للتطبيق. يحمي SafeKit قواعد البيانات وكل المجلدات والبيانات المرتبطة بها. تنسخ المجلدات الحالية في أماكن تثبيتها، حتى على **قرص النظام**.
  * **IP افتراضي مدمج (VIP):** يدير SafeKit عنوان IP الخاص بالمجموعة على مستوى النواة. لا حاجة إلى إعداد **MetalLB**.
  * **تجاوز الفشل والاسترجاع (failback) تلقائيًا:** إذا تعطلت عقدة، تتولى العقدة الأخرى العمل فورًا. وعند إصلاح العقدة المتعطلة، **يعيد SafeKit مزامنة البيانات تلقائيًا**، دون أي تدخل يدوي.
  * **استهلاك منخفض جدًا للموارد:** لا يحتاج SafeKit إلى حاويات pods للتخزين (CSI/Longhorn) أو للشبكة (CNI/MetalLB). تبقى ذاكرة RAM ووحدة CPU متاحتين أكثر لتطبيقاتك.
  * **لغير المتخصصين في تقنية المعلومات:** تحل **وحدة تحكم ويب بسيطة** ونصوص نشر تلقائية محل ملفات **YAML المعقدة للبنية التحتية** الخاصة بالشبكة والتخزين. وتتفرغ أنت لتطبيقاتك.


<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ دليل التثبيت السريع لمجموعة Kubernetes HA ></a>

## كيف تعمل مجموعة mirror من SafeKit مع Kubernetes K3s؟ {#safekit-mirror-cluster}

### كيف يوفر SafeKit التوافر العالي لـ K3s؟ {#safekit-k3s-architecture-table}

**بنية مجموعة K3s من عقدتين مع SafeKit وتكرارها**

مجموعة K3s من عقدتين | SafeKit PRIM (العقدة الأساسية) | SafeKit SECOND (العقدة الثانوية)  
---|---|---  
عبء العمل | خدمات K3s master وagent نشطة: تدير المجموعة وتشغّل pods. | خدمات K3s master وagent نشطة أيضًا: تتقاسم الحمل وتوفر التوافر العالي.  
تخزين NFS ووحدات PV |  • يستضيف IP الافتراضي ومنفذ NFS<br>• يدير عمليات تصدير NFS النشطة<br>• يخزن وحدات التخزين الدائمة (PVs) لـ K3s  | نسخ متطابق متزامن: ينسخ SafeKit جميع وحدات التخزين الدائمة في الوقت الفعلي، دون فقدان للبيانات.  
قاعدة بيانات الإعداد |  • يستضيف IP الافتراضي ومنفذ MariaDB<br>• يدير قاعدة بيانات إعداد K3s النشطة  | نسخ قاعدة البيانات: تُنسخ قاعدة بيانات MariaDB بشكل متزامن، فتُحفظ حالة المجموعة عند تجاوز الفشل.  
  
**تجاوز الفشل التلقائي:** إذا تعطلت العقدة الأساسية، ينقل SafeKit تلقائيًا عناوين IP الافتراضية وخدمات التخزين إلى العقدة الثانوية. وتستمر مجموعة K3s في العمل.

### الخطوة 1: نسخ الملفات على مستوى البايت في مجموعة mirror {#step-1-byte-level-file-replication-in-a-mirror-cluster}

توضح هذه الخطوة بنية التوافر العالي بين **الخادم 1 (PRIM)** و**الخادم 2 (SECOND)**. يشغّل الخادمان مكونات K3s master وagent، كما هو موضح في [جدول البنية](#safekit-k3s-architecture-table).


![نسخ الملفات على مستوى البايت في مجموعة mirror لـ Kubernetes K3s](/images/en/safekit-prim-second-300.png "w:300")


يكون **IP الافتراضي (VIP)** و**التخزين الدائم NFS** و**MariaDB** نشطة فقط على الخادم 1 (PRIM). تقرأ K3s master على العقدتين حالة المجموعة عبر IP الافتراضي ومنفذ MariaDB. يوفر SafeKit [النسخ المتزامن](</ar/best-practises/synchronous-replication-vs-asynchronous-replication/>) لـ MariaDB ولملفات NFS الدائمة: **لا تُفقد أي بيانات (RPO=0)** بعد حدوث عطل.

توزع K3s master عبء العمل على العقدتين (أو أكثر) عبر التواصل المباشر مع K3s agent. يتصل العملاء الخارجيون بـ[عنوان IP الافتراضي للمجموعة](</ar/best-practises/how-a-virtual-ip-address-works/>) على العقدة PRIM. وباستخدام آليات Kubernetes القياسية، يرسل K3s master حركة المرور إلى pods على العقد المختلفة. كما تصل pods إلى **وحدات التخزين الدائمة (PVs)** الخاصة بها على الخادم PRIM عبر IP الافتراضي ومنفذ NFS.

### الخطوة 2: تجاوز الفشل التلقائي واستمرارية الخدمة {#step-2-automatic-failover-and-service-continuity}

عندما يتعطل **الخادم 1 (PRIM)**، يتولى **الخادم 2 (SECOND)** إدارة المجموعة تلقائيًا.


![تجاوز الفشل في مجموعة mirror لـ Kubernetes K3s](/images/en/safekit-stop-alone-300.png "w:300")


يكتشف SafeKit العطل وينقل فورًا **عنوان IP الافتراضي** للمجموعة إلى الخادم 2. ثم يبدأ **MariaDB** و**خدمات NFS** المحلية. وبفضل النسخ المتزامن في الخطوة 1، تكون جميع قواعد بيانات MariaDB وملفات وحدات التخزين الدائمة (PV) في NFS محدّثة بالفعل على الخادم 2: لا تُفقد أي بيانات.

تُحفظ حالة المجموعة، لذلك يستمر **K3s master** على الخادم 2 في العمل. فهو يكتشف فقدان agent الخادم 1 ويعيد جدولة pods المتأثرة تلقائيًا على K3s agent المتبقية. إجمالي وقت تجاوز الفشل (RTO) هو وقت اكتشاف العطل (30 ثانية افتراضيًا) مضافًا إليه الوقت الذي يحتاجه K3s للبدء على العقدة الثانوية.

أثناء توقف الخادم 1، يستمر MariaDB وNFS في العمل على الخادم 2 ويكتبان التغييرات محليًا فقط.

### الخطوة 3: الاسترجاع (failback) وإعادة الدمج التلقائية {#step-3-failback-and-automatic-reintegration}

يحدث **الاسترجاع (failback)** عندما يُعاد تشغيل الخادم 1 بعد إصلاح المشكلة. يعيد SafeKit تلقائيًا مزامنة ملفات MariaDB وNFS، وينسخ فقط البيانات التي تغيرت على الخادم 2 أثناء التوقف. لا تؤدي إعادة الدمج إلى **انقطاع الخدمة**: يستمر K3s master وagent في العمل على الخادم 2.


![إعادة المزامنة التلقائية والاسترجاع في مجموعة mirror لـ K3s](/images/en/safekit-resynchro-alone-300.png "w:300")


يكيّف SafeKit وقت الاستعادة حسب طريقة توقف الخادم:

  * **إيقاف تشغيل سليم:** إذا أُوقف SafeKit بشكل طبيعي على الخادم 1، فلا تُعاد مزامنة إلا المناطق المعدلة داخل الملفات، باستخدام **خرائط بت (bitmaps) لتتبع التعديلات**. وتكون إعادة الدمج سريعة جدًا.
  * **تعطل النظام (مثل انقطاع التيار الكهربائي):** إذا توقف الخادم 1 بشكل غير طبيعي، لا تُستخدم خرائط البت حفاظًا على الأمان. يعيد SafeKit مزامنة جميع الملفات المعدلة بعد آخر نقطة مزامنة، مما يضمن **سلامة البيانات الكاملة**.


### الخطوة 4: استعادة التوافر العالي وتوزيع الحمل {#step-4-restoring-high-availability-and-load-distribution}

بعد إعادة الدمج، تعود المجموعة إلى **وضع النسخ المتطابق الكامل**، كما في الخطوة 1. ويُستعاد التوافر العالي: يبقى **MariaDB** و**NFS** نشطين على الخادم 2، وينسخ SafeKit جميع تغييرات الملفات إلى الخادم 1 في الوقت الفعلي.


![العودة إلى التشغيل العادي في مجموعة mirror لـ Kubernetes K3s](/images/en/safekit-second-prim-300.png "w:300")


يُعاد تشغيل **K3s master** و**K3s agent** تلقائيًا على الخادم 1. يرى مجدول Kubernetes الخادم 1 عقدة سليمة من جديد، ويمكنه إعادة نقل pods لتوزيع الحمل على الخادمين.

إذا أراد المسؤول تشغيل MariaDB وNFS على الخادم 1 مرة أخرى (دوره الأصلي PRIM)، يمكن بدء **تبديل (switchover)** يدويًا من وحدة تحكم الويب في الوقت المناسب، أو جعله تلقائيًا في الإعداد.

## كيف تعمل الوحدة k3s.safe {#k3s-safe-module}

الوحدة **k3s.safe** هي إعداد SafeKit جاهز للاستخدام لمجموعة K3s من عقدتين على Linux. يثبّت البرنامج النصي `k3sconfig.sh`، المرفق مع الوحدة، كلًّا من MariaDB وخادم NFS وSafeKit وK3s على عقدتين تعملان بنظام Ubuntu 24.04، ثم يُعدّ الوحدة.

| الإعداد | القيمة في k3s.safe |
|---|---|
| `VIRTUALIP` | عنوان IP الافتراضي للمجموعة. يستمع عليه MariaDB وخادم NFS، ويصل العملاء عبره إلى خدمات K3s. |
| مخزن بيانات K3s | يخزّن K3s حالة المجموعة في **MariaDB** (مخزن بيانات خارجي) بدلًا من etcd. ينسخ SafeKit المجلد `/var/lib/mysql` ويراقب العملية `mariadbd` (الماكرو `MYSQLPROC`). |
| `STORAGEDIR` | `/var/SKreplicated-storage` افتراضيًا. يحتوي على ملف واحد، `replicatedVolume`، مهيأ بنظام ملفات XFS. ينسخ SafeKit هذا المجلد. |
| `NFSPROVDIR` | `/var/SKexported-storage` افتراضيًا. تُركّب العقدة الأساسية ملف وحدة التخزين المنسوخة على هذا المجلد وتصدّره عبر NFS. |
| وحدات التخزين الدائمة | ينشئ مخطط Helm المسمى `nfs-subdir-external-provisioner` وحدات التخزين الدائمة (PVs) الخاصة بالـ pods على مشاركة NFS هذه، باستخدام فئة التخزين `nfs-client`. |

ما تفعله البرامج النصية للوحدة:

  * **على العقدة الأساسية (`start_prim`):** يبدأ MariaDB على IP الافتراضي، ويركّب وحدة التخزين المنسوخة، ويبدأ خادم NFS ويصدّر المشاركة، ثم يبدأ K3s ويجعل العقدة قابلة للجدولة (`kubectl uncordon`).
  * **على العقدة الثانوية (`start_second`):** يبدأ K3s ويجعل العقدة قابلة للجدولة. تشغّل العقدتان كلتاهما pods.
  * **عند الإيقاف (`stop_prim`):** يفرّغ العقدة (`kubectl drain`)، ويوقف K3s، ويوقف خادم NFS ويفك تركيب وحدة التخزين، ثم يوقف MariaDB.

يمكن تعديل البرامج النصية من وحدة تحكم الويب إذا احتاج نشرك إلى إجراءات أخرى.

### حماية التطبيقات التي تعمل في K3s {#k3s-application-checkers}

تنشر تطبيقاتك باستخدام أدوات Kubernetes المعتادة (Helm وYAML). استخدم فئة التخزين `nfs-client` لوحدات التخزين الدائمة الخاصة بها: فينسخ SafeKit بياناتها عندئذٍ. يستمع موازن حمل الخدمات في K3s (Klipper) على عنوان IP الافتراضي، لذا يصل المستخدمون إلى التطبيقات على `http://<virtual-ip>:<port>` بعد تجاوز الفشل.

  * **مسابير Kubernetes:** يعيد K3s تشغيل الـ pod المعطل بواسطة مسابير liveness الخاصة به، على أي من العقدتين.
  * **مدققات SafeKit:** أضف مدقق TCP على عنوان IP الافتراضي ومنفذ خدمة حرجة، أو مدققًا مخصصًا: وهو برنامج نصي يختبر التطبيق، مثلًا بطلب HTTP. عندما يكتشف مدققٌ عطلًا، يعيد SafeKit تشغيل الوحدة على العقدة نفسها أو ينقلها عند تجاوز الفشل إلى العقدة الأخرى.

## مقارنة: SafeKit مقابل حزمة K3s القياسية (MetalLB وLonghorn) {#safekit-k3s-ha-comparison}

**مقارنة: SafeKit مقابل الحزمة القياسية مفتوحة المصدر (MetalLB + Longhorn)**

الميزة | SafeKit (k3s.safe) | MetalLB + Longhorn (Kubernetes القياسي)  
---|---|---  
البنية | الكل في واحد: الشبكة والنسخ وتجاوز الفشل في حزمة واحدة. | حزمة تبنيها بنفسك: عدة حزم منفصلة (CNI، CSI، موازن الحمل).  
العتاد | HA حقيقي بعقدتين: تكرار كامل دون عقدة شاهدة ثالثة. | 3 عقد خادم مع etcd مدمج، أو عقدتا خادم مع مخزن بيانات خارجي يجب أن يكون هو نفسه عالي التوافر. يحتفظ Longhorn بثلاث نسخ متماثلة افتراضيًا.  
الشبكة (VIP) | أصلي: يدير نظام التشغيل IP الافتراضي، بشكل شفاف لـ K3s. | معقد: يجب تثبيت MetalLB مع إعداد L2 أو BGP، وتستهلك pods من نوع speaker وحدة CPU وذاكرة RAM على كل عقدة.  
التخزين | نسخ متزامن على مستوى البايت: نسخ المجلدات الحالية في الوقت الفعلي، على أقراص النظام القياسية، باستهلاك منخفض لوحدة CPU والشبكة. | مستوى الكتل: تخزين كتل موزع (Longhorn) مع pods للتخزين، يستهلك موارد أكثر.  
تجاوز الفشل | مستقل: يعمل SafeKit خارج بيئة تشغيل الحاويات. يراقب نظام التشغيل والعتاد مباشرة، فيعمل تجاوز الفشل حتى إذا توقفت طبقة التحكم في Kubernetes أو محرك الحاويات عن الاستجابة. | يعتمد على اكتشاف Kubernetes للعقد: تصبح العقدة المعطلة NotReady بعد دقيقة واحدة تقريبًا، وتُعاد تشغيل الـ pods التي تستخدم وحدة تخزين Longhorn على عقدة أخرى بعد 5 إلى 7 دقائق تقريبًا، مع إعداد Longhorn "Pod Deletion Policy When Node is Down" أو بحذف قسري يدوي.  
الإدارة | بسيطة: وحدة تحكم ويب واحدة، دون الحاجة إلى خبير Kubernetes. | متخصصة: تتطلب معرفة جيدة بـ YAML وHelm ووحدات التحكم في Kubernetes.  
  
**باختصار**، الحزمة القياسية (MetalLB + Longhorn) معيارية ومناسبة لخبراء Kubernetes، لكن تجاوز فشل الشبكة والتخزين يعتمد على اكتشاف Kubernetes للعقد. يعمل **SafeKit** كطبقة مستقلة خارج Kubernetes: يكتشف العقدة المعطلة بواسطة نبضاته الخاصة وينقل عنوان IP الافتراضي وMariaDB وتخزين NFS إلى العقدة الأخرى. الاسترداد تلقائي وتبقى البيانات متسقة، دون نصاب من 3 عقد ودون إعداد معقد.

لـ SafeKit حدود أيضًا: تضم المجموعة عقدتين فقط، وتُقدَّم وحدات التخزين الدائمة عبر NFS من العقدة الأساسية، لذا تصل الـ pods على العقدة الثانوية إليها عبر الشبكة.

Kubernetes علامة تجارية مسجلة لـ The Linux Foundation.

## متى لا يكون SafeKit الخيار المناسب لـ K3s {#safekit-ha-limitations}

  * **تحتاج إلى أكثر من عقدتين أو إلى مجموعة كبيرة:** استخدم K3s مع etcd مدمج على ثلاث عقد خادم، أو مع مخزن بيانات خارجي عالي التوافر، إلى جانب تخزين موزع مثل Longhorn.
  * **تحتاج الـ pods إلى تخزين سريع جدًا:** تُقدَّم وحدات التخزين الدائمة عبر NFS من العقدة الأساسية. وتصل الـ pods على العقدة الثانوية إليها عبر الشبكة. لقواعد البيانات كثيفة الإدخال/الإخراج (I/O)، فكّر في وحدة على مستوى التطبيق، مثل وحدة [PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/) أو [MySQL](/ar/solutions/mysql-high-availability-synchronous-replication-failover/) خارج Kubernetes.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم النسخ المتماثل غير المتزامن.
  * **وحدات التخزين كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s. ولأن وحدات التخزين الدائمة موجودة في ملف وحدة تخزين واحد، فلا تأثير لعدد الملفات في الـ pods.
  * **توزيعة Linux لديك ليست Ubuntu 24.04:** كُتب `k3sconfig.sh` لـ Ubuntu 24.04. على توزيعة أخرى، عدّل أسماء الحزم والمسارات في البرنامج النصي.

اطلع على جميع القيود في [دليل التثبيت السريع لـ Kubernetes K3s](/ar/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations).

## الأسئلة الشائعة: كيف يطبّق SafeKit مجموعة توافر عالٍ لـ Kubernetes K3s؟ {#safekit-mirror-k3s-cluster}

### كيف أحقق التوافر العالي لمجموعة Kubernetes K3s من عقدتين؟ {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

استخدم **وحدة mirror k3s.safe من SafeKit**. تنشر بيئة متكررة دون تخزين NFS خارجي، ودون قاعدة بيانات إعداد خارجية، ودون خبرة في Kubernetes.

### لماذا تستخدم K3s للحوسبة الطرفية وإنترنت الأشياء (IoT)؟ {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) هو محرك Kubernetes المفضل لـ **IoT والحوسبة الطرفية**. وهو توزيعة خفيفة ومعتمدة، مصممة للبيئات محدودة الموارد. تشغيله أبسط من Kubernetes القياسي، ويبقى متوافقًا معه بالكامل.

### ما الميزات الرئيسية لوحدة mirror k3s.safe؟ {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

توفر الوحدة k3s.safe حزمة HA كاملة لـ K3s:

  * **عقدتان نشطتان:** تعمل نسختان من K3s master/agent في الوقت نفسه وتستضيفان pods.
  * **نسخ قاعدة البيانات:** نسخ قاعدة بيانات إعداد MariaDB بين العقد في الوقت الفعلي.
  * **التخزين الدائم:** نسخ وحدات التخزين الدائمة عبر موفّر NFS ديناميكي مدمج (nfs-client).
  * **استمرارية الشبكة:** يتيح عنوان IP افتراضي للعملاء وصولًا شفافًا.
  * **الاستعادة التلقائية:** تجاوز الفشل والاسترجاع (failback) تلقائيًا.

### هل أحتاج إلى عقدة ثالثة للنصاب؟ {#k3s-no-third-node}

لا. يستخدم K3s قاعدة بيانات MariaDB مخزنًا للبيانات بدلًا من etcd المدمج، لذا لا يحتاج إلى نصاب etcd من 3 عقد. ينسخ SafeKit قاعدة بيانات MariaDB بين العقدتين ويعالج عزل الشبكة بواسطة مدقق split-brain الخاص به. يمكنك إضافة مدقق split-brain يرسل ping إلى عنصر موثوق في الشبكة، مثل جهاز توجيه (router).

### ماذا يحدث للـ pods الخاصة بالعقدة المعطلة؟ {#k3s-pods-after-failover}

يستمر خادم K3s على العقدة المتبقية في العمل، لأن مخزن بياناته ووحدات التخزين الدائمة موجودة بالفعل على هذه العقدة بعد تجاوز الفشل. ويعيد جدولة الـ pods الخاصة بالعقدة المعطلة. وعندما تصبح هذه العقدة أساسية، تزيل الوحدة العقدة الأخرى من المجموعة، حتى لا ينتظر Kubernetes انتهاء مهلة العقدة.

### ما فئة التخزين التي يجب أن تستخدمها تطبيقاتي؟ {#k3s-storage-class}

فئة التخزين `nfs-client`، التي ينشئها المخطط nfs-subdir-external-provisioner. أما وحدات التخزين المنشأة بفئة تخزين أخرى، مثل موفّر local-path في K3s، فتوجد على القرص المحلي لعقدة واحدة ولا تُنسخ.

### هل يوجد حل أبسط دون Kubernetes؟ {#k3s-simpler-without-kubernetes}

نعم. إذا لم تكن بحاجة إلى واجهة Kubernetes API أو مخططات Helm أو الجدولة التلقائية، فشغّل حاوياتك مباشرة باستخدام [Docker](/ar/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) أو [Podman](/ar/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) والوحدة العامة mirror.safe. تنشر وحدة واحدة لكل حاوية أو مجموعة حاويات، مع عنوان IP افتراضي ووحدات تخزين منسوخة خاصة بها. تعمل بعض الحاويات على الخادم 1 وبعضها الآخر على الخادم 2، لذا يكون الخادمان نشطين (نشط-نشط). تنتقل كل وحدة عند تجاوز الفشل إلى الخادم الآخر بشكل مستقل. لا توجد طبقة تحكم Kubernetes ولا مخزن بيانات ولا طبقة NFS لإدارتها. في المقابل، أنت من يختار الخادم الذي يشغّل كل حاوية: لا توجد جدولة أو توسعة تلقائية.

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: Kubernetes K3s (k3s.safe)](/ar/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [التوافر العالي لـ Docker](/ar/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [التوافر العالي لـ Podman](/ar/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي لـ KVM](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

{{%  insert-safekit-4-buttons-ar  %}}
