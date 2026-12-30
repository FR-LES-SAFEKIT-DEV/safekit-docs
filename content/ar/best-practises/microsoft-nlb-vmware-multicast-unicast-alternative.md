---
title: "موازنة الأحمال باستخدام Microsoft NLB وبديل SafeKit"
canonical: "https://safekit.eviden.com/ar/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "أصبح Microsoft NLB مهملًا: مقارنة SafeKit مع SLB و HAProxy و NGINX و Keepalived وموازنات التحميل المادية، دون إعدادات للمحولات."
category: "best-practises"
lang: "ar"
topics: "وضع البث المتعدد في Microsoft NLB, البث المتعدد مع IGMP في Microsoft NLB, وضع البث الأحادي في Microsoft NLB, البديل باستخدام SafeKit, مقارنة حلول موازنة التحميل, كيف تعمل مجموعة farm من SafeKit لـ Windows؟, الأسئلة الشائعة: بدائل Microsoft NLB"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, load-balancing-solutions-compared, safekit-farm-cluster, faq-microsoft-nlb-alternatives"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "يتطلب Microsoft NLB مسؤول شبكة لتهيئة الموجّه، بينما يوازن عنقود SafeKit farm حركة المرور بين ثلاثة خوادم دون إعداد الشبكة"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "أصبح Microsoft NLB مهملًا: ما هي البدائل؟", "answer": "**تقترح Microsoft استخدام Software Load Balancer (SLB)، الذي يتطلب بنية شبكات معرّفة بالبرمجيات (SDN).** أصبح NLB مهملًا في Windows Server: فهو لا يزال مضمّنًا ومدعومًا، لكنه لم يعد قيد التطوير وقد يُزال في إصدار مستقبلي. وتضع البدائل الأخرى طبقة موازنة تحميل مخصصة أمام الخوادم: خوادم وكيل عكسي مثل HAProxy أو NGINX أو Linux Virtual Server، مع Keepalived لعنوان IP الافتراضي، أو موازنات التحميل المادية أو السحابية. ويحافظ SafeKit على بنية NLB: إذ تتقاسم مرشحات الشبكة على خوادم التطبيقات حركة مرور عنوان IP افتراضي، دون خادم إضافي لموازنة التحميل ودون تكوين خاص للمحولات أو الموجّهات على شبكة الطبقة 2 نفسها والشبكة الفرعية IP نفسها. ويعمل SafeKit على Windows و Linux، ويعيد أيضًا تشغيل التطبيق عند اكتشاف عطل."}]
schemaMentions: [{"name": "Microsoft Network Load Balancing", "maker": "Microsoft"}, {"name": "Microsoft Software Load Balancer", "maker": "Microsoft"}, {"name": "HAProxy", "maker": "HAProxy Technologies"}, {"name": "Keepalived", "maker": "Keepalived project"}, {"name": "NGINX", "maker": "F5"}, {"name": "F5 BIG-IP", "maker": "F5", "type": "Product"}, {"name": "NetScaler ADC", "maker": "Cloud Software Group", "type": "Product"}, {"name": "Progress Kemp LoadMaster", "maker": "Progress Software", "type": "Product"}, {"name": "Azure Load Balancer", "maker": "Microsoft"}, {"name": "AWS Network Load Balancer", "maker": "Amazon Web Services"}]
---

# موازنة الأحمال باستخدام Microsoft NLB وبديل SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

قد تتطلب موازنة الأحمال باستخدام Microsoft NLB إعدادات خاصة للمبدّلات أو الموجّهات. لا يحتاج SafeKit إليها ضمن شبكة الطبقة 2 وشبكة IP الفرعية نفسيهما. مع SafeKit، كما مع Microsoft NLB، تتقاسم خوادم التطبيقات نفسها حركة مرور عنوان IP الافتراضي: لا حاجة إلى أي خادم إضافي لموازنة التحميل.

</div>

![يتطلب Microsoft NLB مسؤول شبكة لتهيئة الموجّه، بينما يوازن عنقود SafeKit farm حركة المرور بين ثلاثة خوادم دون إعداد الشبكة](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![مقارنة متطلبات إعداد شبكة Microsoft NLB بموازنة الأحمال باستخدام SafeKit ضمن شبكة الطبقة 2 نفسها](/images/ar/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

يوزّع Microsoft Network Load Balancing ‏(NLB) حركة المرور الواردة بين خوادم Windows عبر عنوان IP افتراضي مشترك. ويدعم ثلاثة أوضاع تشغيل: **البث الأحادي** و**البث المتعدد** و**البث المتعدد مع IGMP**. لكل وضع متطلبات شبكة مختلفة، سواء كانت الخوادم فعلية أم افتراضية. وبحسب الوضع والبنية التحتية للشبكة، يتطلب NLB إعداداً خاصاً للمبدّلات أو الموجّهات. في المقابل، لا يتطلب SafeKit إعداداً خاصاً للمبدّلات أو الموجّهات، شريطة أن تشترك جميع خوادم العنقود في شبكة الطبقة 2 وشبكة IP الفرعية نفسيهما.

لم تعد Microsoft تطوّر NLB: فهي مدرجة كميزة مهملة في [الميزات التي أُزيلت أو لم تعد قيد التطوير في Windows Server](<https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server>)، مع اقتراح Software Load Balancer (SLB) الخاص بالشبكات المعرّفة بالبرمجيات (SDN) كبديل. ولا تزال الميزة المهملة مضمّنة في Windows Server ومدعومة، لكن قد تُزال في إصدار مستقبلي.

## وضع البث المتعدد في Microsoft NLB {#microsoft-nlb-multicast-mode}

في وضع البث المتعدد، يربط NLB عنوان IP الافتراضي للعنقود بعنوان MAC للبث المتعدد. ويحتفظ كل خادم بعنوان MAC الخاص بمحوّل الشبكة لديه.

يجب إعداد البنية التحتية للشبكة لإيصال حركة المرور إلى كل عقدة في العنقود:

  * **إدخال ARP ثابت:** على الموجّه أو مبدّل الطبقة 3 الذي يوجّه حركة المرور إلى عنوان IP الافتراضي، اربط عنوان IP هذا بعنوان MAC للبث المتعدد الخاص بـ NLB.
  * **إدخالات تمرير MAC ثابتة:** على المبدّلات، اربط عنوان MAC للبث المتعدد بالمنافذ المؤدية إلى عقد العنقود. وبالنسبة للخوادم الافتراضية، ضمّن وصلات الربط الصاعدة لمضيفات المحاكاة الافتراضية المعنية.

تربط إدخالات ARP عناوين IP بعناوين MAC، بينما تربط إدخالات تمرير MAC عناوين MAC بمنافذ المبدّلات. وهما إعدادان مختلفان. ودون الإعداد المناسب، قد تُغرق المبدّلات منافذ غير ضرورية بحركة المرور أو تُسقط الحزم.

## البث المتعدد مع IGMP في Microsoft NLB {#microsoft-nlb-igmp-multicast-mode}

في وضع البث المتعدد مع IGMP، تعلن عقد NLB عضويتها في مجموعة بث متعدد. ويمكن للمبدّلات التي تدعم **IGMP snooping** استخدام هذه الإعلانات لتحديد المنافذ التي تحتاج إلى حركة مرور العنقود، بدلاً من الاعتماد على إدخالات تمرير MAC ثابتة تُعدّ يدوياً.

يتطلب هذا الوضع معدات شبكة متوافقة وبيئة IGMP مُعدّة بشكل صحيح. وهو لا يلغي تلقائياً جميع متطلبات ARP أو التوجيه: راجع إرشادات الشركة المصنّعة للمبدّلات والموجّهات.

## وضع البث الأحادي في Microsoft NLB {#microsoft-nlb-unicast-mode}

في وضع البث الأحادي، يستبدل NLB عنوان MAC لكل محوّل شبكة متصل بالعنقود بعنوان MAC مشترك للعنقود.

يسهل إعداد هذا الوضع، لكن المبدّلات لا تستطيع تعلّم منفذ وجهة واحد لحركة مرور العنقود بالطريقة المعتادة. ولذلك قد تمرّر حركة المرور هذه إلى عدة منافذ. وقد يستهلك **إغراق البث الأحادي (unicast flooding)** هذا عرض نطاق خارج العنقود. ويمكن لشبكة VLAN مخصّصة الحدّ من تأثيره.

في البيئات الافتراضية، يجب أن يدعم المبدّل الافتراضي أيضاً سلوك عناوين MAC الذي يتطلبه NLB. وتعتمد الإعدادات الإضافية على برنامج المحاكاة الافتراضية؛ فعلى سبيل المثال، يتطلب Hyper-V انتحال عنوان MAC لهذا الإعداد.

للاطلاع على متطلبات الأوضاع الثلاثة، راجع مستند Microsoft [إعداد البنية التحتية للشبكة لدعم وضع تشغيل NLB](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>).

## البديل باستخدام SafeKit {#alternative-with-safekit}

يوفّر SafeKit موازنة أحمال الشبكة برمجياً وتجاوز الفشل تلقائياً عبر [عنوان IP افتراضي](</ar/best-practises/how-a-virtual-ip-address-works/>). ويعمل التطبيق على عدة خوادم، وتوزّع مرشّحات الشبكة على هذه الخوادم الاتصالات الواردة.

بخلاف وضع البث المتعدد في Microsoft NLB، لا يتطلب SafeKit إعداد البث المتعدد أو إدخالات ARP ثابتة للعنقود. وهذا يبسّط النشر على البنى التحتية الفعلية والافتراضية المدعومة.

يتطلب SafeKit أن تكون جميع خوادم العنقود ضمن شبكة الطبقة 2 وشبكة IP الفرعية نفسيهما: شبكة LAN، أو شبكة VLAN ممتدة بين مواقع بعيدة. ولا يتطلب إعداداً خاصاً للمبدّلات أو الموجّهات.

راجع [اختبار عنوان IP الافتراضي لعنقود farm من SafeKit](</ar/best-practises/test-load-balancing-vip-farm/>) للتحقق من توزيع الاتصالات وإعادة توجيه حركة عنوان IP الافتراضي عند تغيير خادم التوزيع.

## مقارنة حلول موازنة التحميل {#load-balancing-solutions-compared}

يوزع Microsoft NLB و SafeKit الحمل على خوادم التطبيقات نفسها. أما الحلول الأخرى فتستخدم طبقة موازنة تحميل مخصصة أمام خوادم التطبيقات:

| الحل | البنية | المتطلبات الرئيسية |
|---|---|---|
| Microsoft Network Load Balancing (NLB) | مرشح شبكة على كل خادم تطبيقات، Windows فقط | إعدادات للمحولات أو الموجّهات حسب الوضع: إدخالات ARP وإعادة توجيه MAC ثابتة، أو IGMP snooping، أو الإغراق أحادي البث (unicast flooding). مهمل في Windows Server |
| عنقود farm من SafeKit | مرشح شبكة على كل خادم تطبيقات، Windows و Linux | خوادم على شبكة الطبقة 2 نفسها والشبكة الفرعية IP نفسها، دون تكوين خاص للمحولات أو الموجّهات |
| Microsoft Software Load Balancer (SLB) | أجهزة افتراضية لتعدد الإرسال (MUX) تستقبل حركة مرور عنوان IP الافتراضي | بنية SDN مع Network Controller، وموجّهات تتعلم عناوين IP الافتراضية من أجهزة MUX عبر BGP |
| HAProxy أو NGINX مع Keepalived | خوادم وكيل عكسي أمام خوادم التطبيقات | عادةً خادمان إضافيان لموازنة التحميل. وينقل Keepalived (VRRP) عنوان IP الافتراضي بينهما |
| Linux Virtual Server (LVS/IPVS) مع Keepalived | موازنة التحميل في الطبقة 4 داخل نواة Linux لخوادم التوجيه (director) | عادةً خادما توجيه، مع Keepalived (VRRP) لعنوان IP الافتراضي |
| موازنات التحميل المادية مثل F5 BIG-IP أو NetScaler ADC أو Kemp LoadMaster | أجهزة مخصصة تُنشر عادةً في أزواج احتياطية | راجع [التجميع البرمجي مقابل التجميع المادي](</ar/best-practises/clustering-software-vs-hardware-clustering/>) |
| موازنات التحميل السحابية مثل Azure Load Balancer أو AWS Network Load Balancer | خدمة مُدارة من مزود الخدمة السحابية | متاحة فقط على المنصة السحابية المعنية |


{{%  insert-safekit-farm-ar app="Windows"  %}}

## الأسئلة الشائعة: بدائل Microsoft NLB {#faq-microsoft-nlb-alternatives}

### أصبح Microsoft NLB مهملًا: ما هي البدائل؟ {#microsoft-nlb-is-deprecated-what-are-the-alternatives}

**تقترح Microsoft استخدام Software Load Balancer (SLB)، الذي يتطلب بنية شبكات معرّفة بالبرمجيات (SDN).** أصبح NLB مهملًا في Windows Server: فهو لا يزال مضمّنًا ومدعومًا، لكنه لم يعد قيد التطوير وقد يُزال في إصدار مستقبلي. وتضع البدائل الأخرى طبقة موازنة تحميل مخصصة أمام الخوادم: خوادم وكيل عكسي مثل HAProxy أو NGINX أو Linux Virtual Server، مع Keepalived لعنوان IP الافتراضي، أو موازنات التحميل المادية أو السحابية. ويحافظ SafeKit على بنية NLB: إذ تتقاسم مرشحات الشبكة على خوادم التطبيقات حركة مرور عنوان IP افتراضي، دون خادم إضافي لموازنة التحميل ودون تكوين خاص للمحولات أو الموجّهات على شبكة الطبقة 2 نفسها والشبكة الفرعية IP نفسها. ويعمل SafeKit على Windows و Linux، ويعيد أيضًا تشغيل التطبيق عند اكتشاف عطل.

Microsoft و Windows Server و Azure علامات تجارية لشركة Microsoft Corporation. و HAProxy علامة تجارية لشركة HAProxy Technologies, LLC. و F5 و BIG-IP و NGINX علامات تجارية لشركة F5, Inc. و NetScaler علامة تجارية لشركة Cloud Software Group, Inc. و Progress و Kemp و LoadMaster علامات تجارية لشركة Progress Software Corporation. و AWS علامة تجارية لشركة Amazon.com, Inc. أو الشركات التابعة لها.

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}