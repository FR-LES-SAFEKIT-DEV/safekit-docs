---
title: "مقارنة بين SafeKit و Stratus: مجموعة HA أم خادم متسامح مع الأخطاء؟"
canonical: "https://safekit.eviden.com/ar/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit و Stratus ftServer و everRun و ztC: مجموعة عالية التوافر (HA) أم تحمل الأخطاء؟ قارن بين RTO، وإخفاقات البرامج، والترقيات، والمواقع، والتكلفة."
category: "best-practises"
lang: "ar"
topics: "إجابة سريعة: SafeKit مقابل Stratus، جدول المحتويات، ما الفرق بين التوافر العالي وتحمل الأخطاء؟، مجموعة منتجات Stratus المقاومة للأخطاء، إيجابيات وسلبيات: SafeKit مقابل Stratus مقابل VMware FT، متى تختار Stratus ومتى تختار SafeKit، الأسئلة الشائعة: SafeKit مقابل Stratus والتسامح مع الأخطاء، المصادر"
hashpart: "quick-answer-safekit-vs-stratus, table-of-contents, what-is-the-difference-between-high-availability-and-fault-tolerance, stratus-product-line, pros-and-cons-of-high-availability-and-fault-tolerance, when-to-choose-stratus-or-safekit, faq-safekit-vs-stratus, sources"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "High availability cluster with failover between two servers versus a fault tolerant system running in lockstep"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Is SafeKit an alternative to Stratus everRun?", "answer": "**Yes, for applications that can restart.** Both run on two standard servers. everRun protects whole virtual machines on its own KVM-based host, with an HA level and a fault-tolerant (FT) level. SafeKit runs on your existing Windows or Linux servers, VMs or cloud instances and protects either the application or the VM, with real-time replication and automatic failover in about one minute."}, {"question": "Does fault tolerance protect against software failures?", "answer": "**Not against failures inside the protected system.** A fault-tolerant server or VM runs the operating system and the application as a single image. It masks hardware failures, but a crash or hang of the application or of the guest operating system occurs in that single image. SafeKit detects application failures with checkers and restarts the application, locally or on the other server, in a separate operating system."}, {"question": "What is the recovery time of SafeKit compared with Stratus?", "answer": "On a hardware failure, a fault-tolerant system has a recovery time (RTO) of zero: the application keeps running. SafeKit restarts the application on the other server in about one minute. Both lose no committed data (RPO = 0): SafeKit uses synchronous replication."}, {"question": "Can Stratus or SafeKit run across two sites?", "answer": "**Yes, both, within metro distances.** Stratus documents everRun SplitSite with a mandatory quorum service and a maximum round-trip latency of 10 ms for HA VMs and 2 ms for FT VMs. SafeKit runs its two nodes in two computer rooms or two sites on a low-latency LAN or stretched VLAN. Stratus ftServer and ztC Endurance are single systems located in one place."}, {"question": "Does SafeKit require specific hardware?", "answer": "**No.** SafeKit is software installed on standard physical servers, virtual machines or cloud instances running Windows or Linux, with no shared storage and no dedicated hypervisor."}]
translation: "translate_md 2026-12-28.8 | glossary 2026-12-28.2 | Translation LLM | 44 expressions"
---

# مقارنة بين SafeKit و Stratus: مجموعة HA أم خادم متسامح مع الأخطاء؟ {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit و Stratus ftServer و everRun و ztC: مجموعة عالية التوافر (HA) أم تحمل الأخطاء؟ قارن بين RTO، وإخفاقات البرامج، والترقيات، والمواقع، والتكلفة.

</div>

![مجموعة عالية التوافر مع تجاوز الفشل بين خادمين مقابل نظام متسامح مع الأخطاء يعمل بالتزامن](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## إجابة سريعة: SafeKit مقابل Stratus {#quick-answer-safekit-vs-stratus}

تبيع **Stratus** منصات متسامحة مع الأخطاء (ztC Endurance، ftServer، ztC Edge) وبرامج للتسامح مع الأخطاء (everRun). تحافظ هذه المنصات على تشغيل الخادم أو الجهاز الافتراضي أثناء أعطال الأجهزة دون **الحاجة إلى إعادة التشغيل (RTO = 0)**.

**SafeKit** هو برنامج عالي التوافر لأنظمة التشغيل Windows و Linux. يقوم بمزامنة البيانات بين خادمين قياسيين **ويعيد تشغيل التطبيق على الخادم الآخر في حوالي دقيقة واحدة**، دون فقدان أي بيانات (RPO = 0).

اختر نظامًا متسامحًا مع الأخطاء عندما لا يكون أي انقطاع مقبولًا على الإطلاق ويكون الخطر الرئيسي هو الأجهزة. اختر SafeKit عندما تحتاج أيضًا إلى حماية ضد **أعطال التطبيقات وأنظمة التشغيل**، **والترقيات من خادم إلى خادم**، **وغرفتي حاسوب أو موقعين**، **والأجهزة القياسية، والأجهزة الافتراضية، أو السحابة**.

{{%  insert-safekit-4-buttons-ar  %}}

## جدول المحتويات {#table-of-contents}

  * [ما الفرق بين التوافر العالي وتحمل الأخطاء؟](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [مجموعة منتجات Stratus المقاومة للأخطاء](#stratus-product-line)
  * [إيجابيات وسلبيات: SafeKit مقابل Stratus مقابل VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [متى تختار Stratus ومتى تختار SafeKit](#when-to-choose-stratus-or-safekit)
  * [الأسئلة الشائعة: SafeKit مقابل Stratus والتسامح مع الأخطاء](#faq-safekit-vs-stratus)
  * [المصادر](#sources)
  * [🔍 استكشف SafeKit](#hub)

## ما الفرق بين التوافر العالي وتحمل الأخطاء؟ {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![مقارنة بين مجموعة SafeKit عالية التوافر ونظام متسامح مع الأخطاء: إعادة تشغيل التطبيق مقابل تجاوز الأعطال غير المنقطع للأجهزة](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### ما هي درجة التوافر العالية؟ {#what-is-high-availability}

تستخدم **مجموعة التوافر العالي (HA)** خادمين. وعندما يحدث عطل في الأجهزة أو البرامج، تتم **إعادة تشغيل** التطبيق الحرج على الخادم الآخر. ويُعد الانقطاع القصير هو الوقت اللازم لاكتشاف العطل وإعادة تشغيل التطبيق.

هناك نوعان من مجموعات التوافر العالي:

  * تعتمد **مجموعات الأجهزة** على الأقراص المشتركة، مما يخلق تبعيات بين الخوادم ومجموعة الأقراص المشتركة.
  * تعتمد **مجموعات البرامج** مثل SafeKit على **النسخ المتماثل للبيانات في الوقت الفعلي** وهي مستقلة عن الأجهزة: فهي تعمل على الخوادم المادية أو الأجهزة الافتراضية أو في السحابة.

### ما هي القدرة على تحمل الأخطاء؟ {#what-is-fault-tolerance}

يقوم **نظام التسامح مع الأخطاء (FT)** بنسخ الأجهزة أو الجهاز الظاهري، ويحافظ على مزامنة كلتا النسختين. وعندما يفشل أحد المكونات، تستمر النسخة الاحتياطية **دون إعادة تشغيل** نظام التشغيل أو التطبيق.

يتم تطبيق تحمل الأخطاء بثلاث طرق:

  * **أجهزة متسامحة مع الأخطاء**: مكونات احتياطية تُعرض كخادم واحد (Stratus ztC Endurance، Stratus ftServer).
  * **برنامج التسامح مع الأخطاء على خادمين**: تحافظ طبقة المحاكاة الافتراضية المخصصة على مزامنة الجهاز الافتراضي عبر جهازي حاسوب ماديين (مستوى Stratus everRun FT).
  * **ميزة برنامج التشغيل المجرد**: تتبع نسخة ثانوية من الجهاز الظاهري الجهاز الظاهري الأساسي على مضيف آخر (ميزة تحمل الأخطاء VMware vSphere).

في جميع الحالات الثلاث، يعمل نظام التشغيل والتطبيق **كصورة واحدة**. تخفي ميزة تحمل الأخطاء أعطال الأجهزة، ولكن حدوث عطل أو توقف للتطبيق أو لنظام التشغيل الضيف يحدث في تلك الصورة الواحدة ولا يتم إخفاؤه.

## مجموعة منتجات Stratus المقاومة للأخطاء {#stratus-product-line}

تُباع منتجات Stratus الآن بواسطة Penguin Solutions. التشكيلة الحالية، كما وصفها البائع:

المنتج | النوع | الخصائص الرئيسية (وثائق البائع)  
---|---|---  
**Stratus ztC Endurance** | أجهزة متسامحة مع الأخطاء | أربعة أزواج من الوحدات النمطية المتكررة والقابلة للتبديل السريع (الحوسبة، والتخزين، والإدخال/الإخراج، والطاقة) تعمل كنظام واحد. يدعم أنظمة تشغيل Windows Server (مع Hyper-V اختياري)، و Red Hat Enterprise Linux، Oracle Linux، و VMware vSphere. يُعلن عن توفر بنسبة 99.99999%، رهناً بقطع الغيار المعتمدة، وعقد دعم نشط، والتحديثات الموصى بها.  
**Stratus ftServer** | أجهزة متسامحة مع الأخطاء | تحمل الأخطاء على مستوى الأجهزة دون نقطة فشل واحدة، مع توفر بنسبة تزيد عن 99.999%.  
**Stratus everRun** | برنامج على خادمين قياسيين | يحمي الأجهزة الافتراضية على مضيف يعتمد على KVM مثبت على جهازي كمبيوتر ماديين. مستويان لكل جهاز افتراضي: **التوافر العالي** (تتطلب بعض الأخطاء إعادة تشغيل تلقائية للجهاز الافتراضي، للتطبيقات التي تتحمل انقطاعات لبضع دقائق) **والتسامح مع الأخطاء** (لا يوجد وقت تعطل في حالة حدوث خطأ في الأجهزة). خيار SplitSite لموقعين.  
**Stratus ztC Edge** | منصة الحافة | منصة حوسبة حافة متينة مزودة بمحاكاة افتراضية مدمجة وحماية آلية لمواقع تكنولوجيا التشغيل.  
  
المنتج الأقرب إلى SafeKit هو **everRun**: كلاهما يستخدم خادمين قياسيين. يكمن الاختلاف في مستوى الحماية: يحمي everRun **الأجهزة الافتراضية** على مضيف المحاكاة الافتراضية الخاص به، بينما يحمي SafeKit **تطبيقًا أو جهازًا افتراضيًا** على خوادم Windows أو Linux الموجودة لديك، أو الأجهزة الافتراضية أو مثيلات السحابة.

## إيجابيات وسلبيات: SafeKit مقابل Stratus مقابل VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**مقارنة بين SafeKit ومنتجات Stratus المتسامحة مع الأخطاء و VMware vSphere Fault Tolerance**

المعايير | SafeKit (برنامج تجميع عالي التوافر) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
الأجهزة | أي خادم مادي قياسي أو جهاز افتراضي أو نسخة سحابية | أجهزة Stratus المتسامحة مع الأخطاء | خادمان قياسيان من طراز x86 مع مضيف everRun | مضيفو ESXi مزودون بوحدات معالجة مركزية متوافقة مع vMotion وشبكة تسجيل بسرعة 10 جيجابت  
أنظمة التشغيل | Windows و Linux | Windows Server، ريد هات إنتربرايز لينكس، Oracle Linux، VMware vSphere | الأجهزة الافتراضية الضيفة على المضيف المستند إلى KVM everRun | الأجهزة الافتراضية الضيفة على vSphere  
ما هو المحمي؟ | التطبيق (أو جهاز افتراضي كامل باستخدام Hyper-V أو KVM) | الخادم بأكمله | أجهزة افتراضية كاملة | أجهزة افتراضية كاملة  
عطل في الأجهزة | تمت إعادة تشغيل التطبيق على الخادم الآخر | لا يوجد انقطاع | مستوى التسامح مع الأخطاء (FT): لا يوجد انقطاع. مستوى التوافر العالي (HA): بعض الأخطاء تتطلب إعادة تشغيل الجهاز الافتراضي | لا يوجد انقطاع  
فشل التطبيق أو نظام التشغيل | تم اكتشافه بواسطة أداة الفحص؛ أعيد تشغيل التطبيق محليًا أو على الخادم الآخر، في نظام تشغيل منفصل | يغطي حالات فشل الأجهزة؛ يحدث عطل في التطبيق أو نظام التشغيل في صورة النظام الواحدة ويحتاج إلى إعادة تشغيل | يغطي مستوى التسامح مع الأخطاء (FT) حالات فشل الأجهزة؛ حيث يحدث عطل في تطبيق أو نظام تشغيل ضيف في صورة الجهاز الافتراضي الواحدة ويحتاج إلى إعادة تشغيل | تغطي حالات فشل المضيف؛ يحدث عطل في التطبيق أو نظام التشغيل الضيف في صورة الجهاز الافتراضي الواحدة وتحتاج إلى إعادة تشغيل  
وقت الاستعادة (RTO) | حوالي دقيقة واحدة | 0 عند فشل الجهاز | 0 (FT) أو إعادة تشغيل الجهاز الظاهري (HA) | 0 عند فشل المضيف  
فقدان البيانات (RPO البيانات) | 0 (النسخ المتماثل المتزامن) | 0 | 0 | 0  
تحديثات نظام التشغيل والتطبيقات | يمكن أن يتعايش الإصداران N و N+1 على الخادم نفسه | صورة واحدة: تحديث يتطلب إعادة تشغيل يقطع التطبيق | صورة جهاز افتراضي واحد | صورة جهاز افتراضي واحد  
غرفتان أو موقعان | نعم، على LAN ذات زمن انتقال منخفض أو شبكة VLAN موسعة | هيكل واحد: مكونات احتياطية في نظام واحد وموقع واحد | نعم مع SplitSite: النصاب مطلوب، زمن انتقال ذهابًا وإيابًا ≤10 مللي ثانية (الأجهزة الافتراضية عالية التوفر)، زمن انتقال ذهابًا وإيابًا ≤2 مللي ثانية (الأجهزة الافتراضية للتسامح مع الأخطاء) | خيار تحمل أخطاء مجموعة Metro في vSphere 8 (راجع وثائق البائع)  
حدود الحجم | بضعة تيرابايت وأقل من مليون ملف مكرر لكل وحدة mirror ؛ ما يصل إلى 32 وحدة mirror لكل مجموعة | نموذج لكل منصة | لكل نظام everRun | ما يصل إلى 2 من وحدات المعالجة المركزية الافتراضية لكل جهاز افتراضي يعمل ببرنامج FT (إصدار vSphere Standard/Enterprise)، وما يصل إلى 8 (إصدار Enterprise Plus, VVF)  
نموذج التكلفة | ترخيص برنامج دائم لكل خادم، على الخوادم التي لديك بالفعل | جهاز مخصص وعقد دعم | ترخيص ودعم البرمجيات على خادمين | مُضمَّن في إصدارات vSphere ؛ يتطلب ترخيص vSphere  
  
**باختصار**، توفر الأنظمة المتسامحة مع الأخطاء **انقطاعًا صفريًا في حالات فشل الأجهزة**. يوفر SafeKit **إعادة تشغيل في دقيقة واحدة،** ولكنه يغطي أيضًا **حالات فشل البرامج**، **والترقيات المتنقلة**، **وموقعين**، على **خوادم قياسية** **بدون تخزين مشترك**.

## متى تختار Stratus ومتى تختار SafeKit {#when-to-choose-stratus-or-safekit}

### متى يكون النظام المتسامح مع الأخطاء هو الخيار الأفضل؟ {#when-to-choose-fault-tolerance}

  * **لا يُقبل أي انقطاع**، ولو لدقيقة واحدة: على سبيل المثال، عملية تفقد حالتها أو اتصالاتها عند إعادة تشغيلها.
  * **لا يمكن إعادة تشغيل التطبيق بشكل سليم** أو لا يمكن برمجته لإعادة التشغيل التلقائي.
  * أنت تريد **صندوقًا واحدًا** في موقع بعيد أو صناعي، مع أجزاء قابلة للتبديل السريع يتم صيانتها بواسطة موظفين محليين.
  * **يُعدّ عطل الأجهزة** هو الخطر الرئيسي، أما البرمجيات فهي مستقرة.

### متى يكون SafeKit هو الخيار الأفضل؟ {#when-to-choose-safekit}

  * **تُعاد إعادة تشغيل التطبيق في غضون ثوانٍ أو دقائق قليلة،** ويُعد RTO الذي يبلغ حوالي دقيقة واحدة مقبولًا.
  * أنت بحاجة إلى حماية ضد **أعطال التطبيقات وأنظمة التشغيل**، وهي الأسباب الأكثر شيوعًا للتوقف عن العمل.
  * تريد **تحديث الخوادم وترقيتها خادمًا تلو الآخر**، دون أي توقف مخطط له للنظام بأكمله.
  * يجب أن تكون العقدتان في **غرفتي حاسوب أو موقعين**.
  * يمكنك استخدام **الخوادم القياسية، أو الأجهزة الافتراضية، أو مثيلات السحابة**، أو أنظمة التشغيل Windows أو Linux، دون الحاجة إلى أجهزة مخصصة أو برنامج إشراف مخصص.
  * أنت **بائع برمجيات** وترغب في إضافة [خيار بسيط لضمان التوافر العالي لتطبيقك](</ar/use-cases/application-clustering-software/>).

لمزيد من المعلومات حول أهداف الاسترداد، راجع [RPO و RTO](</ar/best-practises/what-is-rpo-and-rto-with-examples/>)، وتوافرية [HA على مستوى الأجهزة الافتراضية HA على مستوى التطبيق](</ar/best-practises/vm-ha-vs-application-ha/>) [توافرية عالية للتطبيق، وتوافرية عالية للحافة](</ar/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>).

## الأسئلة الشائعة: SafeKit مقابل Stratus والتسامح مع الأخطاء {#faq-safekit-vs-stratus}

### هل SafeKit بديل لـ Stratus everRun؟ {#is-safekit-an-alternative-to-stratus-everrun}

**نعم، للتطبيقات التي يمكن إعادة تشغيلها.** يعمل كلاهما على خادمين قياسيين. تحمي everRun أجهزة افتراضية كاملة على مضيفها الخاص القائم على KVM، بمستوى توافر عالٍ (HA) ومستوى تحمل الأخطاء (FT). يعمل SafeKit على خوادم Windows أو Linux الحالية لديك، أو الأجهزة الافتراضية أو مثيلات السحابة ويحمي إما التطبيق أو الجهاز الافتراضي، مع النسخ المتماثل في الوقت الفعلي وتجاوز الفشل التلقائي في حوالي دقيقة واحدة.

### هل تحمي خاصية تحمل الأخطاء من أعطال البرامج؟ {#does-fault-tolerance-protect-against-software-failures}

**لا يقاوم الأعطال داخل النظام المحمي.** يقوم الخادم أو الجهاز الظاهري المتسامح مع الأخطاء بتشغيل نظام التشغيل والتطبيق كصورة واحدة. إنه يخفي أعطال الأجهزة، ولكن يحدث تعطل أو توقف للتطبيق أو لنظام التشغيل الضيف في تلك الصورة الواحدة. يكتشف SafeKit أعطال التطبيق باستخدام أدوات الفحص ويعيد تشغيل التطبيق، محليًا أو على الخادم الآخر، في نظام تشغيل منفصل.

### ما هو وقت الاسترداد في SafeKit مقارنةً بـ Stratus؟ {#recovery-time-safekit-vs-stratus}

في حالة حدوث عطل في الأجهزة، يكون زمن استعادة النظام المتسامح مع الأخطاء (RTO) صفرًا: يستمر التطبيق في العمل. يعيد SafeKit تشغيل التطبيق على الخادم الآخر في حوالي دقيقة واحدة. لا يفقد أي من الخادمين البيانات المؤكدة (RPO = 0): يستخدم SafeKit النسخ المتماثل المتزامن.

### هل يمكن تشغيل Stratus أو SafeKit عبر موقعين؟ {#two-sites-stratus-safekit}

**نعم، كلاهما، ضمن مسافات المترو.** توثق Stratus نظام everRun SplitSite بخدمة نصاب إلزامي وبحد أقصى لوقت استجابة ذهابًا وإيابًا يبلغ 10 مللي ثانية للأجهزة الافتراضية عالية التوفر (HA VMs) و 2 مللي ثانية للأجهزة الافتراضية التي تتحمل الأخطاء (FT VMs). يقوم SafeKit بتشغيل عقدتيه في غرفتي كمبيوتر أو موقعين على LAN منخفضة الكمون أو شبكة VLAN ممتدة. Stratus ftServer و ztC Endurance فهما نظامان منفصلان يقعان في مكان واحد.

### هل يتطلب SafeKit أجهزة معينة؟ {#does-safekit-require-specific-hardware}

**لا.** SafeKit هو برنامج يتم تثبيته على خوادم مادية قياسية أو أجهزة افتراضية أو مثيلات سحابية تعمل بنظامي التشغيل Windows أو Linux، بدون تخزين مشترك أو برنامج إشراف مخصص.

## المصادر {#sources}

المعلومات المتعلقة بمنتجات الجهات الخارجية مأخوذة من الوثائق العامة لمورديها، وتم التحقق منها بتاريخ 28 ديسمبر 2026:

  * Penguin Solutions: [منصات حوسبة متسامحة مع الأخطاء (Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * وثائق Stratus everRun: [أوضاع التشغيل](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm)، [تشغيل التوافر العالي](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm)، [إنشاء تكوين SplitSite](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * برودكوم: [متطلبات وحدود وترخيص vSphere Fault Tolerance](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

تُعد Stratus و ftServer و everRun و SplitSite وztC علامات تجارية لشركة Penguin Solutions. وتُعد VMware و vSphere علامات تجارية لشركة Broadcom. وجميع العلامات التجارية الأخرى هي ملك لأصحابها.


{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}
