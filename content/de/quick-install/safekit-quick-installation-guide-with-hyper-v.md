---
title: "SafeKit installieren: Hochverfügbarkeit für Hyper-V (hyperv.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul hyperv.safe für Hochverfügbarkeit auf VM-Ebene, mit Replikation und Failover von Hyper-V-VMs zwischen zwei Servern."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Hyper-V, Einschränkungen SafeKit Hochverfügbarkeit, Übersicht über die SafeKit/Hyper-V Lösung, Installation der SafeKit/Hyper-V Lösung unter Windows (hyperv.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Hyper-V Lösung, Demonstration der SafeKit/Hyper-V Lösung"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 40 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Hochverfügbarkeit virtueller Maschinen mit SafeKit: virtuelle Maschinen werden zwischen zwei Hypervisor-Hosts repliziert und nach einem Ausfall auf dem zweiten Host neu gestartet"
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

# SafeKit installieren: Hochverfügbarkeit für Hyper-V (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul hyperv.safe für Hochverfügbarkeit auf VM-Ebene, mit Replikation und Failover von Hyper-V-VMs zwischen zwei Servern.

</div>

![Hochverfügbarkeit virtueller Maschinen mit SafeKit: virtuelle Maschinen werden zwischen zwei Hypervisor-Hosts repliziert und nach einem Ausfall auf dem zweiten Host neu gestartet](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit installieren: Hochverfügbarkeit für Hyper-V (hyperv.safe)](/images/de/safekit-vm-repli-720-720-install.svg "w:512")


{{%  insert-safekit-mirror-guide-de app="Hyper-V" mod="hyperv"  %}}
 

## Übersicht über die SafeKit/Hyper-V Lösung {#overview-of-the-safekit--hyper-v-solution}

Die Lösung wird hier beschrieben: **💡 [Einfache Hyper-V Hochverfügbarkeit ohne Shared Storage (SAN)](</de/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Installation der SafeKit/Hyper-V Lösung unter Windows (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### Voraussetzungen {#prerequisites}

  * Hyper-V Rolle ist auf 2 Windows-Knoten installiert (kostenlos in allen Windows Versionen, einschließlich Windows für PC, enthalten).
  * Kritische Anwendungen, die in einer oder mehreren virtuellen Maschinen installiert sind.
  * Maximal 32 virtuelle Maschinen pro Hyper-V Host.
  * Die Gesamtmenge der replizierten Daten ist auf wenige Terabyte begrenzt – darüber hinaus wird die Resynchronisierungszeit erheblich.
  * Mindestens 1 Gbit/s Interkonnekt zwischen den Knoten (10 Gbit/s für eine schnellere Resynchronisierung empfohlen).
  * Für das IP-Failover müssen sich beide Knoten im selben LAN oder erweiterten LAN (L2) befinden – geroutete L3-Netzwerke werden nicht unterstützt (außer mit 🛠️ [Cloud Load Balancer](</de/resources/safekit-user-guide-82/#Cloud>)).



{{%  insert-safekit-siemens-license-de  %}}

{{%  insert-safekit-installation-package-windows-de app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-de app="Hyper-V" mod="hyperv"  %}}
 

## Schritt-für-Schritt-Konfiguration der SafeKit/Hyper-V Lösung {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-de app="Hyper-V" mod="hyperv"  %}}
 

## Demonstration der SafeKit/Hyper-V Lösung {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}