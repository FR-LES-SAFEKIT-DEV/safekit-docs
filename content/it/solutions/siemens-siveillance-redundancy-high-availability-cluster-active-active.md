---
title: "Ridondanza per Siemens Siveillance Suite con failover automatico"
canonical: "https://safekit.eviden.com/it/solutions/siemens-siveillance-redundancy-high-availability-cluster-active-active/"
description: "Alta disponibilità per la suite Siemens Siveillance: SafeKit replica le macchine virtuali Hyper-V tra due server attivi con failover automatico."
category: "solutions"
lang: "it"
topics: "SafeKit: cluster Hyper-V a 2 nodi senza SAN, Come funziona il cluster Hyper-V SafeKit?, Limitazioni SafeKit High Availability, Confronto: SafeKit e clustering Hyper-V nativo, Video guida: configurare un cluster Hyper-V SafeKit, Come implementa SafeKit un cluster di alta disponibilità per Siemens Siveillance senza SAN?, SafeKit una soluzione riconosciuta sul mercato della sicurezza"
hashpart: "safekit-hyperv-tco, safekit-hyperv-ha-how-it-works, safekit-ha-limitations, safekit-hyperv-ha-comparison, videoguide-safekit-hyperv-cluster, safekit-hyperv-ha-cluster, safekit-a-recognized-solution-on-the-security-market"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 25 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "Sala di controllo della videosorveglianza protetta da SafeKit: parete video e telecamere connesse a due server ridondanti con replica in tempo reale"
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

# Ridondanza per Siemens Siveillance Suite con failover automatico {#siemens-siveillance-suite-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Alta disponibilità per la suite Siemens Siveillance: SafeKit replica le macchine virtuali Hyper-V tra due server attivi con failover automatico.

Esplora la soluzione e i dettagli di configurazione qui sotto.

</div>

![Sala di controllo della videosorveglianza protetta da SafeKit: parete video e telecamere connesse a due server ridondanti con replica in tempo reale](/images/en/safekit-high-availability-solutions-vms.webp)

</div>


{{%  insert-safekit-hyperv-solution-mirror-it app="Siemens Siveillance"  %}}
 

### Note {#notes}

  * Per Siveillance VMS e i server di registrazione, utilizzare il meccanismo di failover integrato e non SafeKit. I registratori possono essere eseguiti a livello host su entrambi i server fisici, o in 2 macchine virtuali su entrambi i server fisici (non replicati da SafeKit).
  * Esiste un’altra soluzione per **💡 [Siemens Siveillance VMS](</it/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/>)** a livello di applicazione che può funzionare in qualsiasi infrastruttura (server fisici, qualsiasi hypervisor incluso **VMware**...).



{{%  insert-safekit-siemens-license-it app="Siemens Desigo CC"  %}}

{{%  insert-safekit-security-case-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}