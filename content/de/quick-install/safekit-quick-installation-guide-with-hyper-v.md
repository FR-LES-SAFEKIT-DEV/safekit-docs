---
title: "SafeKit installieren: Hochverfügbarkeit für Hyper-V (hyperv.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "Schritt-für-Schritt-Anleitung: Installieren Sie das SafeKit hyperv.safe-Modul für Hochverfügbarkeit auf VM-Ebene mit Hyper-V-VM-Replikation und Failover."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Hyper-V, Einschränkungen der SafeKit-Hochverfügbarkeit, Übersicht über die SafeKit/Hyper-V Lösung, Installation der SafeKit/Hyper-V Lösung unter Windows (hyperv.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Hyper-V Lösung, Demonstration der SafeKit/Hyper-V Lösung"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 40 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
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
---

# SafeKit installieren: Hochverfügbarkeit für Hyper-V (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul hyperv.safe für Hochverfügbarkeit auf VM-Ebene, mit Replikation und Failover von Hyper-V-VMs zwischen zwei Servern.

</div>

![Hochverfügbarkeit virtueller Maschinen mit SafeKit: virtuelle Maschinen werden zwischen zwei Hypervisor-Hosts repliziert und nach einem Ausfall auf dem zweiten Host neu gestartet](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit installieren: Hochverfügbarkeit für Hyper-V (hyperv.safe)](/images/de/safekit-vm-repli-720-720-install.svg "w:512")

Um mehrere virtuelle Maschinen in einem Aktiv-aktiv-Cluster zu betreiben, stellen Sie das Modul **hyperv.safe** mehrmals unter verschiedenen Namen bereit, ein Modul pro virtueller Maschine. Wenden Sie diese Installationsanleitung für jedes Modul einmal an, mit dem Namen der virtuellen Maschine. Anschließend können Sie für jedes Modul den primären Server wählen, um die Last auf beide Server zu verteilen.

![SafeKit-Hyper-V-Aktiv-aktiv-Cluster: VM 1 ist auf Server 1 primär und VM 2 auf Server 2, jeweils in Echtzeit auf den anderen Server repliziert](/images/de/safekit-hyperv-active-active-720-720.svg "w:512")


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