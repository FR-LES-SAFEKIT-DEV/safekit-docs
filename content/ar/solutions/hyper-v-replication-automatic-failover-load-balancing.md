---
title: "مجموعة تجاوز الفشل لـ Hyper-V بدون تخزين مشترك"
canonical: "https://safekit.eviden.com/ar/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "التوافر العالي لـ Hyper-V مع SafeKit: نسخ متماثل متزامن وتجاوز فشل تلقائي للأجهزة الافتراضية على خادمين، دون SAN أو شاهد أو Active Directory."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit في نشر Hyper-V, كيف تعمل الوحدة hyperv.safe, ما يحدث أثناء تجاوز الفشل في Hyper-V, التوافر العالي الأصلي لـ Hyper-V وSafeKit, مقارنة حلول التوافر العالي للأجهزة الافتراضية في السوق, متى لا يكون SafeKit الخيار المناسب لـ Hyper-V, الأسئلة الشائعة حول التوافر العالي لـ Hyper-V, صفحات ذات صلة"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 27 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "التوافر العالي للآلات الافتراضية مع SafeKit: نسخ الآلات الافتراضية بين مضيفي hypervisor وإعادة تشغيلها على المضيف الثاني بعد حدوث عطل"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# مجموعة تجاوز الفشل لـ Hyper-V بدون تخزين مشترك {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

التوفر العالي لـ Hyper-V دون SAN: ينسخ SafeKit الأجهزة الافتراضية في الوقت الفعلي بين خادمين ويعيد تشغيلها تلقائيًا عند حدوث عطل.

</div>

![التوافر العالي للآلات الافتراضية مع SafeKit: نسخ الآلات الافتراضية بين مضيفي hypervisor وإعادة تشغيلها على المضيف الثاني بعد حدوث عطل](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![مجموعة التوافر العالي لـ Hyper-V من SafeKit: نسخ متماثل للأجهزة الافتراضية في الوقت الفعلي وتجاوز فشل تلقائي](/images/ar/safekit-vm-repli-720-720.svg "w:512")

## ما يحميه SafeKit في نشر Hyper-V {#safekit-hyperv-ha-cluster}

يُثبَّت دور Hyper-V على خادمَي Windows كليهما. ينسخ SafeKit مجلد كل جهاز افتراضي (VM). ويجب أن يحتوي هذا المجلد على **جميع ملفات الجهاز الافتراضي**:

  * **تكوين الجهاز الافتراضي** (`.vmcx`، `.vmrs`)،
  * **الأقراص الثابتة الافتراضية** (`.vhdx`)،
  * **نقاط التحقق الإنتاجية** (production checkpoints) للجهاز الافتراضي.

يُنشأ الجهاز الافتراضي على خادم واحد فقط. أما على الخادم الآخر، فتنشئ مجلده الفارغ فقط. عند تجاوز الفشل، يسجّل SafeKit الجهاز الافتراضي في Hyper-V على الخادم الآخر انطلاقًا من التكوين المنسوخ، ثم يبدأه.

النسخ المتماثل متزامن ويتم على مستوى البايت، مع أذونات NTFS الخاصة بالملفات. لا تُؤكَّد عملية الكتابة على القرص الافتراضي إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي بيانات كتبها الجهاز الافتراضي (RPO = 0).

يحتفظ الجهاز الافتراضي بعنوان IP الخاص به. بعد تجاوز الفشل، يُعاد تشغيله على الخادم الآخر بعنوان IP نفسه: لا تحتاج إلى تكوين عنوان IP افتراضي. يجب أن يكون الخادمان على شبكة LAN أو VLAN نفسها، مع أسماء المحوّلات الظاهرية (virtual switches) نفسها.

يعمل كل جهاز افتراضي في وحدة SafeKit خاصة به (حتى 32 جهازًا افتراضيًا). تختار الخادم الأساسي لكل جهاز افتراضي، لذا يمكن للخادمين كليهما تشغيل أجهزة افتراضية (نشط-نشط).

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ دليل التثبيت السريع: Hyper-V (hyperv.safe) ></a>

## كيف تعمل الوحدة hyperv.safe {#hyperv-safe-module}

الوحدة **hyperv.safe** هي تكوين SafeKit جاهز للاستخدام مع Hyper-V على Windows. تضبط بعض القيم في وحدة تحكم الويب الخاصة بـ SafeKit:

| الإعداد | القيمة في hyperv.safe |
|---|---|
| `VM_PATH` | جذر المجلدات المنسوخة، مثل `D:\Repli-Hyper-V`. |
| `VM_NAME` | اسم الجهاز الافتراضي في Hyper-V، مثل `VM1`. ينسخ SafeKit المجلد `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` و`FORCE_STOP` | `stop` افتراضيًا: يُوقَف نظام التشغيل الضيف. يحفظ `save` حالة الجهاز الافتراضي، ويُطفئه `off`. |
| البدء | يبدأ `start_prim` خدمة إدارة Hyper-V، ويسجّل الجهاز الافتراضي إذا لم يكن معروفًا بعد على هذا الخادم، ثم يبدأه. إذا فشل البدء العادي، يزيل الحالة المحفوظة ويبدأ الجهاز الافتراضي مرة أخرى. |
| البدء عند الإقلاع | يضبط SafeKit الخيار **Automatic Start Action** للجهاز الافتراضي على **Nothing**: فـ SafeKit هو الذي يبدأ الجهاز الافتراضي، وليس مضيف Hyper-V. |
| مدقق الجهاز الافتراضي | يستخدم مدقق مخصص (`vmcheck.ps1`) خدمة **Hyper-V Heartbeat Service** في الجهاز الافتراضي. إذا توقف الجهاز الافتراضي عن الاستجابة (متجمّد أو منهار أو متوقف)، يعيد SafeKit تشغيله على الخادم نفسه. بعد 3 عمليات إعادة تشغيل خلال 24 ساعة، يُنقل الجهاز الافتراضي عند تجاوز الفشل إلى الخادم الآخر. مع الإجراء `stopstart`، يُنقل فورًا. ينتظر المدقق 50 ثانية حتى يُقلع الجهاز الافتراضي (`-InitialGrace 10`، بخطوات مدتها 5 ثوانٍ). |
| جهاز افتراضي موجود | إذا كانت ملفات جهاز افتراضي موزعة على عدة مجلدات، فصدّر الجهاز الافتراضي إلى مجلد واحد ثم استورده مرة أخرى. يتولى البرنامج النصي `preparevm.ps1` في الوحدة ذلك نيابةً عنك. |

يجب أن يكون المجلد المنسوخ على وحدة تخزين **NTFS**: لا يُدعم ReFS. استخدم **نقاط التحقق الإنتاجية** فقط: لا تُدعم نقاط التحقق القياسية.

البرامج النصية للوحدة عامة وتصلح لأي جهاز افتراضي Hyper-V. لا تحتاج إلى كتابة برامج نصية. إذا كنت بحاجة إلى تسلسل محدد، يمكنك تخصيصها من وحدة تحكم الويب.

### حماية التطبيقات التي تعمل في الجهاز الافتراضي {#hyperv-applications-in-the-vm}

مع التوافر العالي على مستوى الجهاز الافتراضي، يعيد SafeKit تشغيل الجهاز الافتراضي بالكامل: نظام التشغيل والتطبيقات وبياناتها. لا تحتاج إلى معرفة التطبيقات.

يكتشف مدقق الجهاز الافتراضي توقف الجهاز الافتراضي أو انهياره أو تجمّده. لكنه لا يرى تطبيقًا يتعطل داخل جهاز افتراضي قيد التشغيل. لاكتشاف ذلك:

  * **مدقق TCP:** أضف مدقق TCP على عنوان IP الخاص بالجهاز الافتراضي ومنفذ التطبيق.
  * **مدقق مخصص:** أضف برنامجًا نصيًا يختبر التطبيق، مثلًا باستعلام SQL أو طلب HTTP.

عندما يكتشف مدققٌ عطلًا، يعيد SafeKit تشغيل الجهاز الافتراضي على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

## ما يحدث أثناء تجاوز الفشل في Hyper-V {#safekit-hyperv-ha-how-it-works}

  1. **التشغيل العادي:** يعمل الجهاز الافتراضي على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة في ملفات الجهاز الافتراضي إلى الخادم الثانوي في الوقت الفعلي.
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا توقف الجهاز الافتراضي عن الاستجابة لنبضات heartbeat الخاصة بـ Hyper-V، يعيد SafeKit أولًا تشغيله على الخادم نفسه.
  3. **تجاوز الفشل:** يسجّل الخادم الثانوي الجهاز الافتراضي في Hyper-V عند الحاجة، ويبدأه انطلاقًا من نسخته المحدَّثة من ملفات الجهاز الافتراضي.
  4. **الاستعادة:** يُقلع نظام التشغيل الضيف كما بعد انقطاع التيار الكهربائي. وتنفّذ أنظمة الملفات وقواعد البيانات داخل الجهاز الافتراضي الاستعادة المعتادة بعد الانهيار (crash recovery). ولأن كل عملية كتابة نُسخت بشكل متزامن، لا تُفقد أي بيانات مُثبَّتة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر الجهاز الافتراضي في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن إقلاع الجهاز الافتراضي.

باستخدام وحدة تحكم الويب، يمكنك أيضًا نقل جهاز افتراضي إلى الخادم الآخر لإجراء صيانة مخطط لها. يوقف SafeKit الجهاز الافتراضي بشكل سليم ويبدأه على الخادم الآخر. هذا ليس ترحيلًا مباشرًا (live migration): إذ يُعاد تشغيل الجهاز الافتراضي.

## التوافر العالي الأصلي لـ Hyper-V وSafeKit {#safekit-hyperv-ha-comparison}

يوفر Windows Server خيارات أصلية للتوافر العالي لـ Hyper-V. وهي الخيار الصحيح للمجموعات الكبيرة التي تضم العديد من المضيفين وتستخدم الترحيل المباشر. أما **SafeKit** فهو أبسط عندما تريد مجموعة Hyper-V من خادمين دون تخزين مشترك ودون شاهد نصاب ودون Active Directory.

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering على SAN | نعم | خادمان + تخزين مشترك + شاهد النصاب | يلزم Active Directory عادةً (المجموعات القائمة على مجموعة عمل (workgroup) مدعومة لـ Hyper-V منذ Windows Server 2025)  
Hyper-V + Storage Spaces Direct | نعم | خادمان + شاهد النصاب | إصدار Windows Server Datacenter  
Hyper-V Replica | لا: تجاوز فشل يدوي | خادمان | نسخ متماثل غير متزامن، كل 30 ثانية أو 5 أو 15 دقيقة: قد تُفقد البيانات الحديثة  
SafeKit | نعم | خادمان | نسخ متماثل متزامن للملفات وتجاوز فشل للأجهزة الافتراضية في منتج واحد؛ دون شاهد ودون Active Directory؛ Hyper-V على Windows Server أو Windows 11

{{%  insert-safekit-comparison-vm-ha-ar  %}}

## متى لا يكون SafeKit الخيار المناسب لـ Hyper-V {#safekit-ha-limitations}

  * **تحتاج إلى أكثر من مضيفَين أو إلى الترحيل المباشر بين عدة مضيفين:** استخدم Windows Server Failover Clustering مع تخزين مشترك أو Storage Spaces Direct.
  * **لا يمكن للتطبيق تحمّل إعادة تشغيل الجهاز الافتراضي:** يعيد تجاوز الفشل في SafeKit تشغيل الجهاز الافتراضي. للحصول على تجاوز فشل أقصر، احمِ التطبيق نفسه بوحدة على مستوى التطبيق، مثل وحدة [SQL Server](/ar/solutions/sql-server-high-availability-synchronous-replication-failover/).
  * **ملفات الجهاز الافتراضي على ReFS أو تستخدم نقاط تحقق قياسية:** انقلها إلى وحدة تخزين NTFS واستخدم نقاط التحقق الإنتاجية.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم النسخ المتماثل غير المتزامن، مثل Hyper-V Replica.
  * **الأجهزة الافتراضية كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s.

اطلع على جميع القيود في [دليل التثبيت السريع لـ Hyper-V](/ar/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ Hyper-V {#hyperv-ha-faq}

### هل أحتاج إلى Active Directory أو SAN أو شاهد نصاب؟ {#hyperv-no-ad-san-witness}

لا. لا يستخدم SafeKit Windows Server Failover Clustering. يمكن أن يكون الخادمان في مجموعة عمل (workgroup)، مع أقراص محلية فقط. ويحل مدقق split-brain محل شاهد النصاب.

### هل يمكن للخادمين تشغيل أجهزة افتراضية في الوقت نفسه؟ {#hyperv-active-active}

نعم. انشر وحدة hyperv.safe واحدة لكل جهاز افتراضي واختر الخادم الأساسي له. على سبيل المثال، يعمل الجهاز الافتراضي 1 على الخادم 1 والجهاز الافتراضي 2 على الخادم 2. يُنسخ كل جهاز افتراضي إلى الخادم الآخر ويُنقل عند تجاوز الفشل بشكل مستقل.

### هل يحتفظ الجهاز الافتراضي بعنوان IP الخاص به بعد تجاوز الفشل؟ {#hyperv-ip-address}

نعم. يُعاد تشغيل الجهاز الافتراضي على الخادم الآخر بعنوان IP نفسه. يجب أن يكون الخادمان على شبكة LAN أو VLAN نفسها، ويجب أن تحمل المحوّلات الظاهرية التي يستخدمها الجهاز الافتراضي الأسماء نفسها على الخادمين.

### ماذا يراقب مدقق الجهاز الافتراضي؟ {#hyperv-heartbeat-checker}

يستخدم Hyper-V Heartbeat Service، وهي خدمة تكامل تعمل داخل الجهاز الافتراضي. إذا لم يستجب الجهاز الافتراضي لنبضات heartbeat، يعيد SafeKit تشغيله. لإجراء الصيانة، علّق المدقق قبل إيقاف الجهاز الافتراضي أو استعادة نقطة تحقق.

### ما أنظمة التشغيل الضيفة المدعومة؟ {#hyperv-guest-os}

لا يعتمد SafeKit على نظام التشغيل الضيف. فهو ينسخ ملفات الجهاز الافتراضي ويبدأ الجهاز الافتراضي باستخدام Hyper-V، لذا تُحمى الأجهزة الافتراضية التي تعمل بنظام Windows أو Linux بالطريقة نفسها. يستخدم مدقق الجهاز الافتراضي Hyper-V Heartbeat Service: أبقِ خدمات تكامل Hyper-V مفعّلة في الجهاز الافتراضي. فهي مدمجة في Windows وفي نوى Linux الحديثة.

### هل يمكنني حماية التطبيق داخل الجهاز الافتراضي؟ {#hyperv-application-protection}

نعم. راجع [حماية التطبيقات التي تعمل في الجهاز الافتراضي](#hyperv-applications-in-the-vm).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: Hyper-V (hyperv.safe)](/ar/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [التوافر العالي لـ KVM](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي على مستوى الجهاز الافتراضي أم على مستوى التطبيق: أيهما تختار؟](/ar/best-practises/vm-ha-vs-application-ha/)
  * [التوافر العالي لـ SQL Server](/ar/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ Oracle](/ar/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

Microsoft وWindows Server وHyper-V علامات تجارية لمجموعة شركات Microsoft.

{{%  insert-safekit-4-buttons-ar  %}}