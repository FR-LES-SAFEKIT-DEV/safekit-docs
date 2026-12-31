---
title: "Hyper-V: SafeKit installeren voor hoge beschikbaarheid (hyperv.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "Stapsgewijze handleiding: installeer de SafeKit hyperv.safe module voor hoge beschikbaarheid op VM-niveau, met Hyper-V VM-replicatie en failover."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor Hyper-V, Beperkingen van de hoge beschikbaarheid van SafeKit, Overzicht van de SafeKit/Hyper-V oplossing, Installatie van de SafeKit/Hyper-V oplossing op Windows (hyperv.safe), Stapsgewijze configuratie van de SafeKit/Hyper-V oplossing, Demonstratie van de SafeKit/Hyper-V oplossing"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 39 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Hoge beschikbaarheid van virtuele machines met SafeKit: virtuele machines worden tussen twee hypervisorhosts gerepliceerd en na een storing op de tweede host herstart"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Hyper-V: SafeKit installeren voor hoge beschikbaarheid (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

Stapsgewijze handleiding: installeer de SafeKit-module hyperv.safe voor hoge beschikbaarheid op VM-niveau, met replicatie en failover van Hyper-V-VM's tussen twee servers.

</div>

![Hoge beschikbaarheid van virtuele machines met SafeKit: virtuele machines worden tussen twee hypervisorhosts gerepliceerd en na een storing op de tweede host herstart](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Hyper-V: SafeKit installeren voor hoge beschikbaarheid (hyperv.safe)](/images/nl/safekit-vm-repli-720-720-install.svg "w:512")

Om meerdere virtuele machines in een actief-actief-cluster te draaien, implementeert u de module **hyperv.safe** meerdere keren onder verschillende namen, één module per virtuele machine. Pas deze installatiehandleiding één keer toe voor elke module, met de naam van de virtuele machine. Daarna kunt u per module de primaire server kiezen om de belasting over de twee servers te verdelen.

![SafeKit Hyper-V actief-actief-cluster: VM 1 is primair op server 1 en VM 2 op server 2, elk in realtime gerepliceerd naar de andere server](/images/nl/safekit-hyperv-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-nl app="Hyper-V" mod="hyperv"  %}}
 

## Overzicht van de SafeKit/Hyper-V oplossing {#overview-of-the-safekit--hyper-v-solution}

De oplossing wordt hier beschreven: **💡 [Eenvoudige Hyper-V hoge beschikbaarheid zonder gedeelde opslag (SAN)](</nl/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Installatie van de SafeKit/Hyper-V oplossing op Windows (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### Vereisten {#prerequisites}

  * Hyper-V-rol is geïnstalleerd op 2 Windows knooppunten (gratis ingebed in alle Windows versies, inclusief Windows voor pc).
  * Kritieke toepassingen die in een of meer virtuele machines zijn geïnstalleerd.
  * Maximaal 32 virtuele machines per Hyper-V host.
  * De totale gerepliceerde gegevens zijn beperkt tot een paar terabytes; daarboven wordt de resynchronisatietijd aanzienlijk.
  * Minimale interconnectie tussen knooppunten van 1 Gb/s (10 Gb/s aanbevolen voor snellere resynchronisatie).
  * IP-failover vereist dat beide knooppunten zich in hetzelfde LAN of uitgebreide LAN (L2) bevinden — gerouteerde L3-netwerken worden niet ondersteund (behalve met 🛠️ [cloud load balancers](</nl/resources/safekit-user-guide-82/#Cloud>)).



{{%  insert-safekit-siemens-license-nl  %}}

{{%  insert-safekit-installation-package-windows-nl app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-nl app="Hyper-V" mod="hyperv"  %}}
 

## Stapsgewijze configuratie van de SafeKit/Hyper-V oplossing {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-nl app="Hyper-V" mod="hyperv"  %}}
 

## Demonstratie van de SafeKit/Hyper-V oplossing {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}