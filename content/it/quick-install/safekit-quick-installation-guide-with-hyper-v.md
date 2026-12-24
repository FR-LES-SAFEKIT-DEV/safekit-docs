---
title: "Installa SafeKit per l’alta disponibilità di Hyper-V (hyperv.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "Guida passo passo: installa il modulo SafeKit hyperv.safe per l’alta disponibilità a livello di VM, con replica e failover delle VM Hyper-V tra due server."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per Hyper-V, Limitazioni SafeKit High Availability, Panoramica della soluzione SafeKit/Hyper-V, Installazione della soluzione SafeKit/Hyper-V su Windows (hyperv.safe), Configurazione passo-passo della soluzione SafeKit/Hyper-V, Dimostrazione della soluzione SafeKit/Hyper-V"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Alta disponibilità delle macchine virtuali con SafeKit: macchine virtuali replicate tra due host hypervisor e riavviate sul secondo host dopo un guasto"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "foo6YKg5Dmw"
    name: "SafeKit HA: 5-Minute Hyper-V Cluster Deployment"
    description: "SafeKit demonstration. Deploy and manage a Hyper-V cluster with real-time replication of entire virtual machines and automatic failover.0:00 Deploy and manag..."
    uploadDate: "2026-02-26"
    duration: 315
---

# Installa SafeKit per l’alta disponibilità di Hyper-V (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit hyperv.safe per l’alta disponibilità a livello di VM, con replica e failover delle VM Hyper-V tra due server.

</div>

![Alta disponibilità delle macchine virtuali con SafeKit: macchine virtuali replicate tra due host hypervisor e riavviate sul secondo host dopo un guasto](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Installa SafeKit per l’alta disponibilità di Hyper-V (hyperv.safe)](/images/it/safekit-vm-repli-720-720-install.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="Hyper-V" mod="hyperv"  %}}
 

## Panoramica della soluzione SafeKit/Hyper-V {#overview-of-the-safekit--hyper-v-solution}

La soluzione è descritta qui: **💡 [Semplice alta disponibilità Hyper-V senza storage condiviso (SAN)](</it/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Installazione della soluzione SafeKit/Hyper-V su Windows (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### Prerequisiti {#prerequisites}

  * Ruolo Hyper-V installato su 2 nodi Windows (integrato gratuitamente in tutte le versioni Windows, inclusa Windows per PC).
  * Applicazioni critiche installate all’interno di una o più macchine virtuali.
  * Massimo 32 macchine virtuali per host Hyper-V.
  * I dati totali replicati sono limitati a pochi terabyte; oltre questa soglia, il tempo di risincronizzazione diventa significativo.
  * Interconnessione minima di 1 Gb/s tra i nodi (10 Gb/s consigliati per una risincronizzazione più rapida).
  * Il failover IP richiede che entrambi i nodi si trovino sulla stessa LAN o LAN estesa (L2); le reti L3 instradate non sono supportate (eccetto con [i bilanciatori del carico cloud](</it/resources/safekit-user-guide-82/#Cloud>) 🛠️).



{{%  insert-safekit-siemens-license-it  %}}

{{%  insert-safekit-installation-package-windows-it app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-it app="Hyper-V" mod="hyperv"  %}}
 

## Configurazione passo-passo della soluzione SafeKit/Hyper-V {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-it app="Hyper-V" mod="hyperv"  %}}
 

## Dimostrazione della soluzione SafeKit/Hyper-V {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}