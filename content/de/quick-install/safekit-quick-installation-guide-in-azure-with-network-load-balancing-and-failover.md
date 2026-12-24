---
title: "SafeKit installieren: Lastverteilung für Azure (farm.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-in-azure-with-network-load-balancing-and-failover/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe in Azure: Es prüft den Anwendungszustand für den Load Balancer von Azure und steuert das Failover."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Azure, Einschränkungen SafeKit Hochverfügbarkeit, Übersicht über die SafeKit/Azure-Lösung, Installation der SafeKit/Azure-Lösung unter Windows und Linux (farm.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Azure-Lösung, Demonstration der SafeKit farm Lösung"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-solution, installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--azure-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 40 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Cloud-Hochverfügbarkeit mit SafeKit: zwei Server in zwei Cloud-Verfügbarkeitszonen mit Echtzeitreplikation und Failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# SafeKit installieren: Lastverteilung für Azure (farm.safe) {#install-safekit-for-azure-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe in Azure: Es prüft den Anwendungszustand für den Load Balancer von Azure und steuert das Failover.

Befolgen Sie die folgenden Schritte, um SafeKit für Ihre Cloud-Umgebung zu konfigurieren.

</div>

![Cloud-Hochverfügbarkeit mit SafeKit: zwei Server in zwei Cloud-Verfügbarkeitszonen mit Echtzeitreplikation und Failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![SafeKit installieren: Lastverteilung für Azure (farm.safe)](/images/de/safekit-farm-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-de app="Azure" mod="farm"  %}}
 

## Übersicht über die SafeKit/Azure-Lösung {#overview-of-the-safekit--azure-solution}

Die Lösung wird hier beschrieben: **💡 [SafeKit: Microsoft Azure Load Balancing & Application High Availability <span class="notranslate farm-term" translate="no">Farm</span>-Cluster](</de/solutions/azure-load-balancing-cluster-failover/>)**.

## Installation der SafeKit/Azure-Lösung unter Windows und Linux (farm.safe) {#installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe}

### Konfiguration des Microsoft Azure Load Balancer {#configuration-of-the-microsoft-azure-load-balancer}

Der Load Balancer muss mit einer virtuellen IP-Adresse konfiguriert werden.  
Und der Load Balancer muss so konfiguriert sein, dass er regelmäßig Statuspakete an die Knoten sendet.  
Dafür bietet SafeKit einen Health-Check, der innerhalb der Knoten ausgeführt wird und der

  * gibt OK zurück, wenn der Status des <span class="notranslate farm-term" translate="no">Farm</span>-Modul UP (grün) ist
  * Gibt in allen anderen Bundesstaaten NICHT GEFUNDEN zurück


Sie müssen den Microsoft Azure Load Balancer mit folgenden Einstellungen konfigurieren:

  * HTTP-Protokoll
  * Port 9010, der SafeKit Webserver-Port
  * URL /var/modules/farm/ready.txt (wenn <span class="notranslate farm-term" translate="no">farm</span> der Modulname ist, den Sie später bereitstellen werden)


Weitere Informationen finden Sie [unter Konfiguration des Microsoft Azure Load Balancer](<https://learn.microsoft.com/en-us/azure/load-balancer/>). 


⚠️ Konfigurieren Sie in Schritt 4 der folgenden Schritt-für-Schritt-Konfiguration keine virtuelle IP-Adresse und keine Lastausgleichsregeln. Die virtuelle IP-Adresse und die Lastausgleichsregeln sind bereits im Microsoft Azure Load Balancer konfiguriert. Das Festlegen einer virtuellen IP-Adresse und von Lastausgleichsregeln in Schritt 4 ist nur für die lokale Konfiguration nützlich.

### Konfiguration der Netzwerksicherheit von Microsoft Azure {#configuration-of-the-microsoft-azure-network-security}

Die Netzwerksicherheit muss so konfiguriert werden, dass die Kommunikation für die folgenden Protokolle und Ports ermöglicht wird:

  * UDP – 4800 für den SafeAdmin-Dienst (zwischen SafeKit Knoten)
  * UDP – 4803 für die Heartbeats innerhalb des <span class="notranslate farm-term" translate="no">Farm</span>-Modul (zwischen SafeKit Knoten)
  * TCP – 9010 für die Zustandsprüfung des Load-Balancers und für die SafeKit-Webkonsole, die im HTTP-Modus ausgeführt wird
  * TCP – 9001 zur Konfiguration des HTTPS-Modus für die Konsole
  * TCP – 9453 für die SafeKit-Webkonsole im HTTPS-Modus



{{%  insert-safekit-installation-package-windows-de app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-de app="" mod="mirror"  %}}
 

Hinweis: Das generische Modul **farm.safe**, das Sie konfigurieren werden, ist im Paket enthalten.

## Schritt-für-Schritt-Konfiguration der SafeKit/Azure-Lösung {#step-by-step-configuration-of-the-safekit--azure-solution}


{{%  insert-safekit-82-farm-configuration-de app="" mod="farm"  %}}
 

## Demonstration der SafeKit <span class="notranslate farm-term" translate="no">farm</span> Lösung {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}