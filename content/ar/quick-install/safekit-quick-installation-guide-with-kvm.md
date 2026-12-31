---
title: "تثبيت SafeKit للتوافر العالي لـ KVM (kvm.safe)"
canonical: "https://safekit.eviden.com/ar/quick-install/safekit-quick-installation-guide-with-kvm/"
description: "دليل خطوة بخطوة: تثبيت وحدة SafeKit kvm.safe للتوفر العالي على مستوى الأجهزة الافتراضية، مع نسخ أجهزة KVM الافتراضية وتجاوز فشلها على Linux."
category: "quick-install"
lang: "ar"
topics: "دليل التثبيت السريع KVM عالي التوفر, قيود التوافر العالي في SafeKit, نظرة عامة على حل SafeKit/KVM, تثبيت حل SafeKit/KVM على Linux (kvm.safe), إعداد حل SafeKit/KVM خطوة بخطوة, عرض حل عالي التوافر على مستوى الجهاز الظاهري"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--kvm-solution, installation-of-the-safekit--kvm-solution-on-linux-kvmsafe, step-by-step-configuration-of-the-safekit--kvm-solution, demonstration-of-a-vm-level-high-availability-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 33 expressions"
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
---

# تثبيت SafeKit للتوافر العالي لـ KVM (kvm.safe) {#install-safekit-for-kvm-high-availability-kvmsafe}

<div class="hero">

<div class="hero-copy">

دليل خطوة بخطوة: تثبيت وحدة SafeKit kvm.safe للتوفر العالي على مستوى الأجهزة الافتراضية، مع نسخ أجهزة KVM الافتراضية وتجاوز فشلها على Linux.

</div>

![التوافر العالي للآلات الافتراضية مع SafeKit: نسخ الآلات الافتراضية بين مضيفي hypervisor وإعادة تشغيلها على المضيف الثاني بعد حدوث عطل](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![تثبيت SafeKit للتوافر العالي لـ KVM (kvm.safe)](/images/ar/safekit-kvm-repli-720-720-install.svg "w:512")

لتشغيل عدة أجهزة افتراضية في مجموعة نشط-نشط، انشر الوحدة **kvm.safe** عدة مرات بأسماء مختلفة، وحدة لكل جهاز افتراضي. طبّق دليل التثبيت هذا مرة واحدة لكل وحدة، مع اسم الجهاز الافتراضي. يمكنك بعد ذلك اختيار الخادم الأساسي لكل وحدة لتوزيع الحمل بين الخادمين.

![مجموعة SafeKit KVM نشط-نشط: الجهاز الافتراضي 1 أساسي على الخادم 1 والجهاز الافتراضي 2 على الخادم 2، وكل منهما منسوخ في الوقت الفعلي على الخادم الآخر](/images/ar/safekit-kvm-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-ar app="KVM" mod="kvm"  %}}
 

## نظرة عامة على حل SafeKit/KVM {#overview-of-the-safekit--kvm-solution}

الحل موضح هنا: **💡 [توفير توافر عالٍ بسيط Linux KVM بدون تخزين مشترك](</ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)**

## تثبيت حل SafeKit/KVM على Linux (kvm.safe) {#installation-of-the-safekit--kvm-solution-on-linux-kvmsafe}

### المتطلبات الأساسية {#prerequisites}

  * تم تثبيت KVM على عقدتي Linux.
  * التطبيقات الهامة المثبتة داخل جهاز افتراضي واحد أو أكثر.
  * الحد الأقصى 32 جهازًا افتراضيًا لكل مضيف KVM.
  * يقتصر إجمالي البيانات المكررة على بضعة تيرابايتات — فإذا تجاوزت ذلك، يصبح وقت إعادة المزامنة كبيرًا.
  * الحد الأدنى لسرعة الاتصال البيني بين العُقد هو 1 جيجابت/ثانية (يوصى بسرعة 10 جيجابت/ثانية لإعادة مزامنة أسرع).
  * يتطلب تجاوز فشل بروتوكول الإنترنت (IP) وجود كلتا العقدتين على نفس LAN) أو LAN الموسعة (L2) — لا تدعم الشبكات الموجهة من الطبقة الثالثة (L3) (باستثناء [موازنات التحميل السحابية](</ar/resources/safekit-user-guide-82/#Cloud>) 🛠️).



{{%  insert-safekit-installation-package-linux-ar app="KVM" mod="kvm"  %}}

{{%  insert-safekit-82-installation-module-linux-ar app="KVM" mod="kvm"  %}}
 

## إعداد حل SafeKit/KVM خطوة بخطوة {#step-by-step-configuration-of-the-safekit--kvm-solution}


{{%  insert-safekit-82-kvm-configuration-ar app="KVM" mod="kvm"  %}}
 

## عرض حل عالي التوافر على مستوى الجهاز الظاهري {#demonstration-of-a-vm-level-high-availability-solution}


{{%  insert-safekit-hyperv-video-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}