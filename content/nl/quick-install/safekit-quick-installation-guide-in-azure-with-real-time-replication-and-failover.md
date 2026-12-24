---
title: "Azure: SafeKit installeren voor hoge beschikbaarheid (mirror.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-in-azure-with-real-time-replication-and-failover/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module mirror.safe in Azure voor realtime replicatie en failover tussen twee virtuele Windows- of Linux-machines."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor Azure, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/Azure mirror, Installatie van de SafeKit/Azure mirror op Windows en Linux (mirror.safe), Stapsgewijze configuratie van de SafeKit/Azure mirror, Demonstratie van de SafeKit mirror"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-mirror-solution, installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe, step-by-step-configuration-of-the-safekit--azure-mirror-solution, demonstration-of-the-safekit-mirror-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 39 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "Hoge beschikbaarheid in de cloud met SafeKit: twee servers in twee cloudbeschikbaarheidszones met realtime replicatie en failover"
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

# Azure: SafeKit installeren voor hoge beschikbaarheid (mirror.safe) {#install-safekit-for-azure-high-availability-mirrorsafe}

<div class="hero">

<div class="hero-copy">

Stapsgewijze handleiding: installeer de SafeKit-module mirror.safe in Azure voor realtime replicatie en failover tussen twee virtuele Windows- of Linux-machines.

Volg de onderstaande stappen om SafeKit voor uw cloudomgeving te configureren.

</div>

![Hoge beschikbaarheid in de cloud met SafeKit: twee servers in twee cloudbeschikbaarheidszones met realtime replicatie en failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Azure: SafeKit installeren voor hoge beschikbaarheid (mirror.safe)](/images/nl/safekit-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-mirror-guide-nl app="Azure" mod="mirror"  %}}
 

## Overzicht van de SafeKit/Azure mirror {#overview-of-the-safekit--azure-mirror-solution}

De oplossing wordt hier beschreven: **💡 [Microsoft Azure hoge beschikbaarheid: synchrone replicatie en failover SafeKit](</nl/solutions/azure-high-availability-cluster-synchronous-replication-failover/>)**.

## Installatie van de SafeKit/Azure mirror op Windows en Linux (mirror.safe) {#installation-of-the-safekit--azure-mirror-solution-on-windows-and-linux-mirrorsafe}

### Configuratie van de Microsoft Azure load balancer {#configuration-of-the-microsoft-azure-load-balancer}

De load balancer moet worden geconfigureerd als u een virtueel IP-adres wilt implementeren.  
En de load balancer moet zo worden geconfigureerd dat deze periodiek gezondheidspakketten naar de knooppunten stuurt.  
Hiervoor biedt SafeKit een gezondheidscontrole die binnen de knooppunten wordt uitgevoerd en die

  * geeft OK terug wanneer de status van de mirror-module PRIM (groen) of ALONE (groen) is
  * geeft NIET GEVONDEN terug in alle andere staten


U moet de Microsoft Azure load balancer configureren met:

  * HTTP-protocol
  * poort 9010, de SafeKit-webserverpoort
  * URL /var/modules/mirror/ready.txt (als mirror de modenaam is die u later gaat implementeren)


Raadpleeg [de configuratie van de Microsoft Azure load balancer](<https://learn.microsoft.com/en-us/azure/load-balancer/>) voor meer informatie. 


⚠️ Configureer geen virtueel IP-adres in stap 4 van de stapsgewijze configuratie hieronder. Het virtuele IP-adres is al ingesteld in de Microsoft Azure load balancer. Het instellen van een virtueel IP-adres in stap 4 is alleen nuttig voor on-premise configuratie.

### Configuratie van de netwerkbeveiliging van Microsoft Azure {#configuration-of-the-microsoft-azure-network-security}

De netwerkbeveiliging moet zo worden geconfigureerd dat communicatie voor de volgende protocollen en poorten mogelijk is:

  * UDP - 4800 voor de safeadmin-service (tussen SafeKit knooppunten)
  * UDP - 8888 voor de heartbeat van de module (tussen SafeKit knooppunten)
  * TCP – 5600 voor de module voor realtime bestandsreplicatie (tussen SafeKit knooppunten)
  * TCP – 9010 voor de statuscontrole van de loadbalancer en voor de SafeKit webconsole die in de http-modus draait
  * TCP – 9001 om de https-modus voor de console te configureren
  * TCP – 9453 voor de SafeKit webconsole die in https-modus draait



{{%  insert-safekit-installation-package-windows-nl app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-nl app="" mod="mirror"  %}}
 

Opmerking: de generieke **mirror.safe** -module die u gaat configureren, wordt meegeleverd in het pakket.

## Stapsgewijze configuratie van de SafeKit/Azure mirror {#step-by-step-configuration-of-the-safekit--azure-mirror-solution}


{{%  insert-safekit-82-configuration-nl app="Windows" mod="mirror"  %}}
 

## Demonstratie van de SafeKit mirror {#demonstration-of-the-safekit-mirror-solution}


{{%  insert-safekit-mirror-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}