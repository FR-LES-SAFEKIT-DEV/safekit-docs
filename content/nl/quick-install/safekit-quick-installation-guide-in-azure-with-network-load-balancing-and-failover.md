---
title: "Azure: SafeKit installeren voor load balancing (farm.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-in-azure-with-network-load-balancing-and-failover/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module farm.safe in Azure, waar deze de applicatiestatus controleert voor de Azure load balancer en de failover afhandelt."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor Azure, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/Azure-oplossing, Installatie van de SafeKit/Azure-oplossing op Windows en Linux (farm.safe), Stapsgewijze configuratie van de SafeKit/Azure-oplossing, Demonstratie van de SafeKit farm"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--azure-solution, installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe, step-by-step-configuration-of-the-safekit--azure-solution, demonstration-of-the-safekit-farm-solution"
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
  - id: "XSMV_eM-jgk"
    name: "SafeKit: Deploying High-Availability Farm Clusters"
    description: "In this demonstration, we will show how SafeKit implements a farm cluster with network load balancing and automatic failover.0:00 Deploy and manage a farm cl..."
    uploadDate: "2026-02-26"
    duration: 304
---

# Azure: SafeKit installeren voor load balancing (farm.safe) {#install-safekit-for-azure-load-balancing-farmsafe}

<div class="hero">

<div class="hero-copy">

Stapsgewijze handleiding: installeer de SafeKit-module farm.safe in Azure, waar deze de applicatiestatus controleert voor de Azure load balancer en de failover afhandelt.

Volg de onderstaande stappen om SafeKit voor uw cloudomgeving te configureren.

</div>

![Hoge beschikbaarheid in de cloud met SafeKit: twee servers in twee cloudbeschikbaarheidszones met realtime replicatie en failover](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>

![Azure: SafeKit installeren voor load balancing (farm.safe)](/images/nl/safekit-farm-azure-app-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-nl app="Azure" mod="farm"  %}}
 

## Overzicht van de SafeKit/Azure-oplossing {#overview-of-the-safekit--azure-solution}

De oplossing wordt hier beschreven: **💡 [SafeKit: Microsoft Azure Load Balancing & Application High Availability <span class="notranslate farm-term" translate="no">farm</span>-cluster](</nl/solutions/azure-load-balancing-cluster-failover/>)**.

## Installatie van de SafeKit/Azure-oplossing op Windows en Linux (farm.safe) {#installation-of-the-safekit--azure-solution-on-windows-and-linux-farmsafe}

### Configuratie van de Microsoft Azure load balancer {#configuration-of-the-microsoft-azure-load-balancer}

De load balancer moet worden geconfigureerd met een virtueel IP-adres.  
En de load balancer moet zo worden geconfigureerd dat deze periodiek gezondheidspakketten naar de knooppunten stuurt.  
Hiervoor biedt SafeKit een gezondheidscontrole die binnen de knooppunten wordt uitgevoerd en die

  * geeft OK terug wanneer de status van de <span class="notranslate farm-term" translate="no">farm</span>-module UP (groen) is
  * geeft NIET GEVONDEN terug in alle andere staten


U moet de Microsoft Azure load balancer configureren met:

  * HTTP-protocol
  * poort 9010, de SafeKit-webserverpoort
  * URL /var/modules/farm/ready.txt (als <span class="notranslate farm-term" translate="no">farm</span> de modenaam is die u later gaat implementeren)


Raadpleeg [de configuratie van de Microsoft Azure load balancer](<https://learn.microsoft.com/en-us/azure/load-balancer/>) voor meer informatie. 


⚠️ Configureer geen virtueel IP-adres en geen load balancing-regels in stap 4 van de stapsgewijze configuratie hieronder. Het virtuele IP-adres en de load balancing-regels zijn al ingesteld in de Microsoft Azure load balancer. Het instellen van een virtueel IP-adres en load balancing-regels in stap 4 is alleen nuttig voor on-premise configuratie.

### Configuratie van de netwerkbeveiliging van Microsoft Azure {#configuration-of-the-microsoft-azure-network-security}

De netwerkbeveiliging moet zo worden geconfigureerd dat communicatie voor de volgende protocollen en poorten mogelijk is:

  * UDP - 4800 voor de safeadmin-service (tussen SafeKit knooppunten)
  * UDP - 4803 voor de heartbeats binnen de <span class="notranslate farm-term" translate="no">farm</span>-module (tussen SafeKit knooppunten)
  * TCP – 9010 voor de statuscontrole van de loadbalancer en voor de SafeKit webconsole die in de http-modus draait
  * TCP – 9001 om de https-modus voor de console te configureren
  * TCP – 9453 voor de SafeKit webconsole die in https-modus draait



{{%  insert-safekit-installation-package-windows-nl app="" mod="mirror"  %}}

{{%  insert-safekit-installation-package-linux-nl app="" mod="mirror"  %}}
 

Opmerking: de generieke **farm.safe** module die u gaat configureren, wordt meegeleverd in het pakket.

## Stapsgewijze configuratie van de SafeKit/Azure-oplossing {#step-by-step-configuration-of-the-safekit--azure-solution}


{{%  insert-safekit-82-farm-configuration-nl app="" mod="farm"  %}}
 

## Demonstratie van de SafeKit <span class="notranslate farm-term" translate="no">farm</span> {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-nl  %}}

{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}