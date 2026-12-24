---
title: "SafeKit installieren: Lastverteilung für AWS (farm.safe)"
canonical: "https://safekit.eviden.com/de/quick-install/safekit-quick-installation-guide-in-aws-with-network-load-balancing-and-failover/"
description: "Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe in AWS: Es prüft den Anwendungszustand für den Load Balancer von AWS und steuert das Failover."
category: "quick-install"
lang: "de"
topics: "Schnellinstallationsanleitung für Hochverfügbarkeit für AWS, Einschränkungen SafeKit Hochverfügbarkeit, Übersicht über die SafeKit/AWS-Lösung, Installation der SafeKit/AWS-Lösung unter Windows und Linux (farm.safe), Schritt-für-Schritt-Konfiguration der SafeKit/AWS-Lösung, Demonstration der SafeKit farm Lösung"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--aws-solution, installation-of-the-safekit--aws-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--aws-solution, demonstration-of-the-safekit-farm-solution"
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

# SafeKit installieren: Lastverteilung für AWS (farm.safe) {#install-safekit-for-aws-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Schritt für Schritt: Installieren Sie das SafeKit-Modul farm.safe in AWS: Es prüft den Anwendungszustand für den Load Balancer von AWS und steuert das Failover.

Befolgen Sie die folgenden Schritte, um SafeKit für Ihre Cloud-Umgebung zu konfigurieren.

</div>

![Cloud-Hochverfügbarkeit mit SafeKit: zwei Server in zwei Cloud-Verfügbarkeitszonen mit Echtzeitreplikation und Failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![SafeKit installieren: Lastverteilung für AWS (farm.safe)](/images/de/safekit-farm-aws-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-de app="AWS" mod="farm"  %}}
 

## Übersicht über die SafeKit/AWS-Lösung {#overview-of-the-safekit--aws-solution}

Die Lösung wird hier beschrieben: **💡 [SafeKit: Amazon AWS Lastausgleich und hochverfügbarer <span class="notranslate farm-term" translate="no">Farm</span>-Cluster](</de/solutions/aws-load-balancing-cluster-failover/>)**.

## Installation der SafeKit/AWS-Lösung unter Windows und Linux (farm.safe) {#installation-of-the-safekit--aws-solution-on-windows-and-linux-farmsafe}

### Konfiguration des Amazon AWS Load Balancer {#configuration-of-the-amazon-aws-load-balancer}

Der Load Balancer muss mit einer virtuellen IP-Adresse konfiguriert werden.  
Und der Load Balancer muss so konfiguriert sein, dass er regelmäßig Statuspakete an die Knoten sendet.  
Dafür bietet SafeKit einen Health-Check, der innerhalb der Knoten ausgeführt wird und der

  * gibt OK zurück, wenn der Status des <span class="notranslate farm-term" translate="no">Farm</span>-Modul UP (grün) ist
  * Gibt in allen anderen Bundesstaaten NICHT GEFUNDEN zurück


Sie müssen den Amazon AWS Load Balancer mit folgenden Einstellungen konfigurieren:

  * HTTP-Protokoll
  * Port 9010, der SafeKit Webserver-Port
  * URL /var/modules/farm/ready.txt (wenn <span class="notranslate farm-term" translate="no">farm</span> der Modulname ist, den Sie später bereitstellen werden)


Weitere Informationen finden Sie [unter Konfiguration des Amazon AWS Load Balancer](<https://aws.amazon.com/elasticloadbalancing/>).


⚠️ Konfigurieren Sie in Schritt 4 der folgenden Schritt-für-Schritt-Konfiguration keine virtuelle IP-Adresse und keine Lastausgleichsregeln. Die virtuelle IP-Adresse und die Lastausgleichsregeln sind bereits im Amazon AWS Load Balancer festgelegt. Das Festlegen einer virtuellen IP-Adresse und von Lastausgleichsregeln in Schritt 4 ist nur für die lokale Konfiguration nützlich.

### Konfiguration der Amazon AWS-Netzwerksicherheit {#configuration-of-the-amazon-aws-network-security}

Die Netzwerksicherheit muss so konfiguriert werden, dass die Kommunikation für die folgenden Protokolle und Ports ermöglicht wird:

  * UDP – 4800 für den SafeAdmin-Dienst (zwischen SafeKit Knoten)
  * UDP – 4803 für den Heartbeat innerhalb des <span class="notranslate farm-term" translate="no">Farm</span>-Modul (zwischen SafeKit Knoten)
  * TCP – 9010 für die Zustandsprüfung des Load-Balancers und für die SafeKit-Webkonsole, die im HTTP-Modus ausgeführt wird
  * TCP – 9001 zur Konfiguration des HTTPS-Modus für die Konsole
  * TCP – 9453 für die SafeKit-Webkonsole im HTTPS-Modus



{{%  insert-safekit-installation-package-windows-de app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-de app="" mod="mirror"  %}}
 

Hinweis: Das generische Modul **farm.safe**, das Sie konfigurieren werden, ist im Paket enthalten.

## Schritt-für-Schritt-Konfiguration der SafeKit/AWS-Lösung {#step-by-step-configuration-of-the-safekit--aws-solution}


{{%  insert-safekit-82-farm-configuration-de app="" mod="farm"  %}}
 

## Demonstration der SafeKit <span class="notranslate farm-term" translate="no">farm</span> Lösung {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-de  %}}

{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}