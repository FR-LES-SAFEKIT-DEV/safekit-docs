---
title: "انقطاع الكهرباء وعزل الشبكة في مجموعة"
canonical: "https://safekit.eviden.com/ar/best-practises/power-outage-and-network-isolation-in-a-cluster/"
description: "كيف تتعامل مجموعة التوافر العالي مع انقطاع التيار الكهربائي وعزل الشبكة: مدقق split-brain SafeKit حماية بياناتك."
category: "best-practises"
lang: "ar"
topics: "ما هي السيناريوهات المختلفة في حالة عزل الشبكة في مجموعة؟, ما هي السيناريوهات المختلفة في حالة انقطاع التيار الكهربائي في مجموعة؟"
hashpart: "isolation, what-are-the-different-scenarios-in-case-of-power-outage-in-a-cluster"
translation: "translate_md 2026-11-20.2 | glossaire 2026-11-20.6 | Translation LLM | 44 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.jpg"
display_image: "/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.webp"
image_alt: "انقطاع الكهرباء في غرفة خوادم وانقطاع اتصال الشبكة بين خادمي عنقود، بينما يواصل الخادم الثاني العمل"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# انقطاع الكهرباء وعزل الشبكة في مجموعة {#power-outages-and-network-isolation-in-a-cluster}

<div class="hero">

<div class="hero-copy">

كيف تتعامل مجموعة التوفر العالي مع انقطاع الكهرباء وعزل الشبكة: يحمي مدقق split-brain وإعادة المزامنة التلقائية في SafeKit بياناتك.

</div>

![انقطاع الكهرباء في غرفة خوادم وانقطاع اتصال الشبكة بين خادمي عنقود، بينما يواصل الخادم الثاني العمل](/images/en/safekit-power-outage-and-network-isolation-in-a-cluster.webp)

</div>

![عنقود SafeKit: تجاوز الفشل بعد انقطاع الكهرباء والحماية من split-brain عند عزل الشبكة](/images/ar/cluster-power-outage-network-isolation.svg "w:512")

{{%  insert-safekit-network-isolation-ar  %}}
 

## ما هي السيناريوهات المختلفة في حالة انقطاع التيار الكهربائي في مجموعة؟ {#what-are-the-different-scenarios-in-case-of-power-outage-in-a-cluster}

في السيناريوهات التالية، تكون العقدة 1 هي العقدة الأساسية في البداية. وتكون العقدة 2 هي العقدة الثانوية في البداية.

### انقطاع التيار الكهربائي عن العقدة الأساسية {#primary-node-power-outage}

عندما يؤدي انقطاع التيار الكهربائي إلى إيقاف العقدة الأساسية فقط:

  * ينتقل SafeKit تلقائيًا إلى العقدة الثانوية. تصبح العقدة 2 هي ALONE وتعيد تشغيل التطبيق.
  * عندما تتم إعادة تشغيل العقدة 1، فإنها تعيد مزامنة البيانات المكررة. ثم تصبح SECOND.
  * إذا لزم الأمر، يمكن للمسؤول تبديل الأدوار الأساسية والثانوية.


### انقطاع التيار الكهربائي عن العقدة الثانوية {#secondary-node-power-outage}

عندما يؤدي انقطاع التيار الكهربائي إلى إيقاف العقدة الثانوية فقط:

  * لا يحدث أي تحويل تلقائي. تصبح العقدة 1 هي ALONE. يستمر التطبيق في العمل على العقدة 1.
  * عندما تتم إعادة تشغيل العقدة 2، فإنها تعيد مزامنة البيانات المكررة. ثم تصبح SECOND.


### انقطاع التيار الكهربائي في كلتا العقدتين - الحالة 1 {#general-power-outage---case-1}

عندما يؤدي انقطاع التيار الكهربائي إلى إيقاف كلتا العقدتين، يكون السلوك الافتراضي كما يلي:

  * تنتقل كلتا العقدتين إلى حالة STOP.
  * عندما تتم إعادة تشغيل العقدة 1، فإنها لا تنتقل إلى حالة ALONE. ولا تعيد تشغيل التطبيق. ولا يمكنها معرفة ما إذا كانت بياناتها محدثة. لذا فإنها تنتقل إلى حالة WAIT وتنتظر إعادة تشغيل العقدة الأخرى.
  * عندما تتم إعادة تشغيل العقدة 2، تعود كلتا العقدتين إلى حالتهما السابقة: PRIM و SECOND.


### انقطاع التيار الكهربائي في كلتا العقدتين - الحالة 2 {#general-power-outage---case-2}

عندما يؤدي انقطاع التيار الكهربائي إلى إيقاف كلتا العقدتين، يكون السلوك مع معلمة `syncdelta` كما يلي:

  * في هذا المثال، تم تعيين `syncdelta` على 10 دقائق في التكوين. يمكن للعقدة أن تبدأ حتى لو كانت بياناتها متأخرة بما يصل إلى 10 دقائق عن آخر مزامنة.
  * عندما تتم إعادة تشغيل العقدة 1 في غضون 10 دقائق من انقطاع التيار الكهربائي، فإنها تنتقل إلى حالة ALONE. وتعيد تشغيل التطبيق.
  * عندما تتم إعادة تشغيل العقدة 2، فإنها تعيد مزامنة البيانات المكررة. ثم تصبح SECOND.
  * ملاحظة: إذا أعيد تشغيل العقدة 2 أولاً، فإنها تصبح ALONE. ثم تصبح العقدة 1 SECOND عند بدء تشغيلها.



{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}