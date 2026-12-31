---
title: "Installa SafeKit per l’alta disponibilità di KVM (kvm.safe)"
canonical: "https://safekit.eviden.com/it/quick-install/safekit-quick-installation-guide-with-kvm/"
description: "Guida passo passo: installa il modulo SafeKit kvm.safe per l’alta disponibilità a livello di VM, con replica e failover delle macchine virtuali KVM su Linux."
category: "quick-install"
lang: "it"
topics: "Guida rapida all’installazione ad alta disponibilità per KVM, Limiti dell’alta disponibilità di SafeKit, Panoramica della soluzione SafeKit/KVM, Installazione della soluzione SafeKit/KVM su Linux (kvm.safe), Configurazione passo-passo della soluzione SafeKit/KVM, Dimostrazione di una soluzione di alta disponibilità a livello di VM"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--kvm-solution, installation-of-the-safekit--kvm-solution-on-linux-kvmsafe, step-by-step-configuration-of-the-safekit--kvm-solution, demonstration-of-a-vm-level-high-availability-solution"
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
---

# Installa SafeKit per l’alta disponibilità di KVM (kvm.safe) {#install-safekit-for-kvm-high-availability-kvmsafe}

<div class="hero">

<div class="hero-copy">

Guida passo passo: installa il modulo SafeKit kvm.safe per l’alta disponibilità a livello di VM, con replica e failover delle macchine virtuali KVM su Linux.

</div>

![Alta disponibilità delle macchine virtuali con SafeKit: macchine virtuali replicate tra due host hypervisor e riavviate sul secondo host dopo un guasto](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Installa SafeKit per l’alta disponibilità di KVM (kvm.safe)](/images/it/safekit-kvm-repli-720-720-install.svg "w:512")

Per eseguire più macchine virtuali in un cluster active-active, distribuisci il modulo **kvm.safe** più volte con nomi diversi, un modulo per ogni macchina virtuale. Applica questa guida di installazione una volta per ogni modulo, con il nome della macchina virtuale. Puoi quindi scegliere il server primario di ogni modulo per ripartire il carico tra i due server.

![Cluster KVM active-active SafeKit: la VM 1 è primaria sul server 1 e la VM 2 sul server 2, ciascuna replicata in tempo reale sull’altro server](/images/it/safekit-kvm-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-it app="KVM" mod="kvm"  %}}
 

## Panoramica della soluzione SafeKit/KVM {#overview-of-the-safekit--kvm-solution}

La soluzione è descritta qui: **💡 [Alta disponibilità KVM Linux semplice senza storage condiviso](</it/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)**

## Installazione della soluzione SafeKit/KVM su Linux (kvm.safe) {#installation-of-the-safekit--kvm-solution-on-linux-kvmsafe}

### Prerequisiti {#prerequisites}

  * KVM installato su 2 nodi Linux.
  * Applicazioni critiche installate all’interno di una o più macchine virtuali.
  * Massimo 32 macchine virtuali per host KVM.
  * I dati totali replicati sono limitati a pochi terabyte; oltre questa soglia, il tempo di risincronizzazione diventa significativo.
  * Interconnessione minima di 1 Gb/s tra i nodi (10 Gb/s consigliati per una risincronizzazione più rapida).
  * Il failover IP richiede che entrambi i nodi si trovino sulla stessa LAN o LAN estesa (L2); le reti L3 instradate non sono supportate (eccetto con [i bilanciatori del carico cloud](</it/resources/safekit-user-guide-82/#Cloud>) 🛠️).



{{%  insert-safekit-installation-package-linux-it app="KVM" mod="kvm"  %}}

{{%  insert-safekit-82-installation-module-linux-it app="KVM" mod="kvm"  %}}
 

## Configurazione passo-passo della soluzione SafeKit/KVM {#step-by-step-configuration-of-the-safekit--kvm-solution}


{{%  insert-safekit-82-kvm-configuration-it app="KVM" mod="kvm"  %}}
 

## Dimostrazione di una soluzione di alta disponibilità a livello di VM {#demonstration-of-a-vm-level-high-availability-solution}


{{%  insert-safekit-hyperv-video-it  %}}

{{%  insert-safekit-hub-it  %}}

{{%  insert-safekit-4-buttons-it  %}}