---
title: "مجموعة تجاوز الفشل لـ Linux KVM بدون تخزين مشترك"
canonical: "https://safekit.eviden.com/ar/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "التوفر العالي لـ KVM دون SAN: ينسخ SafeKit أجهزة Linux الافتراضية في الوقت الفعلي بين خادمين ويعيد تشغيلها تلقائيًا عند حدوث عطل."
category: "solutions"
lang: "ar"
topics: "SafeKit: مجموعة KVM من عقدتين بدون SAN, كيف تعمل مجموعة KVM من SafeKit؟, قيود التوافر العالي في SafeKit, مقارنة: SafeKit مقابل التجميع التقليدي, دليل الفيديو: تكوين مجموعة KVM من SafeKit, كيف ينفذ SafeKit مجموعة عالية التوافر لـ التطبيقات الحرجة بدون SAN؟, مقارنة حلول التوافر العالي للأجهزة الافتراضية في السوق"
hashpart: "safekit-kvm-tco, safekit-kvm-ha-how-it-works, safekit-ha-limitations, safekit-kvm-ha-comparison, videoguide-safekit-kvm-cluster, safekit-kvm-ha-cluster, vm-ha-solutions-without-a-san"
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
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}]
---

# مجموعة تجاوز الفشل لـ Linux KVM بدون تخزين مشترك {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

التوفر العالي لـ KVM دون SAN: ينسخ SafeKit أجهزة Linux الافتراضية في الوقت الفعلي بين خادمين ويعيد تشغيلها تلقائيًا عند حدوث عطل.

</div>

![التوافر العالي للآلات الافتراضية مع SafeKit: نسخ الآلات الافتراضية بين مضيفي hypervisor وإعادة تشغيلها على المضيف الثاني بعد حدوث عطل](/images/en/safekit-high-availability-solutions-vm.webp)

</div>


{{%  insert-safekit-kvm-solution-mirror-ar app="التطبيقات الحرجة"  %}}

{{%  insert-safekit-comparison-vm-ha-ar  %}}

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}