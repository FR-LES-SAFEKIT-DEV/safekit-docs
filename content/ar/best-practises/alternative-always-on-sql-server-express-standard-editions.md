---
title: "بديل Always On لـ SQL Server Standard"
canonical: "https://safekit.eviden.com/ar/best-practises/alternative-always-on-sql-server-express-standard-editions/"
description: "بديل SQL Server Always On لإصداري Express و Standard: مقارنة SafeKit مع مجموعات التوفر الأساسية و FCI، دون مجموعة تجاوز الفشل."
category: "best-practises"
lang: "ar"
topics: "بديل لـ Always On SQL Server لإصدارات Express و Standard, مقارنة SafeKit مع SQL Server Always On, كيف تعمل مجموعة mirror من SafeKit لـ Microsoft SQL Server؟, دليل الفيديو: تهيئة مجموعة mirror (HA) SafeKit SQL Server, الأسئلة الشائعة: SafeKit أم SQL Server Always On"
hashpart: "alternative-to-always-on-sql-server-for-express-and-standard-editions, safekit-vs-sql-server-always-on, safekit-mirror-cluster, videoguide-safekit-mirror-cluster, faq-safekit-or-sql-server-always-on"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.3 | Translation LLM | 43 expressions"
image: "/images/en/safekit-alternative-always-on-sql-server-express-standard.jpg"
display_image: "/images/en/safekit-alternative-always-on-sql-server-express-standard.webp"
image_alt: "بديل بسيط لـ SQL Server Always On باستخدام SafeKit: خادما قاعدة بيانات مع النسخ المتماثل في الوقت الحقيقي والتبديل التلقائي"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "متى يكون SQL Server Always On خيارًا أفضل من SafeKit؟", "answer": "**عندما تحتاج إلى نسخ متماثلة ثانوية قابلة للقراءة، أو إلى أكثر من نسختين من قواعد البيانات، أو إلى أسرع تحويل لقاعدة البيانات.** تدعم مجموعات التوفر Always On في إصدار Enterprise النسخ المتماثلة الثانوية القابلة للقراءة وعدة نسخ متماثلة ثانوية، ولا يغيّر التحويل سوى دور قاعدة بيانات ثانوية متزامنة مسبقًا، بينما يعيد SafeKit تشغيل SQL Server على الخادم الثانوي. ويُعد SafeKit أنسب لإصداري Express و Standard، أو عندما يجب حماية المثيل بأكمله ومجلدات التطبيق الأخرى، أو عندما تريد تجنب مجموعة تجاوز الفشل في Windows والاعتماد على مجال وشاهد النصاب."}]
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# بديل Always On لـ SQL Server Standard {#always-on-alternative-for-sql-server-standard}

<div class="hero">

<div class="hero-copy">

بديل لـ SQL Server Always On لإصداري Express و Standard: يضيف SafeKit النسخ المتزامن وتجاوز الفشل، دون SAN أو Active Directory.

</div>

![بديل بسيط لـ SQL Server Always On باستخدام SafeKit: خادما قاعدة بيانات مع النسخ المتماثل في الوقت الحقيقي والتبديل التلقائي](/images/en/safekit-alternative-always-on-sql-server-express-standard.webp)

</div>

![التوافر العالي لـ SQL Server Express وStandard باستخدام SafeKit مع النسخ المتزامن وعنوان IP افتراضي وتجاوز الفشل التلقائي](/images/ar/sql-server-always-on-safekit-alternative.svg "w:728")

## بديل لـ Always On SQL Server لإصدارات Express و Standard {#alternative-to-always-on-sql-server-for-express-and-standard-editions}

### الحل الخاص بـ Microsoft SQL Server {#the-solution-for-microsoft-sql-server}

يوفر SafeKit إتاحة عالية لخادم Microsoft SQL Server بين عقدتين متكررتين. ويوفر نسخًا متزامنًا للبيانات في الوقت الفعلي وتحويلًا تلقائيًا في حالة الفشل.

لا يعتمد الحل على إصدار Microsoft SQL Server. فهو يعمل مع الإصدارات Express و Standard.

### منتج عام {#a-generic-product}

SafeKit هو منتج عام. يمكنك تكرار أكثر من بيانات وسجلات SQL Server. قد يحتوي تطبيق SQL Server الخاص بك على مجلدات محددة لتكوينه أو ملفات أخرى. يمكنك تكرارها بنفس الطريقة. يمكنك أيضًا إعادة تشغيل خدماتك الخاصة بالإضافة إلى خدمات SQL Server.

[دليل تثبيت SafeKit لإصدارات Microsoft SQL Server Express و Standard](</ar/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/>)

### النسخ المتماثل لمثيل SQL Server بأكمله {#replication-of-the-whole-sql-server-instance}

تنسخ مجموعات التوفر Always On قواعد بيانات المستخدمين. أما الكائنات على مستوى الخادم المخزنة في قاعدتي بيانات النظام master و msdb، مثل تسجيلات الدخول والأذونات ومهام SQL Server Agent، فيجب الحفاظ على اتساقها يدويًا على كل نسخة متماثلة، باستثناء مجموعات التوفر المحتواة (contained availability groups) التي قُدمت في SQL Server 2022. ويستطيع SafeKit نسخ مجلدات مثيل SQL Server بأكمله، بما في ذلك قواعد بيانات النظام، فتبقى تسجيلات الدخول والمهام متاحة بعد التحويل.

### بدون مجموعة تجاوز الفشل Microsoft {#without-microsoft-failover-cluster}

على عكس Always On SQL Server، لا يحتاج SafeKit إلى مجموعة تجاوز الفشل من Microsoft. SafeKit حل متكامل. فهو يوفر عنوان IP افتراضيًا، ونسخًا متماثلًا متزامنًا في الوقت الفعلي للمجلدات، والتحويل التلقائي (failover) والعودة التلقائية (failback). ولا يحتاج SafeKit إلى أي قرص مشترك، على عكس مثيل مجموعة تجاوز الفشل في SQL Server (FCI)، ويحمي المثيل بأكمله مع إصدار Express أو Standard. ومع إصدار Standard، يقتصر Always On على مجموعات التوفر الأساسية: نسختان متماثلتان، وقاعدة بيانات واحدة لكل مجموعة، ولا وصول للقراءة على النسخة المتماثلة الثانوية.

### بدون وحدة تحكم بالنطاق أو Active Directory {#without-domain-controller-and-active-directory}

لا يحتاج SafeKit إلى وحدة تحكم بالمجال ولا إلى Active Directory. تعمل مجموعات التوفر Always On عادةً على مجموعة Windows Server Failover Clustering منضمة إلى مجال. ومنذ Windows Server 2016، يمكن لمجموعة مجموعة العمل (workgroup cluster) استضافة مجموعة توفر مستقلة عن المجال، لكنها تتطلب شهادات لنقاط النهاية، ولاحقة DNS مشتركة على جميع العقد، ومصادقة SQL Server للتطبيقات، لأن المستمع لا يدعم Kerberos. ويسهل نشر SafeKit ولا يتطلب أي مهارات خاصة.

### لا حاجة إلى شاهد النصاب {#without-3-nodes-for-quorum}

تحتاج مجموعة Windows Server Failover Clustering التي يستخدمها Always On إلى شاهد نصاب إضافةً إلى العقدتين: قرص أو مشاركة ملفات أو شاهد سحابي. وفي مجموعة مجموعة العمل، يتطلب شاهد مشاركة الملفات Windows Server 2019 أو إصدارًا أحدث وحسابًا محليًا على المشاركة. ولا يحتاج SafeKit إلا إلى العقدتين. وفي حالة عزل الشبكة، يستخدم SafeKit أداة فحص انقسام الدماغ (split-brain checker) التي ترسل ping إلى موجّه يعمل كشاهد. كما يسهل تكوين نبضات قلب (heartbeats) متعددة.

### حلول أخرى للتكرار والتوافر العالي {#other-redundancy-and-high-availability-solutions}

باستخدام SafeKit، يمكنك تطبيق النسخ المتماثل في الوقت الفعلي وتجاوز الأعطال على نظامي Windows و Linux. وينطبق هذا على أي مجلدات وخدمات وقواعد بيانات وأجهزة افتراضية كاملة من نوع Hyper-V أو KVM وتطبيقات Docker و Kubernetes والتطبيقات السحابية.

### حل متكامل {#a-complete-solution}

يحل SafeKit ثلاثة أنواع من المشاكل:

  * **أعطال الأجهزة**، وحتى العطل الكامل لغرفة الحواسيب.
  * **أعطال البرامج**، مع إعادة التشغيل التلقائي للعمليات الحيوية.
  * **الأخطاء البشرية**، التي تقل بفضل سهولة استخدامه ووحدة التحكم عبر الويب.

## مقارنة SafeKit مع SQL Server Always On {#safekit-vs-sql-server-always-on}

يقارن الجدول أدناه SafeKit مع ميزتي Always On في SQL Server: مجموعات التوفر ومثيلات مجموعة تجاوز الفشل.

| المعيار | SafeKit | مجموعات التوفر الأساسية Always On (Standard) | مجموعات التوفر Always On (Enterprise) | مثيل مجموعة تجاوز الفشل Always On (FCI) |
|---|---|---|---|---|
| إصدارات SQL Server | Express و Standard و Enterprise | Standard | Enterprise | Standard (عقدتان) و Enterprise |
| البيانات المحمية | المثيل بأكمله ومجلدات التطبيق الأخرى | قاعدة بيانات مستخدم واحدة لكل مجموعة | مجموعات من قواعد بيانات المستخدمين | المثيل بأكمله |
| التخزين | أقراص محلية، نسخ متماثل متزامن للملفات | أقراص محلية، نسخ متماثل لقاعدة البيانات | أقراص محلية، نسخ متماثل لقاعدة البيانات | تخزين مشترك (SAN أو Storage Spaces Direct أو مشاركة ملفات SMB) |
| البنية التحتية للعنقود | SafeKit فقط | Windows Server Failover Clustering (أو Pacemaker على Linux) | Windows Server Failover Clustering (أو Pacemaker على Linux) | Windows Server Failover Clustering (أو Pacemaker على Linux) |
| نسخة ثانوية قابلة للقراءة | لا | لا | نعم | لا |
| التحويل | يُعاد تشغيل SQL Server على الخادم الثانوي | تصبح قاعدة البيانات الثانوية المتزامنة أساسية | تصبح قاعدة البيانات الثانوية المتزامنة أساسية | يُعاد تشغيل SQL Server على العقدة الأخرى |


{{%  insert-safekit-mirror-ar app="Microsoft SQL Server"  %}}
 

## دليل الفيديو: تهيئة مجموعة mirror (HA) SafeKit SQL Server {#videoguide-safekit-mirror-cluster}


{{%  insert-safekit-mirror-video-ar  %}}

## الأسئلة الشائعة: SafeKit أم SQL Server Always On {#faq-safekit-or-sql-server-always-on}

### متى يكون SQL Server Always On خيارًا أفضل من SafeKit؟ {#when-is-sql-server-always-on-a-better-choice-than-safekit}

**عندما تحتاج إلى نسخ متماثلة ثانوية قابلة للقراءة، أو إلى أكثر من نسختين من قواعد البيانات، أو إلى أسرع تحويل لقاعدة البيانات.** تدعم مجموعات التوفر Always On في إصدار Enterprise النسخ المتماثلة الثانوية القابلة للقراءة وعدة نسخ متماثلة ثانوية، ولا يغيّر التحويل سوى دور قاعدة بيانات ثانوية متزامنة مسبقًا، بينما يعيد SafeKit تشغيل SQL Server على الخادم الثانوي. ويُعد SafeKit أنسب لإصداري Express و Standard، أو عندما يجب حماية المثيل بأكمله ومجلدات التطبيق الأخرى، أو عندما تريد تجنب مجموعة تجاوز الفشل في Windows والاعتماد على مجال وشاهد النصاب.

Microsoft و SQL Server و Windows Server علامات تجارية لشركة Microsoft Corporation.

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}