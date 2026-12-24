---
title: "Apache: SafeKit installeren voor load balancing (apachefarm.safe)"
canonical: "https://safekit.eviden.com/nl/quick-install/safekit-quick-installation-guide-with-network-load-balancing-and-failover/"
description: "Stapsgewijze handleiding: installeer de SafeKit-module apache_farm.safe op Windows of Linux voor netwerkloadbalancing en failover van Apache-webservers."
category: "quick-install"
lang: "nl"
topics: "Snelinstallatiegids voor hoge beschikbaarheid voor Apache, Beperkingen SafeKit High Availability, Overzicht van de SafeKit/Apache-oplossing, Installatie van de SafeKit/Apache-oplossing op Windows en Linux (apachefarm.safe), Stapsgewijze configuratie van de SafeKit/Apache-oplossing, Demonstratie van de SafeKit farm"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--apache-solution, installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe, step-by-step-configuration-of-the-safekit--apache-solution, demonstration-of-the-safekit-farm-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 39 expressions"
image: "/images/en/safekit-high-availability-solutions-web.jpg"
display_image: "/images/en/safekit-high-availability-solutions-web.webp"
image_alt: "Webserverfarm met SafeKit: internetverkeer verdeeld over vier webservers die gebruikers op al hun apparaten bedienen"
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

# Apache: SafeKit installeren voor load balancing (apache_farm.safe) {#install-safekit-for-apache-load-balancing-apache_farmsafe}

<div class="hero">

<div class="hero-copy">

Stapsgewijze handleiding: installeer de SafeKit-module apache_farm.safe op Windows of Linux voor netwerkloadbalancing en failover van Apache-webservers.

</div>

![Webserverfarm met SafeKit: internetverkeer verdeeld over vier webservers die gebruikers op al hun apparaten bedienen](/images/en/safekit-high-availability-solutions-web.webp)

</div>

![Apache: SafeKit installeren voor load balancing (apachefarm.safe)](/images/nl/safekit-farm-apache-1024-install.svg "w:512")


{{%  insert-safekit-farm-guide-nl app="Apache" mod="apache_farm"  %}}
 

## Overzicht van de SafeKit/Apache-oplossing {#overview-of-the-safekit--apache-solution}

De oplossing wordt hier beschreven: **💡 [SafeKit: alles-in-één software Apache taakverdeling en hoge beschikbaarheid](</nl/solutions/apache-load-balancing-failover-2/>)**.

## Installatie van de SafeKit/Apache-oplossing op Windows en Linux (apache_farm.safe) {#installation-of-the-safekit--apache-solution-on-windows-and-linux-apache_farmsafe}

### Vereisten {#prerequisites}

  * U moet Apache op 2 of meer knooppunten (virtuele machines of fysieke servers) hebben geïnstalleerd.



{{%  insert-safekit-installation-package-windows-nl app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-windows-nl app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-installation-package-linux-nl app="Apache" mod="apache_farm"  %}}

{{%  insert-safekit-82-installation-module-linux-nl app="Apache" mod="apache_farm"  %}}
 

## Stapsgewijze configuratie van de SafeKit/Apache-oplossing {#step-by-step-configuration-of-the-safekit--apache-solution}


{{%  insert-safekit-82-farm-configuration-nl app="Apache" mod="apache_farm"  %}}
 

## Demonstratie van de SafeKit <span class="notranslate farm-term" translate="no">farm</span> {#demonstration-of-the-safekit-farm-solution}


{{%  insert-safekit-farm-video-nl  %}}

{{%  insert-safekit-hub-nl app="Microsoft SQL Server mirror"  %}}

{{%  insert-safekit-4-buttons-nl  %}}