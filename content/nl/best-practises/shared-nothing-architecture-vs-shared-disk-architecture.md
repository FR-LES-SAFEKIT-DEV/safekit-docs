---
title: "Shared-nothing- versus shared-disk-architectuur"
canonical: "https://safekit.eviden.com/nl/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "Shared-nothing- of shared-disk-clusters: SafeKit vergeleken met Windows-failoverclustering, Pacemaker, Veritas InfoScale en NEC EXPRESSCLUSTER."
category: "best-practises"
lang: "nl"
topics: "Shared-nothing-architectuur versus architectuur met gedeelde schijf voor high-availability-clusters, Shared-nothing-architectuur versus architectuur met gedeelde schijf: voor- en nadelen, FAQ: shared-nothing-cluster of cluster met gedeelde schijf"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "Shared-nothingarchitectuur met gerepliceerde lokale schijven tegenover shared-diskarchitectuur met één schijfarray"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Kan SafeKit een failovercluster met gedeelde schijf zoals Windows Server Failover Clustering of Pacemaker vervangen?", "answer": "**Ja, voor een applicatie die op twee servers draait en waarvan de gegevens kunnen worden gerepliceerd.** Windows Server Failover Clustering, Pacemaker en Veritas InfoScale steunen voor de applicatiegegevens doorgaans op een gedeelde schijfarray (SAN) of op een apart product voor schijfreplicatie. SafeKit repliceert de mappen van de applicatie in realtime tussen de lokale schijven van twee standaardservers en combineert failover, een virtueel IP-adres en bewaking van de applicatie in één product, zonder SAN en zonder quorumschijf. Een cluster met gedeelde schijf blijft relevant wanneer er al een SAN aanwezig is en een IT-team zeer grote databases beheert."}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
---

# Shared-nothing- versus shared-disk-architectuur {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

Shared-nothing- vs. shared-disk-architectuur voor hoge beschikbaarheid: hoe SafeKit data tussen servers repliceert om SAN-kosten te vermijden en failover te vereenvoudigen.

</div>

![Shared-nothingarchitectuur met gerepliceerde lokale schijven tegenover shared-diskarchitectuur met één schijfarray](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![SafeKit-shared-nothing-architectuur met gerepliceerde lokale opslag vergeleken met een shared-diskcluster](/images/nl/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## Shared-nothing-architectuur versus architectuur met gedeelde schijf voor high-availability-clusters {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### Overzicht {#overview}

Dit artikel vergelijkt twee architecturen voor clusters met hoge beschikbaarheid: de shared-nothing-architectuur en de architectuur met gedeelde schijf. Het legt de voor- en nadelen ervan uit. Het behandelt hardwarebeperkingen, de impact op de organisatie van applicatiegegevens, de hersteltijd en de eenvoud van de implementatie.


De onderstaande vergelijkingstabellen beschrijven de verschillen tussen een architectuur met gedeelde schijf en SafeKit. Dit softwareclusterproduct implementeert een shared-nothing-architectuur.

### Wat is een architectuur met gedeelde schijf? {#what-is-a-shared-disk-architecture}

Een architectuur met gedeelde schijf is gebaseerd op twee servers die een schijf delen. In geval van hardware- of softwarefouten wordt de toepassing automatisch opnieuw gestart op de andere server. Microsoft-failoverclustering is een voorbeeld van een architectuur met gedeelde schijf. Zie [Hardwarevereisten voor failoverclustering](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>) voor meer informatie.

Andere veelgebruikte failoverclusters met gedeelde schijf zijn Pacemaker-clusters zoals Red Hat Enterprise Linux High Availability en SUSE Linux Enterprise High Availability, Veritas InfoScale, NEC EXPRESSCLUSTER X en VMware vSphere HA met gedeelde datastores. Serverfabrikanten zoals Dell documenteren ook PowerEdge-clusterconfiguraties die hun servers en gedeelde opslagarrays combineren met Microsoft-failoverclustering. Zie voor de hoge beschikbaarheid van volledige virtuele machines [VM-HA versus applicatie-HA](</nl/best-practises/vm-ha-vs-application-ha/>).

De meeste van deze producten bieden ook een optie voor schijfreplicatie zonder gedeelde opslag:

Product | Configuratie met gedeelde schijf | Optie voor schijfreplicatie
---|---|---
Windows Server Failover Clustering | SAN of Cluster Shared Volumes | Storage Replica, Storage Spaces Direct of SIOS DataKeeper Cluster Edition
Pacemaker | Gedeelde LVM-volumes of GFS2 | DRBD
Veritas InfoScale | Gedeelde schijfgroepen | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | Schijfresources op een gedeelde schijf | Spiegelschijfresources, of hybride schijfresources die een gedeelde schijf naar een andere locatie spiegelen

Deze opties repliceren gegevens op blokniveau. De verschillen met de bestandsreplicatie op byteniveau van SafeKit worden uitgelegd in [Bestandsreplicatie op byteniveau versus schijfreplicatie op blokniveau](</nl/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>).

Deze architectuur heeft doorgaans hardwarebeperkingen: specifieke externe gedeelde opslag, specifieke kaarten in de servers en specifieke switches tussen de servers en de gedeelde opslag.

Een architectuur met gedeelde schijf heeft een grote invloed op de organisatie van applicatiegegevens. Alle applicatiegegevens moeten zich op de gedeelde schijf bevinden, zodat de applicatie opnieuw kan worden gestart na een failover.

Bovendien wordt bij een failover doorgaans een procedure voor het herstellen van het bestandssysteem op de gedeelde schijf uitgevoerd. Dit verlengt de hersteldoelstelling (RTO).

Tot slot is de oplossing niet eenvoudig te configureren. Er zijn hardwarevaardigheden vereist om de specifieke hardware te configureren. Er zijn ook applicatievaardigheden vereist om applicatiegegevens op de gedeelde schijf te plaatsen.

### Wat is een shared-nothing-architectuur? {#what-is-a-shared-nothing-architecture-}

Een shared-nothing-architectuur is gebaseerd op twee servers die gegevens in realtime repliceren. In geval van hardware- of softwarefouten wordt de toepassing automatisch opnieuw gestart op de andere server. SafeKit is een voorbeeld van een shared-nothing-architectuur.

Er zijn twee soorten gegevensreplicatie: bestandsreplicatie op byteniveau en schijfreplicatie op blokniveau. Zie [Bestandsreplicatie op byteniveau versus schijfreplicatie op blokniveau](</nl/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>) voor meer informatie. In dit artikel wordt bestandsreplicatie op byteniveau behandeld, omdat dit veel voordelen heeft ten opzichte van schijfreplicatie op blokniveau.

De shared-nothing-architectuur kent geen hardwarebeperkingen. De servers kunnen fysiek of virtueel zijn, met elk type schijforganisatie. Realtime bestandsreplicatie verloopt via het standaardnetwerk tussen de servers. [Synchrone replicatie](</nl/best-practises/synchronous-replication-vs-asynchronous-replication/>) garandeert nul gegevensverlies.

Deze architectuur heeft geen invloed op de organisatie van applicatiegegevens. Realtime bestandsreplicatie werkt bijvoorbeeld zelfs als de applicatiegegevens zich op de systeemschijf bevinden.

In het geval van een failover wordt de hersteltijd (RTO) teruggebracht tot de herstarttijd van de toepassing. De toepassing wordt opnieuw gestart op de gerepliceerde bestanden van de secundaire server.

Tot slot is de oplossing zeer eenvoudig te configureren. U hoeft alleen de paden van de te repliceren mappen te configureren.

## Shared-nothing-architectuur versus architectuur met gedeelde schijf: voor- en nadelen {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-nl  %}}

## FAQ: shared-nothing-cluster of cluster met gedeelde schijf {#faq-shared-nothing-vs-shared-disk-cluster}

### Kan SafeKit een failovercluster met gedeelde schijf zoals Windows Server Failover Clustering of Pacemaker vervangen? {#can-safekit-replace-a-shared-disk-failover-cluster}

**Ja, voor een applicatie die op twee servers draait en waarvan de gegevens kunnen worden gerepliceerd.** Windows Server Failover Clustering, Pacemaker en Veritas InfoScale steunen voor de applicatiegegevens doorgaans op een gedeelde schijfarray (SAN) of op een apart product voor schijfreplicatie. SafeKit repliceert de mappen van de applicatie in realtime tussen de lokale schijven van twee standaardservers en combineert failover, een virtueel IP-adres en bewaking van de applicatie in één product, zonder SAN en zonder quorumschijf. Een cluster met gedeelde schijf blijft relevant wanneer er al een SAN aanwezig is en een IT-team zeer grote databases beheert.

Microsoft en Windows Server zijn handelsmerken van Microsoft Corporation. Red Hat is een handelsmerk van Red Hat, Inc. SUSE is een handelsmerk van SUSE LLC. Veritas en InfoScale zijn handelsmerken van hun respectieve eigenaars. VMware en vSphere zijn handelsmerken van Broadcom Inc. DRBD is een handelsmerk van LINBIT. EXPRESSCLUSTER is een handelsmerk van NEC Corporation. Dell en PowerEdge zijn handelsmerken van Dell Inc. SIOS DataKeeper is een handelsmerk van SIOS Technology Corp.


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}