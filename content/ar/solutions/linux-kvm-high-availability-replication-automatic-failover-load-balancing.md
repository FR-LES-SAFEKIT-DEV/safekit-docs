---
title: "مجموعة تجاوز الفشل لـ Linux KVM بدون تخزين مشترك"
canonical: "https://safekit.eviden.com/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "التوافر العالي لـ KVM مع SafeKit: نسخ متماثل متزامن وتجاوز فشل تلقائي لأجهزة Linux KVM الافتراضية على خادمين، دون SAN أو Ceph أو DRBD."
category: "solutions"
lang: "ar"
topics: "ما يحميه SafeKit في نشر KVM, كيف تعمل الوحدة kvm.safe, ما يحدث أثناء تجاوز الفشل في KVM, التوافر العالي الأصلي لـ KVM وSafeKit, مقارنة حلول التوافر العالي للأجهزة الافتراضية في السوق, متى لا يكون SafeKit الخيار المناسب لـ KVM, الأسئلة الشائعة حول التوافر العالي لـ KVM, صفحات ذات صلة"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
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
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# مجموعة تجاوز الفشل لـ Linux KVM بدون تخزين مشترك {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

التوفر العالي لـ KVM دون SAN: ينسخ SafeKit أجهزة Linux الافتراضية في الوقت الفعلي بين خادمين ويعيد تشغيلها تلقائيًا عند حدوث عطل.

</div>

![التوافر العالي للآلات الافتراضية مع SafeKit: نسخ الآلات الافتراضية بين مضيفي hypervisor وإعادة تشغيلها على المضيف الثاني بعد حدوث عطل](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![مجموعة التوافر العالي لـ KVM من SafeKit: نسخ متماثل للأجهزة الافتراضية في الوقت الفعلي وتجاوز فشل تلقائي](/images/ar/safekit-kvm-repli-720-720.svg "w:512")

## ما يحميه SafeKit في نشر KVM {#safekit-kvm-ha-cluster}

يُثبَّت KVM وlibvirt على خادمَي Linux كليهما. ينسخ SafeKit مجلد كل جهاز افتراضي (VM)، ويحتوي هذا المجلد على:

  * **الأقراص الافتراضية** للجهاز الافتراضي (ملفات صور `.qcow2` أو raw)،
  * اختياريًا، **بيانات تعريف اللقطات** (snapshots) الخاصة بـ libvirt للجهاز الافتراضي (`/var/lib/libvirt/qemu/snapshot/<VM>`).

لا يُنسخ تعريف الجهاز الافتراضي (ملف XML الخاص بـ libvirt). تُعرِّف الجهاز الافتراضي على الخادمين باستخدام `virsh define`، انطلاقًا من ملف XML نفسه. عندما تغيّر تكوين الجهاز الافتراضي على أحد الخادمين، طبّقه مرة أخرى على الخادم الآخر.

النسخ المتماثل متزامن ويتم على مستوى البايت. لا تُؤكَّد عملية الكتابة على القرص الافتراضي إلا بعد تسجيلها على الخادمين، لذلك لا تُفقد أي بيانات كتبها الجهاز الافتراضي (RPO = 0).

يحتفظ الجهاز الافتراضي بعنوان IP الخاص به. بعد تجاوز الفشل، يُعاد تشغيله على الخادم الآخر بعنوان IP نفسه: لا تحتاج إلى تكوين عنوان IP افتراضي. يجب أن يكون الخادمان على شبكة LAN أو VLAN نفسها.

يعمل كل جهاز افتراضي في وحدة SafeKit خاصة به (حتى 32 جهازًا افتراضيًا). تختار الخادم الأساسي لكل جهاز افتراضي، لذا يمكن للخادمين كليهما تشغيل أجهزة افتراضية (نشط-نشط).

<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ دليل التثبيت السريع: KVM (kvm.safe) ></a>

## كيف تعمل الوحدة kvm.safe {#kvm-safe-module}

الوحدة **kvm.safe** هي تكوين SafeKit جاهز للاستخدام مع KVM على Linux. تضبط قيمتين في وحدة تحكم الويب الخاصة بـ SafeKit، هما `VM_PATH` و`VM_NAME`:

| الإعداد | القيمة في kvm.safe |
|---|---|
| `VM_PATH` | `/var/lib/libvirt/images` افتراضيًا: جذر المجلدات المنسوخة. |
| `VM_NAME` | `vm1` افتراضيًا: اسم الجهاز الافتراضي في libvirt. ينسخ SafeKit المجلد `VM_PATH/VM_NAME`. |
| البدء | يشغّل `start_prim` الأمر `virsh start` ويتحقق من وصول الجهاز الافتراضي إلى الحالة `running`. إذا لم يصل إليها، يسجّل SafeKit الخطأ ويوقف الوحدة. |
| الإيقاف | يشغّل `stop_prim` الأمر `virsh shutdown`: يُوقَف نظام التشغيل الضيف بشكل سليم. ويشغّل الإيقاف القسري الأمر `virsh destroy --graceful`. |
| مدقق الجهاز الافتراضي | يقرأ مدقق مخصص (`vmcheck`) حالة الجهاز الافتراضي باستخدام `virsh domstate` كل 5 ثوانٍ. إذا لم يكن الجهاز الافتراضي قيد التشغيل، يعيد SafeKit تشغيله على الخادم نفسه. بعد 3 عمليات إعادة تشغيل خلال 24 ساعة، يُنقل الجهاز الافتراضي عند تجاوز الفشل إلى الخادم الآخر. مع الإجراء `stopstart`، يُنقل فورًا. |
| البدء عند الإقلاع | عطّل البدء التلقائي للجهاز الافتراضي في libvirt على الخادمين (`virsh autostart <VM> --disable`): فـ SafeKit هو الذي يبدأ الجهاز الافتراضي. |
| اللقطات | لنسخ لقطات libvirt الخاصة بالجهاز الافتراضي، فعّل المجلد المنسوخ الثاني في الوحدة (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

قبل تكوين الوحدة، ضع كل جهاز افتراضي في مجلد خاص به: على سبيل المثال، انقل `vm1.qcow2` إلى `/var/lib/libvirt/images/vm1/` وغيّر مسار القرص باستخدام `virsh edit`. اضبط ذاكرة التخزين المؤقت للقرص على `none` (`cache='none'`) لضمان سلامة البيانات بعد الانهيار.

البرنامجان النصيان `start_prim` و`stop_prim` عامّان ويصلحان لأي جهاز افتراضي KVM. لا تحتاج إلى كتابة برامج نصية. إذا كنت بحاجة إلى تسلسل محدد، يمكنك تخصيصهما من وحدة تحكم الويب.

### حماية التطبيقات التي تعمل في الجهاز الافتراضي {#kvm-applications-in-the-vm}

مع التوافر العالي على مستوى الجهاز الافتراضي، يعيد SafeKit تشغيل الجهاز الافتراضي بالكامل: نظام التشغيل والتطبيقات وبياناتها. لا تحتاج إلى معرفة التطبيقات.

يكتشف مدقق الجهاز الافتراضي توقف الجهاز الافتراضي أو انهياره. لكنه لا يرى تطبيقًا يتعطل داخل جهاز افتراضي قيد التشغيل. لاكتشاف ذلك:

  * **مدقق TCP:** أضف مدقق TCP على عنوان IP الخاص بالجهاز الافتراضي ومنفذ التطبيق.
  * **مدقق مخصص:** أضف برنامجًا نصيًا يختبر التطبيق، مثلًا باستعلام SQL أو طلب HTTP.

عندما يكتشف مدققٌ عطلًا، يعيد SafeKit تشغيل الجهاز الافتراضي على الخادم نفسه أو ينقله عند تجاوز الفشل إلى الخادم الآخر.

## ما يحدث أثناء تجاوز الفشل في KVM {#safekit-kvm-ha-how-it-works}

  1. **التشغيل العادي:** يعمل الجهاز الافتراضي على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة على أقراصه الافتراضية إلى الخادم الثانوي في الوقت الفعلي.
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا توقف الجهاز الافتراضي أو انهار، يعيد SafeKit أولًا تشغيله على الخادم نفسه.
  3. **تجاوز الفشل:** يبدأ الخادم الثانوي الجهاز الافتراضي باستخدام `virsh start`، انطلاقًا من نسخته المحدَّثة من الأقراص الافتراضية.
  4. **الاستعادة:** يُقلع نظام التشغيل الضيف كما بعد انقطاع التيار الكهربائي. وتنفّذ أنظمة الملفات وقواعد البيانات داخل الجهاز الافتراضي الاستعادة المعتادة بعد الانهيار (crash recovery). ولأن كل عملية كتابة نُسخت بشكل متزامن، لا تُفقد أي بيانات مُثبَّتة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. ويستمر الجهاز الافتراضي في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن إقلاع الجهاز الافتراضي.

باستخدام وحدة تحكم الويب، يمكنك أيضًا نقل جهاز افتراضي إلى الخادم الآخر لإجراء صيانة مخطط لها. يوقف SafeKit الجهاز الافتراضي بشكل سليم ويبدأه على الخادم الآخر. هذا ليس ترحيلًا مباشرًا (live migration): إذ يُعاد تشغيل الجهاز الافتراضي.

## التوافر العالي الأصلي لـ KVM وSafeKit {#safekit-kvm-ha-comparison}

يوفر Linux عدة حزم برمجية للتوافر العالي لـ KVM. وهي الخيار الصحيح للمجموعات الكبيرة التي تضم العديد من المضيفين وتستخدم الترحيل المباشر. أما **SafeKit** فهو أبسط عندما تريد مجموعة KVM من خادمين دون تخزين مشترك ودون تخزين موزّع ودون جهاز نصاب (quorum device).

الحل | تجاوز الفشل التلقائي | الحد الأدنى من البنية التحتية | ملاحظات  
---|---|---|---  
Pacemaker + DRBD | نعم | خادمان + العزل (STONITH)، وغالبًا جهاز نصاب | عدة مكونات يجب تكوينها: Corosync وPacemaker وDRBD ومورد libvirt  
Proxmox VE HA + Ceph | نعم | 3 خوادم | تخزين موزّع (Ceph)  
Proxmox VE HA + نسخ متماثل ZFS | نعم | 3 خوادم (أو خادمان + QDevice خارجي) | نسخ متماثل غير متزامن، كل دقيقة أو أكثر: قد تُفقد البيانات المكتوبة منذ آخر عملية نسخ  
SafeKit | نعم | خادمان | نسخ متماثل متزامن للملفات وتجاوز فشل للأجهزة الافتراضية في منتج واحد؛ دون جهاز نصاب

{{%  insert-safekit-comparison-vm-ha-ar  %}}

## متى لا يكون SafeKit الخيار المناسب لـ KVM {#safekit-ha-limitations}

  * **تحتاج إلى أكثر من مضيفَين أو إلى الترحيل المباشر بين عدة مضيفين:** استخدم مجموعة KVM ذات تخزين مشترك أو موزّع، مثل Proxmox VE مع Ceph.
  * **لا يمكن للتطبيق تحمّل إعادة تشغيل الجهاز الافتراضي:** يعيد تجاوز الفشل في SafeKit تشغيل الجهاز الافتراضي. للحصول على تجاوز فشل أقصر، احمِ التطبيق نفسه بوحدة على مستوى التطبيق، مثل وحدة [PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/) أو [MySQL](/ar/solutions/mysql-high-availability-synchronous-replication-failover/).
  * **الأقراص الافتراضية ليست ملفات:** ينسخ SafeKit مجلدات من الملفات. يجب أولًا تحويل أقراص الأجهزة الافتراضية المخزنة على وحدات تخزين منطقية LVM أو Ceph RBD أو وحدات LUN عبر iSCSI إلى ملفات صور.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم النسخ المتماثل غير المتزامن.
  * **الأجهزة الافتراضية كبيرة جدًا:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s.

اطلع على جميع القيود في [دليل التثبيت السريع لـ KVM](/ar/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## الأسئلة الشائعة حول التوافر العالي لـ KVM {#kvm-ha-faq}

### هل أحتاج إلى تخزين مشترك أو Ceph أو DRBD؟ {#kvm-no-shared-storage}

لا. ينسخ SafeKit ملفات الجهاز الافتراضي بين الأقراص المحلية للخادمين. لا توجد شبكة SAN ولا تخزين موزّع ولا طبقة نسخ متماثل منفصلة تحتاج إلى إدارتها.

### هل يمكن للخادمين تشغيل أجهزة افتراضية في الوقت نفسه؟ {#kvm-active-active}

نعم. انشر وحدة kvm.safe واحدة لكل جهاز افتراضي واختر الخادم الأساسي له. على سبيل المثال، يعمل الجهاز الافتراضي 1 على الخادم 1 والجهاز الافتراضي 2 على الخادم 2. يُنسخ كل جهاز افتراضي إلى الخادم الآخر ويُنقل عند تجاوز الفشل بشكل مستقل.

### هل يحتفظ الجهاز الافتراضي بعنوان IP الخاص به بعد تجاوز الفشل؟ {#kvm-ip-address}

نعم. يُعاد تشغيل الجهاز الافتراضي على الخادم الآخر بعنوان IP نفسه. يجب أن يكون الخادمان على شبكة LAN أو VLAN نفسها.

### ما أنظمة التشغيل الضيفة المدعومة؟ {#kvm-guest-os}

لا يعتمد SafeKit على نظام التشغيل الضيف. فهو ينسخ الأقراص الافتراضية ويبدأ الجهاز الافتراضي باستخدام libvirt، لذا تُحمى الأجهزة الافتراضية التي تعمل بنظام Linux أو Windows بالطريقة نفسها.

### هل يمكنني حماية التطبيق داخل الجهاز الافتراضي؟ {#kvm-application-protection}

نعم. راجع [حماية التطبيقات التي تعمل في الجهاز الافتراضي](#kvm-applications-in-the-vm).

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: KVM (kvm.safe)](/ar/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [التوافر العالي لـ Hyper-V](/ar/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي على مستوى الجهاز الافتراضي أم على مستوى التطبيق: أيهما تختار؟](/ar/best-practises/vm-ha-vs-application-ha/)
  * [التوافر العالي لـ SQL Server](/ar/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ Oracle](/ar/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [التوافر العالي لـ PostgreSQL](/ar/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

{{%  insert-safekit-4-buttons-ar  %}}