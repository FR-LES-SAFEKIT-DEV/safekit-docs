---
title: "SafeKit installieren: Hochverfügbarkeit für Azure (mirror.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-in-azure-with-real-time-replication-and-failover/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul mirror.safe in Azure für Echtzeit-Replikation und Failover zwischen zwei Windows- oder Linux-VMs."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für Azure, Einschränkungen SafeKit Hochverfügbarkeit, Übersicht über die SafeKit/Azure mirror, Installation der SafeKit/Azure mirror unter Windows und Linux (mirror.safe), Schritt-für-Schritt-Konfiguration der SafeKit/Azure mirror, Demonstration der SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-mirror-solution, installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--azure-mirror-solution, demonstration-of-the-safekit-mirror-solution"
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
  - id: "T_6PsS4f9OQ"
    name: "SafeKit HA: SQL Cluster in a Few Minutes"
    description: "In this demonstration, we will show how SafeKit's mirror cluster works using the example of Microsoft SQL Server. The product's real-time replication and aut..."
    uploadDate: "2026-02-26"
    duration: 528
---

# SafeKit installieren: Hochverfügbarkeit für Azure (mirror.safe) {#install-safekit-for-azure-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul mirror.safe in Azure für Echtzeit-Replikation und Failover zwischen zwei Windows- oder Linux-VMs.

Befolgen Sie die folgenden Schritte, um SafeKit für Ihre Cloud-Umgebung zu konfigurieren.

</div>

![Cloud-Hochverfügbarkeit mit SafeKit: zwei Server in zwei Cloud-Verfügbarkeitszonen mit Echtzeitreplikation und Failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![SafeKit installieren: Hochverfügbarkeit für Azure (mirror.safe)](/images/de/safekit-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-de app="Azure" mod="mirror"  %}}
 

## Übersicht über die SafeKit/Azure mirror {#overview-of-the-safekit--azure-mirror-solution}

Die Lösung wird hier beschrieben: **💡 [Microsoft Azure Hochverfügbarkeit: SafeKit synchrone Replikation & Failover](</de/solutions/azure-high-availability-cluster-synchronous-replication-failover/>)**.

## Installation der SafeKit/Azure mirror unter Windows und Linux (mirror.safe) {#installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe}

### Konfiguration des Microsoft Azure Load Balancer {#configuration-of-the-microsoft-azure-load-balancer}

Der Load Balancer muss konfiguriert werden, wenn Sie eine virtuelle IP-Adresse implementieren möchten.  
Und der Load Balancer muss so konfiguriert sein, dass er regelmäßig Statuspakete an die Knoten sendet.  
Dafür bietet SafeKit einen Health-Check, der innerhalb der Knoten ausgeführt wird und der

  * gibt OK zurück, wenn der Status des Mirror-Modul PRIM (grün) oder ALONE (grün) ist
  * Gibt in allen anderen Bundesstaaten NICHT GEFUNDEN zurück


Sie müssen den Microsoft Azure Load Balancer mit folgenden Einstellungen konfigurieren:

  * HTTP-Protokoll
  * Port 9010, der SafeKit Webserver-Port
  * URL /var/modules/mirror/ready.txt (wenn mirror der Modulname ist, den Sie später bereitstellen werden)


Weitere Informationen finden Sie [unter Konfiguration des Microsoft Azure Load Balancer](<https://learn.microsoft.com/en-us/azure/load-balancer/>). 


⚠️ Konfigurieren Sie in Schritt 4 der nachstehenden Schritt-für-Schritt-Konfiguration keine virtuelle IP-Adresse. Die virtuelle IP-Adresse ist bereits im Microsoft Azure Load Balancer festgelegt. Das Festlegen einer virtuellen IP-Adresse in Schritt 4 ist nur für die lokale Konfiguration nützlich.

### Konfiguration der Netzwerksicherheit von Microsoft Azure {#configuration-of-the-microsoft-azure-network-security}

Die Netzwerksicherheit muss so konfiguriert werden, dass die Kommunikation für die folgenden Protokolle und Ports ermöglicht wird:

  * UDP – 4800 für den SafeAdmin-Dienst (zwischen SafeKit Knoten)
  * UDP – 8888 für den Modul-Heartbeat (zwischen SafeKit Knoten)
  * TCP – 5600 für das Modul zur Echtzeit-Dateireplikation (zwischen SafeKit-Knoten)
  * TCP – 9010 für die Zustandsprüfung des Load-Balancers und für die SafeKit-Webkonsole, die im HTTP-Modus ausgeführt wird
  * TCP – 9001 zur Konfiguration des HTTPS-Modus für die Konsole
  * TCP – 9453 für die SafeKit-Webkonsole im HTTPS-Modus



{{%  insert-safekit-installation-package-windows-de app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-de app="" mod="mirror"  %}}
 

Hinweis: Das generische Modul **mirror.safe**, das Sie konfigurieren werden, wird im Paket mitgeliefert.

## Schritt-für-Schritt-Konfiguration der SafeKit/Azure mirror {#step-by-step-configuration-of-the-safekit--azure-mirror-solution}


{{%  insert-safekit-82-configuration-de app="Windows" mod="mirror"  %}}
 

## Demonstration der SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}