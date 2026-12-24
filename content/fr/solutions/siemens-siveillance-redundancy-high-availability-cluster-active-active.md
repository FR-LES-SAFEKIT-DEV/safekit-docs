---
title: "Redondance Siemens Siveillance Suite avec basculement automatique"
canonical: "https://safekit.eviden.com/fr/solutions/siemens-siveillance-redundancy-high-availability-cluster-active-active/"
description: "Haute disponibilité pour la suite Siemens Siveillance : SafeKit réplique les machines virtuelles Hyper-V entre deux serveurs actifs avec basculement automatique."
category: "solutions"
lang: "fr"
topics: "SafeKit : cluster Hyper-V à 2 nœuds sans SAN, Comment fonctionne le cluster Hyper-V SafeKit ?, Limitations de la haute disponibilité SafeKit, Comparaison : SafeKit et le clustering Hyper-V natif, Guide vidéo : configurer un cluster Hyper-V SafeKit, Comment SafeKit met-il en œuvre un cluster de haute disponibilité pour Siemens Siveillance sans SAN ?, SafeKit une solution reconnue sur le marché de la sécurité"
hashpart: "safekit-hyperv-tco, safekit-hyperv-ha-how-it-works, safekit-ha-limitations, safekit-hyperv-ha-comparison, videoguide-safekit-hyperv-cluster, safekit-hyperv-ha-cluster, safekit-a-recognized-solution-on-the-security-market"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 32 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "Salle de contrôle de vidéosurveillance protégée par SafeKit : mur d’images et caméras connectés à deux serveurs redondants avec réplication en temps réel"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Siemens Siveillance"]
videos:
  - id: "foo6YKg5Dmw"
    name: "SafeKit HA: 5-Minute Hyper-V Cluster Deployment"
    description: "SafeKit demonstration. Deploy and manage a Hyper-V cluster with real-time replication of entire virtual machines and automatic failover.0:00 Deploy and manag..."
    uploadDate: "2026-02-26"
    duration: 315
---

# Redondance Siemens Siveillance Suite avec basculement automatique {#siemens-siveillance-suite-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Haute disponibilité pour la suite Siemens Siveillance : SafeKit réplique les machines virtuelles Hyper-V entre deux serveurs actifs avec basculement automatique.

Découvrez ci-dessous la solution et les détails de configuration.

</div>

![Salle de contrôle de vidéosurveillance protégée par SafeKit : mur d’images et caméras connectés à deux serveurs redondants avec réplication en temps réel](/images/en/safekit-high-availability-solutions-vms.webp)

</div>


{{%  insert-safekit-hyperv-solution-mirror-fr app="Siemens Siveillance"  %}}
 

### Notes {#notes}

  * Pour Siveillance VMS et les serveurs d’enregistrement, utilisez le mécanisme de basculement intégré et non SafeKit. Les enregistreurs peuvent être exécutés au niveau de l’hôte sur les deux serveurs physiques, ou dans 2 machines virtuelles sur les deux serveurs physiques (non répliquées par SafeKit).
  * Une autre solution existe pour **💡 [Siemens Siveillance VMS](</fr/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/>)** au niveau de l’application, qui peut fonctionner dans n’importe quelle infrastructure (serveurs physiques, n’importe quel hyperviseur, y compris **VMware**...).



{{%  insert-safekit-siemens-license-fr app="Siemens Desigo CC"  %}}

{{%  insert-safekit-security-case-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}