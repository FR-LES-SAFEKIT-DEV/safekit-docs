---
title: "التوافر العالي في السحابة دون فقدان البيانات"
canonical: "https://safekit.eviden.com/ar/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "التوفر العالي في أي سحابة مع SafeKit: نسخ متزامن وتجاوز فشل تلقائي بين جهازين افتراضيين Windows أو Linux، دون قرص سحابي مشترك."
category: "solutions"
lang: "ar"
topics: "توافر عالٍ بدون مشاركة لـ السحابة: بدون قرص مشترك ودون فقدان البيانات, كيف تعمل مجموعة mirror من SafeKit لـ السحابة؟, قيود التوافر العالي في SafeKit, مقارنة: SafeKit مقابل حلول HA/DR السحابية الأصلية, دليل الفيديو: تكوين مجموعة SafeKit mirror HA, الأسئلة الشائعة: كيف ينفذ SafeKit مجموعة توافر عالٍ بدون مشاركة لـ السحابة؟, خيارات HA وDR الأصلية حسب مزود السحابة"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 27 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "التوافر العالي السحابي مع SafeKit: خادمان في منطقتي توافر سحابيتين مع النسخ المتماثل في الوقت الحقيقي والتبديل عند الفشل"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# التوافر العالي في السحابة دون فقدان البيانات {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

التوفر العالي في أي سحابة مع SafeKit: نسخ متزامن وتجاوز فشل تلقائي بين جهازين افتراضيين Windows أو Linux، دون قرص سحابي مشترك.

استكشف الحلول وتفاصيل الإعداد أدناه.

</div>

![التوافر العالي السحابي مع SafeKit: خادمان في منطقتي توافر سحابيتين مع النسخ المتماثل في الوقت الحقيقي والتبديل عند الفشل](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-ar app="Cloud" guide="/ar/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/ar/safekit-cloud-app-1024.svg"  %}}

## خيارات HA وDR الأصلية حسب مزود السحابة {#native-ha-dr-options-by-cloud-provider}

يوفر كل مزود سحابي مكونات أصلية للتعافي من الكوارث ولتكرار البيانات بين مناطق التوافر:

الحاجة | Azure | AWS | Google Cloud  
---|---|---|---  
التعافي غير المتزامن من الكوارث | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
قرص منسوخ بشكل متزامن بين المناطق | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
تخزين الملفات عبر عدة مناطق | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (إقليمي)  
عنوان IP الافتراضي | Azure Load Balancer | Network Load Balancer (أو جدول التوجيه) | Internal passthrough Network Load Balancer  

تنسخ هذه المكونات البيانات أو تنقل عنوان IP، لكنها لا تكتشف عطل التطبيق. لا يزال عليك نقل القرص وإعادة تشغيل التطبيق وإعادة توجيه عنوان IP الافتراضي. ينفذ **SafeKit** هذه الخطوات الثلاث بالطريقة نفسها على كل السحابات وفي الموقع. راجع الصفحات المخصصة لـ [Azure](</ar/solutions/azure-high-availability-cluster-synchronous-replication-failover/>) و[AWS](</ar/solutions/aws-high-availability-cluster-synchronous-replication-failover/>) و[Google Cloud](</ar/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>).

{{%  insert-safekit-hub-ar  %}}

{{%  insert-safekit-4-buttons-ar  %}}