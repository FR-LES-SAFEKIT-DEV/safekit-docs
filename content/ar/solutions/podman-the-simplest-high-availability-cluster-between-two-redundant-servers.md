---
title: "التوافر العالي لـ Podman دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "التوافر العالي لـ Podman مع SafeKit: بديل بسيط لـ Kubernetes مع نسخ متزامن وتجاوز الفشل وتشغيل نشط-نشط على خادمين."
category: "solutions"
lang: "ar"
topics: "كيف تعمل مجموعة mirror من SafeKit دون SAN مع Podman, ما يحميه SafeKit في نشر Podman, كيفية تكوين الوحدة mirror.safe لـ Podman, كيف تعمل مجموعة mirror من SafeKit لـ Podman؟, مقارنة: SafeKit مقابل منسقي الحاويات (Kubernetes/Docker Swarm/Nomad), مقارنة: مجموعة SafeKit دون SAN مقابل HA التقليدي لـ Podman, مقارنة: SafeKit مقابل HA مفتوح المصدر في Linux (Pacemaker/Corosync/DRBD), متى لا يكون SafeKit الخيار المناسب لـ Podman, الأسئلة الشائعة: كيف يطبّق SafeKit التوافر العالي لـ Podman؟, صفحات ذات صلة"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, what-safekit-protects-podman, podman-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-podman-ha, related-pages"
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
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# التوافر العالي لـ Podman دون فقدان البيانات {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

التوافر العالي لـ Podman مع SafeKit: بديل بسيط لـ Kubernetes مع نسخ متزامن وتجاوز الفشل وتشغيل نشط-نشط على خادمين.

</div>

![التوافر العالي للحاويات مع SafeKit: نسخ الحاويات في الوقت الحقيقي بين خادمين مع التبديل التلقائي](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![مجموعة SafeKit Podman نشط-نشط: الحاوية 1 أساسية على الخادم 1 والحاوية 2 على الخادم 2، وتُنسخ كل منهما في الوقت الفعلي إلى الخادم الآخر](/images/ar/safekit-podman-active-active-720-720.svg "w:512")

**التوافر العالي لحاويات Podman مع بنية SafeKit دون SAN.**

يمكنك تشغيل عدة حاويات في المجموعة نفسها المكوّنة من عقدتين. انشر الوحدة **mirror.safe** عدة مرات بأسماء مختلفة، وحدة لكل حاوية أو مجموعة حاويات. لكل وحدة عنوان IP افتراضي خاص بها ومجلدات منسوخة خاصة بها ونصوص إعادة تشغيل خاصة بها.

تنسخ كل وحدة بيانات حاويتها في الوقت الفعلي وتنفّذ تجاوز الفشل (failover) بشكل مستقل. يمكن تشغيل الحاوية 1 على الخادم 1 بينما تعمل الحاوية 2 على الخادم 2: الخادمان نشطان ويتقاسمان الحمل. هذه **مجموعة نشط-نشط**. إذا تعطل أحد الخادمين، يشغّل الخادم الآخر جميع الحاويات.

باستخدام وحدة تحكم الويب في SafeKit، يمكنك نقل كل وحدة من خادم إلى آخر لموازنة الحمل. حدّد سعة كل خادم بحيث يستطيع تشغيل جميع الحاويات بمفرده بعد تجاوز الفشل. يمكن للمجموعة تشغيل ما يصل إلى 32 وحدة mirror.

هذا بديل بسيط لـ **Kubernetes** للمواقع التي تضم خادمين. وله حدود واضحة: توزيع الحمل ثابت (أنت من يحدد الخادم الذي يشغّل كل حاوية)، والمجموعة تضم عقدتين فقط، ولا توجد جدولة أو توسعة تلقائية للحاويات. في المقابل، يكون نشره وتشغيله أبسط بكثير: لا توجد طبقة تحكم (control plane)، ولا نصاب etcd من 3 عقد، ولا Ingress أو طبقة تخزين موزعة يجب إدارتها. إذا كنت تحتاج إلى Kubernetes على خادمين، فراجع [التوافر العالي لـ Kubernetes K3s بعقدتين فقط](</ar/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## كيف تعمل مجموعة mirror من SafeKit دون SAN مع Podman {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit حل بسيط للتوافر العالي للحاويات. وهو مصمم للمؤسسات التي ترى أن **Kubernetes** ثقيل جدًا أو معقد جدًا لأحمال العمل المحلية أو الطرفية.

يوفر **SafeKit** **مجموعة توافر عالٍ من عقدتين لـ Podman** على Linux، في برنامج واحد. وهو يحل محل حزمة HA المعقدة في Linux التي يجب عليك بناؤها بنفسك: **Corosync** لعضوية العقد، و**Pacemaker** لإدارة الموارد، و**DRBD** للنسخ على مستوى الكتل.

يستخدم SafeKit النسخ المتزامن في الوقت الفعلي و**عنوان IP افتراضيًا يتم تحويله تلقائيًا**. والنتيجة **مجموعة دون SAN**: لا حاجة إلى تخزين مشترك مكلف. يعيد العملاء الاتصال بشفافية، ويكون تجاوز الفشل سريعًا وتلقائيًا، و**لا تُفقد أي بيانات (RPO=0)**.

  * ✅ **بديل لـ Kubernetes:** توافر عالٍ للحاويات دون شبكات Kubernetes (Ingress، موازنات الحمل) ودون التنسيق.
  * ✅ **بنية بسيطة:** برنامج واحد يحل محل Corosync وPacemaker وDRBD.
  * ✅ **لا تخزين مشترك:** بنية دون SAN مع أقراص محلية ونسخ على مستوى البايت.
  * ✅ **تجاوز فشل تلقائي لعنوان IP الافتراضي (VIP):** يعيد العملاء الاتصال بشفافية بعد تجاوز الفشل.
  * ✅ **النسخ المتزامن:** لا فقدان للبيانات (RPO=0) بين العقدتين.
  * ✅ **تجاوز الفشل والاسترجاع (failback) تلقائيًا:** يُعاد تشغيل التطبيق بسرعة على العقدة الأخرى، دون نصوص برمجية يدوية.



<a class="btn-quick-install" href="/ar/quick-install/safekit-quick-installation-guide-with-podman/">⚡ دليل التثبيت السريع لـ HA مع Podman ></a>

## ما يحميه SafeKit في نشر Podman {#what-safekit-protects-podman}

يُثبَّت Podman على الخادمين كليهما. لا يستخدم Podman خدمة خلفية (daemon): تعمل كل حاوية كعملية عادية، لذلك لا توجد خدمة محرك يجب نقلها عند تجاوز الفشل. ينسخ SafeKit فقط **البيانات الدائمة** لحاوياتك:

  * **أحجام Podman** (volumes)، في `/var/lib/containers/storage/volumes/<volume>/_data` للحاويات التي يشغّلها المستخدم root،
  * **مجلدات المضيف** المُركَّبة في الحاويات (bind mounts)،
  * اختياريًا، **ملفات Quadlet** أو ملف Compose أو ملفات التكوين، إذا كنت تحفظها في مجلد منسوخ.

لا تنسخ مخزن الحاويات بالكامل (`/var/lib/containers/storage`): فهو يحتوي على الصور وحالة كل خادم.

لا تُنسخ **صور** الحاويات. اسحبها على الخادمين، أو من السجل (registry) نفسه، بالوسوم (tags) نفسها. أنشئ الحاويات على الخادمين دون تشغيلها، مثلًا باستخدام `podman create`.

يتصل العملاء بالتطبيق عبر **عنوان IP الافتراضي**. بعد تجاوز الفشل، يعيدون الاتصال بالعنوان نفسه على الخادم الآخر.

## كيفية تكوين الوحدة mirror.safe لـ Podman {#podman-mirror-safe-configuration}

يستخدم Podman الوحدة العامة **mirror.safe** المرفقة مع SafeKit. تضبط بعض القيم في وحدة تحكم الويب الخاصة بـ SafeKit:

| الإعداد | القيمة لـ Podman |
|---|---|
| عنوان IP الافتراضي | العنوان الذي يستخدمه العملاء. انشر (publish) منافذ الحاويات على جميع عناوين المضيف (الإعداد الافتراضي `-p 8080:80`)، لكي تستجيب الحاوية على عنوان IP الافتراضي. |
| المجلدات المنسوخة | مجلدات `_data` الخاصة بأحجام Podman (يعطي الأمر `podman volume inspect <volume>` المسار) ومجلدات المضيف المُركَّبة (bind mounts). |
| البرنامج النصي `start_prim` | يبدأ الحاويات، مثلًا `podman start <container>` أو `podman pod start <pod>`، أو `systemctl start <container>.service` لحاوية معرَّفة باستخدام Quadlet. |
| البرنامج النصي `stop_prim` | يوقفها، مثلًا `podman stop <container>` أو `podman pod stop <pod>` أو `systemctl stop <container>.service`. |
| البدء عند الإقلاع | يجب ألا تبدأ الحاويات عند الإقلاع: فـ SafeKit هو الذي يبدأها على الخادم الأساسي فقط. مع Quadlet، لا تُضِف الحاوية إلى هدف إقلاع (boot target). |
| SELinux | إذا منع SELinux الوصول إلى مجلد مُركَّب (bind mount)، فابدأ الحاوية باستخدام `--security-opt label=disable`، أو أعد وسم المجلد (relabel) باستخدام الخيار `:Z` على الخادمين. |

يشغّل SafeKit البرنامج `start_prim` على الخادم الأساسي، و`stop_prim` قبل تجاوز الفشل أو التبديل اليدوي (switchover). يمكنك وضع أي أمر في هذين البرنامجين النصيين، مثلًا لبدء عدة حاويات أو pods بترتيب معيّن.

**الحاويات دون صلاحيات root (rootless):** توجد أحجام المستخدم في `~/.local/share/containers/storage/volumes/`. انسخ هذه المجلدات، وابدأ الحاويات بصفة هذا المستخدم في `start_prim`، مثلًا باستخدام `runuser -l <user> -c "podman start <container>"`.

### حماية التطبيق الذي يعمل في الحاويات {#podman-application-checkers}

  * **وحدة واحدة لكل تطبيق:** ضع حاويات التطبيق الواحد أو الـ pod الخاص به (مثل خادم ويب وقاعدة بياناته) في الوحدة نفسها، مع أحجامها. يبدأها SafeKit ويوقفها وينقلها عند تجاوز الفشل معًا.
  * **مدققات التطبيق:** أضف مدقق TCP على عنوان IP الافتراضي ومنفذ التطبيق، أو مدققًا مخصصًا: وهو برنامج نصي يختبر التطبيق، مثلًا بطلب HTTP أو استعلام SQL، أو يتحقق باستخدام `podman ps` من أن الحاوية قيد التشغيل. عندما يكتشف مدققٌ عطلًا، يعيد SafeKit تشغيل الحاويات على الخادم نفسه أو ينقلها عند تجاوز الفشل إلى الخادم الآخر.

## كيف تعمل مجموعة mirror من SafeKit لـ Podman؟ {#safekit-mirror-cluster}

  1. **التشغيل العادي:** تعمل الحاويات على الخادم الأساسي. ينسخ SafeKit كل عملية كتابة على أحجامها ومجلداتها إلى الخادم الثانوي في الوقت الفعلي وبشكل متزامن (RPO = 0).
  2. **العطل:** إذا توقف الخادم الأساسي، يكتشف الخادم الثانوي ذلك (خلال 30 ثانية افتراضيًا). إذا اكتشف مدققٌ عطلًا في التطبيق، يعيد SafeKit أولًا تشغيل الحاويات على الخادم نفسه.
  3. **تجاوز الفشل:** يتولى الخادم الثانوي عنوان IP الافتراضي ويشغّل `start_prim`. تبدأ الحاويات انطلاقًا من أحجامها المحدَّثة.
  4. **الاستعادة:** تبدأ التطبيقات داخل الحاويات كما بعد انقطاع التيار الكهربائي. ولأن كل عملية كتابة نُسخت بشكل متزامن، لا تُفقد أي بيانات مُثبَّتة.
  5. **الاسترجاع (failback):** عند عودة الخادم الأول، يعيد SafeKit في الخلفية مزامنة البيانات المعدّلة فقط. وتستمر الحاويات في العمل خلال هذا الوقت.

زمن تجاوز الفشل يساوي زمن الاكتشاف مضافًا إليه زمن بدء الحاويات.

لمزيد من التفاصيل حول النسخ المتماثل ونبضات heartbeat والحماية من انقسام الدماغ (split-brain)، راجع [بنية مجموعة mirror](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## مقارنة: SafeKit مقابل منسقي الحاويات (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

المعيار | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
الحد الأدنى لعدد العقد لتحقيق HA | 2 | 3 عقد لطبقة التحكم (نصاب etcd) | 3 مديرين (نصاب Raft) | 3 خوادم (نصاب Raft)  
نسخ البيانات الدائمة | مدمج: نسخ متماثل متزامن | طبقة تخزين منفصلة: SAN/NAS أو تخزين موزع (CSI) | تخزين خارجي (مكونات إضافية للأحجام أو CSI) | تخزين خارجي (مكونات CSI الإضافية)  
توزيع الحمل | ثابت: أنت من يختار خادم كل حاوية | جدولة وتوسعة تلقائيتان | جدولة تلقائية للخدمات المنسوخة | جدولة تلقائية  
النشر والتشغيل | بسيط: منتج واحد ووحدة تحكم ويب | معقد: طبقة تحكم وشبكة وتخزين يجب إدارتها | أبسط من Kubernetes | أبسط من Kubernetes  

Kubernetes علامة تجارية مسجلة لـ The Linux Foundation. Docker وDocker Swarm علامتان تجاريتان لـ Docker, Inc. وHashiCorp وNomad علامتان تجاريتان لـ HashiCorp, Inc. DRBD علامة تجارية مسجلة لـ LINBIT.

## مقارنة: مجموعة SafeKit دون SAN مقابل HA التقليدي لـ Podman {#safekit-podman-comparison}

الميزة | HA التقليدي (Kubernetes / تخزين مشترك) | SafeKit (mirror دون SAN)  
---|---|---  
بنية التخزين | يتطلب **SAN أو NAS** مكلفًا (قرص مشترك) | بدون مشاركة: أقراص محلية فقط  
نوع النسخ | غالبًا على مستوى الكتل (معقد الإعداد) | نسخ الملفات على مستوى البايت (شفاف)  
اتساق البيانات | يعتمد على موثوقية التخزين الخارجي | نسخ متزامن (RPO=0)  
إعداد الشبكة | معقد (موازنات الحمل، Ingress، إلخ) | تجاوز فشل تلقائي لعنوان IP الافتراضي (VIP)  
المهارات المطلوبة | خبير (متخصصون في Kubernetes والمجموعات) | بسيط: لا حاجة إلى مهارات خاصة  
الاسترجاع (failback) | إعادة مزامنة يدوية أو معقدة | إعادة مزامنة تلقائية للبيانات المعدلة  
  
## مقارنة: SafeKit مقابل HA مفتوح المصدر في Linux (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

الميزة | حزمة HA في Linux (Pacemaker + Corosync + DRBD) | SafeKit (mirror دون SAN)  
---|---|---  
البنية | معيارية: 3 أدوات منفصلة أو أكثر ووحدات نواة يجب إدارتها. | الكل في واحد: برنامج واحد للنسخ وتجاوز الفشل.  
مستوى النسخ | مستوى الكتل (DRBD): ينسخ القسم أو وحدة تخزين القرص بالكامل. | مستوى البايت (SafeKit): ينسخ البيانات المعدلة فقط داخل الملفات.  
الإعداد | معقد: تلزم خبرة في سطر الأوامر لبرمجة قيود الترتيب (IP الافتراضي، التحميل)، ونصوص الاستعادة، وقواعد النصاب (quorum) والعزل (fencing). | بسيط: وحدة تحكم ويب ووحدات تطبيقات جاهزة للاستخدام.  
العزل (STONITH) | إلزامي لمنع تلف البيانات: يوقف STONITH (Shoot The Other Node In The Head) تشغيل الخادم المعطل أو يعيد تشغيله عبر جهاز عزل، مثل لوحة إدارة الخادم (IPMI/iDRAC/iLO) أو مؤقت مراقبة (watchdog) مع SBD أو واجهة API سحابية. | قائم على البرمجيات: [حل مشكلة split-brain دون عتاد إضافي.](</ar/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
الاسترجاع (failback) | يدوي وتقني: خطر تباعد البيانات أو حدوث split-brain أثناء إعادة المزامنة. | تلقائي وشفاف: إعادة مزامنة في الخلفية واسترجاع آمن.  
الصيانة | تلزم مهارات متخصصة لتحديث كل مكوّن واستكشاف أخطائه وإصلاحها. | سهل الصيانة من قِبل مسؤولي الأنظمة عبر وحدة تحكم الويب.  

## متى لا يكون SafeKit الخيار المناسب لـ Podman {#safekit-ha-limitations}

  * **تحتاج إلى الجدولة أو التوسعة التلقائية أو إلى أكثر من عقدتين:** استخدم منسقًا مثل Kubernetes. مع SafeKit، أنت من يختار الخادم الذي يشغّل كل مجموعة من الحاويات.
  * **الحاويات عديمة الحالة (stateless):** إذا كانت لا تحتفظ بأي بيانات، فقد تكفي عدة مثيلات خلف موازن حمل. يوفر SafeKit أيضًا [مجموعات farm](/ar/architectures/network-load-balancing-cluster/) مع موازنة الحمل للتطبيقات عديمة الحالة.
  * **الموقعان متباعدان:** يحتاج النسخ المتماثل المتزامن إلى زمن انتقال منخفض، وعادةً زمن ذهاب وإياب أقل من 5 ms. في حالة زمن الانتقال المرتفع، استخدم النسخ المتماثل غير المتزامن.
  * **أحجام البيانات كبيرة جدًا أو تضم ملايين الملفات:** بعد حدوث عطل، تستغرق إعادة المزامنة نحو 3 ساعات لكل TB على شبكة 1 Gb/s، ونحو ساعة واحدة لكل TB على شبكة 10 Gb/s. وتستغرق أيضًا وقتًا أطول إذا تجاوز عدد الملفات نحو 1,000,000 ملف.
  * **تحتاج إلى أكثر من 32 وحدة مستقلة:** تشغّل مجموعة SafeKit الواحدة 32 وحدة mirror على الأكثر.

اطلع على جميع القيود في [دليل التثبيت السريع لـ Podman](/ar/quick-install/safekit-quick-installation-guide-with-podman/#safekit-ha-limitations).

## الأسئلة الشائعة: كيف يطبّق SafeKit التوافر العالي لـ Podman؟ {#how-safekit-implements-podman-ha}

### كيف أحقق التوافر العالي لـ Podman على خادمين؟ {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

يوفر **SafeKit** التوافر العالي بين خادمين متكررين، دون قرص مشترك. تقوم بإعداد **النسخ في الوقت الفعلي** للمجلدات التي تحتوي على البيانات الدائمة للحاويات. إذا تعطل أحد الخادمين، يجري SafeKit تجاوز الفشل تلقائيًا ويعيد تشغيل الحاويات على الخادم الآخر في بضع ثوانٍ.

### كيف يعمل تجاوز فشل الشبكة التلقائي لحاويات Podman؟ {#how-does-automatic-network-failover-work-for-podman-containers}

يستخدم SafeKit **عنوان IP افتراضيًا (VIP) يتم تحويله تلقائيًا**. يتصل العملاء بهذا العنوان الوحيد. إذا تعطل الخادم الأساسي، ينقل SafeKit عنوان IP الافتراضي إلى الخادم الآخر باستخدام **Gratuitous ARP**. ثم يعيد العملاء الاتصال بشفافية بعنوان IP نفسه، على الخادم الذي أُعيد فيه تشغيل التطبيق.

### ما هي مجموعة "دون SAN" لـ Podman؟ {#what-is-a-sanless-cluster-for-podman}

توفر **المجموعة دون SAN** توافرًا عاليًا دون شبكة منطقة تخزين (SAN) أو تخزين متصل بالشبكة (NAS) مكلفين. يستخدم **SafeKit** **النسخ المتزامن** لنسخ البيانات بين الأقراص المحلية للخادمين. لم يعد التخزين المشترك نقطة فشل وحيدة، و**هدف نقطة الاسترداد (RPO) يساوي صفرًا**: لا تُفقد أي بيانات أثناء تجاوز الفشل.

### هل يمكن إعداد مجموعة Podman دون مهارات في Kubernetes؟ {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

نعم. يشرح هذا المقال كيفية [إعداد مجموعة Podman بسرعة](</ar/quick-install/safekit-quick-installation-guide-with-podman/>) دون مهارات في المجموعات ودون Kubernetes. تقوم **نصوص إعادة التشغيل** في SafeKit بتشغيل الحاويات وإيقافها تلقائيًا. هذا الحل أبسط بكثير في النشر والصيانة من Kubernetes.

### بماذا يختلف النسخ في SafeKit عن الحلول على مستوى الكتل مثل DRBD؟ {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

تستخدم معظم الحلول دون SAN، مثل DRBD، **النسخ على مستوى الكتل**. أما **SafeKit** فيستخدم **النسخ على مستوى الملفات**. وهذا شفاف للتطبيق: لا تحتاج إلى نقل البيانات إلى وحدة تخزين قرص منسوخة جديدة. يكفي أن تحدد مجلدات التطبيق الحالية المطلوب نسخها، حتى على **قرص النظام**. يتم تطبيق التوافر العالي حيث يكون التطبيق مثبتًا بالفعل، دون إعادة تهيئة الأقراص ودون تعديل التطبيق.

### هل يمكن لـ SafeKit توفير التوافر العالي لتطبيقات أخرى؟ {#can-safekit-provide-high-availability-for-applications-beyond-podman}

نعم. **SafeKit** برنامج عام للتوافر العالي لـ **Windows وLinux**. يوفر **النسخ في الوقت الفعلي وتجاوز الفشل التلقائي** لأي مجلد أو خدمة أو قاعدة بيانات. ويدعم تقنيات عديدة: **الأجهزة الافتراضية Hyper-V وKVM**، و**Podman**، و**K3s**، و**التطبيقات السحابية**. يحمي SafeKit أحمال العمل الحرجة في أي بيئة تقنية معلومات، دون عتاد خاص.

### هل يمكنني تشغيل عدة حاويات Podman في مجموعة نشط-نشط؟ {#can-i-run-several-podman-containers-in-an-active-active-cluster}

نعم. انشر وحدة **mirror.safe** لكل حاوية باسم مختلف. تنسخ كل وحدة حاويتها وتعيد تشغيلها بشكل مستقل، مع عنوان IP افتراضي خاص بها. تعمل بعض الحاويات على الخادم 1 وبعضها الآخر على الخادم 2، لذا يكون الخادمان نشطين. باستخدام وحدة تحكم SafeKit، يمكنك نقل كل حاوية من خادم إلى آخر لموازنة الحمل.

### هل يعمل SafeKit مع Podman دون صلاحيات root (rootless)؟ {#podman-rootless}

نعم. انسخ الأحجام المخزنة في المجلد الرئيسي (home) للمستخدم، وابدأ الحاويات بصفة هذا المستخدم في البرنامج النصي `start_prim`. يجب أن يكون المستخدم وتكوينه موجودين على الخادمين كليهما.

### هل يمكنني استخدام Quadlet وsystemd لإدارة الحاويات؟ {#podman-quadlet-systemd}

نعم. عرّف الحاويات باستخدام ملفات Quadlet على الخادمين، دون تفعيلها عند الإقلاع. ثم ضع الأمرين `systemctl start` و`systemctl stop` للخدمات المُولَّدة في `start_prim` و`stop_prim`.

## صفحات ذات صلة {#related-pages}

  * [دليل التثبيت السريع: Podman (mirror.safe)](/ar/quick-install/safekit-quick-installation-guide-with-podman/)
  * [التوافر العالي لـ Docker](/ar/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [التوافر العالي لـ Kubernetes K3s بعقدتين](/ar/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [بنية مجموعة mirror: النسخ المتماثل في الوقت الفعلي وتجاوز الفشل](/ar/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [التوافر العالي لـ KVM](/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [جميع حلول التوافر العالي من SafeKit](/ar/solutions/)

{{%  insert-safekit-4-buttons-ar  %}}
