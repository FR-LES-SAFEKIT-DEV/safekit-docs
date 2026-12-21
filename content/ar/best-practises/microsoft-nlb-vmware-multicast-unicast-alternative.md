---
title: "موازنة الأحمال باستخدام Microsoft NLB وبديل SafeKit"
canonical: "https://safekit.eviden.com/ar/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "قد تتطلب موازنة الأحمال باستخدام Microsoft NLB إعدادات خاصة للمبدّلات أو الموجّهات. لا يحتاج SafeKit إليها ضمن شبكة الطبقة 2 وشبكة IP الفرعية نفسيهما."
category: "best-practises"
lang: "ar"
topics: "وضع البث المتعدد في Microsoft NLB, البث المتعدد مع IGMP في Microsoft NLB, وضع البث الأحادي في Microsoft NLB, البديل باستخدام SafeKit, كيف يعمل عنقود farm من SafeKit لنظام Windows؟"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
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
---

# موازنة الأحمال باستخدام Microsoft NLB وبديل SafeKit {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

قد تتطلب موازنة الأحمال باستخدام Microsoft NLB إعدادات خاصة للمبدّلات أو الموجّهات. لا يحتاج SafeKit إليها ضمن شبكة الطبقة 2 وشبكة IP الفرعية نفسيهما.

</div>

![يتطلب Microsoft NLB مسؤول شبكة لتهيئة الموجّه، بينما يوازن عنقود SafeKit farm حركة المرور بين ثلاثة خوادم دون إعداد الشبكة](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![مقارنة متطلبات إعداد شبكة Microsoft NLB بموازنة الأحمال باستخدام SafeKit ضمن شبكة الطبقة 2 نفسها](/images/ar/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

يوزّع Microsoft Network Load Balancing ‏(NLB) حركة المرور الواردة بين خوادم Windows عبر عنوان IP افتراضي مشترك. ويدعم ثلاثة أوضاع تشغيل: **البث الأحادي** و**البث المتعدد** و**البث المتعدد مع IGMP**. لكل وضع متطلبات شبكة مختلفة، سواء كانت الخوادم فعلية أم افتراضية. وبحسب الوضع والبنية التحتية للشبكة، يتطلب NLB إعداداً خاصاً للمبدّلات أو الموجّهات. في المقابل، لا يتطلب SafeKit إعداداً خاصاً للمبدّلات أو الموجّهات، شريطة أن تشترك جميع خوادم العنقود في شبكة الطبقة 2 وشبكة IP الفرعية نفسيهما.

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

{{%  insert-safekit-farm-ar app="Windows"  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}