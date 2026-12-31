---
title: "Bestandsreplicatie versus schijfreplicatie voor HA"
canonical: "https://safekit.eviden.com/nl/best-practises/byte-level-file-replication-vs-block-level-disk-replication/"
description: "Bestands- of blokreplicatie: SafeKit vergeleken met DRBD, Storage Replica, SIOS DataKeeper, OpenText (Double-Take), Arcserve RHA en Neverfail."
category: "best-practises"
lang: "nl"
topics: "Bestandsreplicatie op byte-niveau versus schijfreplicatie op blokniveau in een high-availability-cluster, Voor- en nadelen van bestandsreplicatie op byte-niveau versus schijfreplicatie op blokniveau, FAQ: bestandsreplicatie of blokreplicatie"
hashpart: "byte-level-file-replication-vs-block-level-disk-replication-in-a-high-availability-cluster, pros-and-cons-of-byte-level-file-replication-vs-block-level-disk-replication, faq-file-replication-vs-block-replication"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.9 | Translation LLM | 50 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-byte-level-file-replication-vs-block-level-disk-replication.jpg"
display_image: "/images/en/safekit-byte-level-file-replication-vs-block-level-disk-replication.webp"
image_alt: "Bestandsreplicatie op byteniveau tegenover schijfreplicatie op blokniveau in een cluster met hoge beschikbaarheid"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Is SafeKit een alternatief voor DRBD, Storage Replica, SIOS DataKeeper, NEC EXPRESSCLUSTER, Veritas InfoScale, OpenText (Double-Take), Arcserve of Neverfail?", "answer": "**Ja, voor synchrone replicatie en automatische failover tussen twee servers.** DRBD, Storage Replica en SIOS DataKeeper steunen op een aparte clustermanager (Pacemaker, Windows Server Failover Clustering of SIOS LifeKeeper), NEC EXPRESSCLUSTER X en Veritas InfoScale hebben hun eigen clustermanager, en OpenText Availability, Arcserve RHA en Neverfail Continuous repliceren bestanden en nemen bij failover de serveridentiteit over. SafeKit repliceert de mappen van de applicatie op bestandsniveau, zelfs op de systeemschijf, zonder een speciaal volume van dezelfde grootte op elke server, en combineert in hetzelfde product de failover, het virtuele IP-adres en de bewaking van de applicatie, en voert alleen een failover uit naar een server waarvan de gegevens gesynchroniseerd zijn. Replicatie op blokniveau blijft geschikt wanneer een volledig volume ongeacht de inhoud moet worden gerepliceerd, of wanneer de gegevens miljoenen bestanden omvatten."}, {"question": "Hoe wordt split brain afgehandeld bij blokreplicatie en bij SafeKit?", "answer": "**Bij replicatie op blokniveau handelt de clustermanager split brain af.** Een Windows Server Failover Clustering-cluster met twee nodes wordt normaal geconfigureerd met een witness (schijf, bestandsshare of cloud) om het quorum te behouden, en Pacemaker-clusters steunen op fencing of op een quorumapparaat. NEC EXPRESSCLUSTER X lost netwerkpartities op met een ping- of HTTP-doel, of met een witness-server. SafeKit handelt split brain zelf af, zonder derde machine, zonder quorumschijf en zonder speciale heartbeatlijn: na een netwerkisolatie draait de applicatie op één server en blijven de gegevens consistent."}, {"question": "Hoe verhoudt SafeKit zich tot OpenText Availability (Double-Take, Carbonite), Arcserve RHA of Neverfail?", "answer": "**Deze producten repliceren ook bestandswijzigingen op byteniveau en voeren automatisch een failover uit, met andere afwegingen.** OpenText Availability, voorheen Double-Take en daarna Carbonite Availability, en Arcserve RHA repliceren asynchroon op Windows en Linux: de meest recente schrijfbewerkingen die nog niet naar de replicaserver zijn verzonden, kunnen bij een failover verloren gaan. Neverfail Continuous repliceert bestands- en registerwijzigingen en kloont de serveridentiteit, met dezelfde naam en hetzelfde IP-adres op beide servers. Ook SafeKit behoudt met zijn Hyper-V- en KVM-modules (hyperv.safe en kvm.safe) de volledige identiteit van een machine: de hele virtuele machine wordt synchroon gerepliceerd, met het besturingssysteem, de hostnaam, het IP-adres en het Windows-register, en op de andere server opnieuw gestart. Elke virtuele machine draait in een eigen module, zodat beide servers actief kunnen zijn: u kiest welke virtuele machines worden gerepliceerd en op welke server elke machine draait, wat flexibeler is dan een actief/passieve standby-server. SafeKit repliceert de applicatiemappen synchroon op Windows en Linux, zodat een failover geen bevestigde gegevens verliest, en hetzelfde product biedt ook farmclusters met netwerkloadbalancing en actief/actief-mirrorclusters met twee applicatiemodules. Asynchrone replicatieproducten blijven geschikt voor noodherstel over lange afstanden, waar de latentie synchrone replicatie uitsluit."}]
schemaMentions: [{"name": "DRBD", "maker": "LINBIT"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "SIOS DataKeeper", "maker": "SIOS Technology"}, {"name": "SIOS LifeKeeper", "maker": "SIOS Technology"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "Veritas InfoScale Volume Replicator", "maker": "Arctera"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "OpenText Availability", "maker": "OpenText"}, {"name": "Double-Take Availability", "maker": "OpenText"}, {"name": "Arcserve Replication and High Availability", "maker": "Arcserve"}, {"name": "Neverfail Continuous", "maker": "Neverfail"}]
---

# Bestandsreplicatie versus schijfreplicatie voor HA {#file-replication-vs-disk-replication-for-ha}

<div class="hero">

<div class="hero-copy">

Bestandsreplicatie op byteniveau vs. schijfreplicatie op blokniveau: hoe SafeKit alleen gewijzigde data in bestanden repliceert, zonder dataverlies en met snelle failover.

</div>

![Bestandsreplicatie op byteniveau tegenover schijfreplicatie op blokniveau in een cluster met hoge beschikbaarheid](/images/en/safekit-byte-level-file-replication-vs-block-level-disk-replication.webp)

</div>

![Bestandsreplicatie op byte-niveau versus schijfreplicatie op blokniveau](/images/nl/file-replication-vs-disk-replication.svg "w:728")

## Bestandsreplicatie op byte-niveau versus schijfreplicatie op blokniveau in een high-availability-cluster {#byte-level-file-replication-vs-block-level-disk-replication-in-a-high-availability-cluster}

### Overzicht {#overview}

Dit artikel vergelijkt de voor- en nadelen van bestandsreplicatie op byteniveau en schijfreplicatie op blokniveau in een cluster met hoge beschikbaarheid. Er wordt gekeken naar vier criteria: het volume van gerepliceerde gegevens, de impact op de organisatie van applicatiegegevens, de hersteltijd en de eenvoud van de implementatie.


De onderstaande vergelijkingstabel legt de bestandsreplicatie op byteniveau, geïmplementeerd door SafeKit, in detail uit. SafeKit is een softwareproduct voor hoge beschikbaarheid.

Voorbeelden van producten voor schijfreplicatie op blokniveau zijn DRBD op Linux, Microsoft Storage Replica en SIOS DataKeeper op Windows, en NEC EXPRESSCLUSTER (mirrorschijven) en Veritas InfoScale Volume Replicator op Windows en Linux.

Voorbeelden van producten voor bestandsreplicatie op byteniveau met failover zijn SafeKit, OpenText Availability (voorheen Double-Take en daarna Carbonite Availability), Arcserve Replication and High Availability (RHA) en Neverfail Continuous.

### Wat is bestandsreplicatie op byteniveau? {#what-is-byte-level-file-replication}

Bij bestandsreplicatie op byteniveau worden alleen de wijzigingen in bestanden gerepliceerd. Deze technologie wordt gebruikt door de [SafeKit-software voor hoge beschikbaarheid](</nl/>).

Om gegevensverlies bij een storing te voorkomen, vereist een high-availabilitycluster [synchrone replicatie](</nl/best-practises/synchronous-replication-vs-asynchronous-replication/>). Asynchrone replicatie is geschikt voor back-upoplossingen.

Alleen de gegevens die door applicaties in hun bestanden zijn gewijzigd, worden gerepliceerd. Er worden geen extra gegevens gerepliceerd.

Er is geen impact op de gegevensorganisatie van een toepassing. Bestandsreplicatie op byteniveau werkt bijvoorbeeld zelfs als de toepassingsgegevens zich op de systeemschijf bevinden.

In het geval van een failover is de hersteltijd (RTO) alleen de tijd die nodig is om de toepassing opnieuw op te starten op de secundaire server. De toepassing gebruikt de gerepliceerde bestanden.

Tot slot is de oplossing zeer eenvoudig te configureren. U hoeft alleen de paden van de te repliceren mappen te configureren.

### Wat is schijfreplicatie op blokniveau? {#what-is-block-level-disk-replication}

Bij schijfreplicatie op blokniveau worden alle wijzigingen op een schijf gerepliceerd. Deze technologie wordt gebruikt door de [open-source software DRBD](<https://linbit.com/drbd/>).

De gerepliceerde gegevens zijn niet beperkt tot de informatie die door applicaties is gewijzigd. Er worden ook extra gegevens gerepliceerd, zoals de metadata die de schijf beheert. Voorbeelden hiervan zijn de lijst met vrije blokken en de interne informatie van het bestandssysteem.

Dit heeft een grote impact op de organisatie van de applicatiegegevens. Alle gegevens moeten op de gerepliceerde schijf worden opgeslagen. Dit vereist op zijn minst een herconfiguratie van de applicatie. Het is doorgaans onmogelijk als sommige gegevens die moeten worden gerepliceerd zich op de systeemschijf bevinden, omdat elke server zijn eigen systeemschijf moet behouden.

Na een failover moet het bestandssysteem op de gerepliceerde schijf worden hersteld. Deze herstelprocedure verlengt de hersteltijd (RTO).

Tot slot is de oplossing niet eenvoudig te configureren. Het configureren van een speciale schijf met een bestandssysteem vereist specifieke vaardigheden. Het verplaatsen van de applicatiegegevens naar de gerepliceerde schijf vereist ook een goede kennis van de applicatie.

## Voor- en nadelen van bestandsreplicatie op byte-niveau versus schijfreplicatie op blokniveau {#pros-and-cons-of-byte-level-file-replication-vs-block-level-disk-replication}

Criteria | **Cluster met bestandsreplicatie op byteniveau** | **Cluster met schijfreplicatie op blokniveau**  
---|---|---  
Product |  • [SafeKit op Windows en Linux](/nl/)  |  • Producten voor schijfreplicatie, zoals [DRBD](https://linbit.com/drbd/)   
Organisatie van applicatiegegevens |  • Geen invloed op de organisatie van applicatiegegevens met SafeKit. <br> • [U definieert alleen de mappen die in realtime moeten worden gerepliceerd](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/). <br> • Zelfs mappen op de systeemschijf kunnen worden gerepliceerd.  |  • Impact op de organisatie van applicatiegegevens. <br> • De toepassing heeft een speciale configuratie nodig om de gegevens op de gerepliceerde schijf te plaatsen. <br> • Gegevens op de systeemschijf kunnen doorgaans niet worden gerepliceerd.   
Gegevensreplicatie |  • Synchrone bestandsreplicatie op byteniveau. <br> • De door de toepassing gegenereerde bewerkingen voor het wijzigen van bestanden worden gerepliceerd. <br> • Metagegevens worden niet gerepliceerd. Alleen de gegevens die in bestanden zijn gewijzigd, worden gerepliceerd, niet de volledige bestanden. <br> • [Synchrone replicatie om gegevensverlies bij storingen te voorkomen](/nl/best-practises/synchronous-replication-vs-asynchronous-replication/).  |  • Alle gegevens die op de gerepliceerde schijf zijn gewijzigd, worden gerepliceerd. <br> • Zowel toepassingsgegevens als metagegevens worden gerepliceerd. <br> • De laatste toegangstijd van een bestand wordt bijvoorbeeld gerepliceerd. Deze tijd verandert elke keer dat het bestand wordt gelezen.   
Complexiteit van de implementatie |  • Eenvoudig: installeer de software op 2 servers.  |  • Complex: voor het configureren van het besturingssysteem en de gerepliceerde schijf zijn specifieke IT-vaardigheden vereist.   
Failover |  • De toepassing wordt eenvoudigweg opnieuw gestart op de secundaire server.  |  • Het bestandssysteem wordt opnieuw aangekoppeld op de gerepliceerde schijf. <br> • Een herstelprocedure controleert en herstelt het bestandssysteem. <br> • Vervolgens wordt de toepassing opnieuw opgestart.   
Failback |  • Automatische failback. <br> • Gegevens op de secundaire server opnieuw synchroniseren zonder de toepassing op de primaire server te stoppen. <br> • Failover is pas mogelijk nadat de gegevens opnieuw zijn gesynchroniseerd.  |  • De functies verschillen per product.   
Quorum en split brain |  • Na een netwerkisolatie (split brain) draait de toepassing op één server. <br> • Gegevens blijven consistent na een split brain. <br> • Split brain wordt beheerd zonder een derde machine, een quorumdisk of een speciale heartbeatlijn. <br> • [Meer informatie over heartbeat, failover en quorum](/nl/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)  |  • Een speciale quorumdisk of een derde quorumserver is doorgaans vereist om split brain te beheren.   
Geschikt voor |  • [Softwareleveranciers die een eenvoudige optie voor hoge beschikbaarheid aan hun toepassing willen toevoegen](/nl/use-cases/application-clustering-software/)  |  • Bedrijven met clusteringexperts in hun IT-teams.   
  

## FAQ: bestandsreplicatie of blokreplicatie {#faq-file-replication-vs-block-replication}

### Is SafeKit een alternatief voor DRBD, Storage Replica, SIOS DataKeeper, NEC EXPRESSCLUSTER, Veritas InfoScale, OpenText (Double-Take), Arcserve of Neverfail? {#is-safekit-an-alternative-to-drbd-storage-replica-or-sios-datakeeper}

**Ja, voor synchrone replicatie en automatische failover tussen twee servers.** Deze producten verschillen in wat ze repliceren en in wat de failover activeert:

Product | Replicatie | Failover  
---|---|---  
DRBD | Blok, synchroon (protocol C) of asynchroon | Aparte clustermanager, meestal Pacemaker met fencing  
Microsoft Storage Replica | Blok (volume), synchroon of asynchroon | Windows Server Failover Clustering in een stretched cluster; handmatig tussen twee zelfstandige servers  
SIOS DataKeeper | Blok (volume), synchroon of asynchroon | Windows Server Failover Clustering (Cluster Edition) of SIOS LifeKeeper  
NEC EXPRESSCLUSTER X | Blok (mirrorschijven), synchroon of asynchroon | Ingebouwde clustermanager: mirrorschijven, applicatie en zwevend IP-adres schakelen samen over  
Veritas InfoScale Volume Replicator | Blok (volumes), synchroon of asynchroon | InfoScale Availability (Cluster Server)  
OpenText Availability (Double-Take, Carbonite) | Bestand (byteniveau), asynchroon | Ingebouwd, automatisch of handmatig: de doelserver neemt de identiteit van de bron over (IP-adres of DNS-update)  
Arcserve RHA | Bestand (byteniveau), asynchroon | Ingebouwd, automatisch of handmatig: verplaatsing van het IP-adres, DNS-omleiding of wijziging van de computernaam  
Neverfail Continuous | Bestands- en registerwijzigingen | Ingebouwd: een gekloonde standby-server neemt de volledige serveridentiteit over (actief/passief)  
**SafeKit** | **Bestand (gewijzigde bytes in bestanden), synchroon** | **Ingebouwd: herstart van de applicatie met een virtueel IP-adres, applicatiecheckers, split-brain-afhandeling zonder derde machine; volledige virtuele machines met hyperv.safe en kvm.safe, in actief/actief**  

SafeKit repliceert de mappen van de applicatie op bestandsniveau, zelfs op de systeemschijf, zonder een speciaal volume van dezelfde grootte op elke server, en combineert in hetzelfde product de failover, het virtuele IP-adres en de bewaking van de applicatie, en voert alleen een failover uit naar een server waarvan de gegevens gesynchroniseerd zijn. Replicatie op blokniveau blijft geschikt wanneer een volledig volume ongeacht de inhoud moet worden gerepliceerd, of wanneer de gegevens miljoenen bestanden omvatten.

### Hoe wordt split brain afgehandeld bij blokreplicatie en bij SafeKit? {#how-is-split-brain-handled-with-block-replication-and-safekit}

**Bij replicatie op blokniveau handelt de clustermanager split brain af.** Een Windows Server Failover Clustering-cluster met twee nodes wordt normaal geconfigureerd met een witness (schijf, bestandsshare of cloud) om het quorum te behouden, en Pacemaker-clusters steunen op fencing of op een quorumapparaat. NEC EXPRESSCLUSTER X lost netwerkpartities op met een ping- of HTTP-doel, of met een witness-server. SafeKit handelt split brain zelf af, zonder derde machine, zonder quorumschijf en zonder speciale heartbeatlijn: na een netwerkisolatie draait de applicatie op één server en blijven de gegevens consistent.

### Hoe verhoudt SafeKit zich tot OpenText Availability (Double-Take, Carbonite), Arcserve RHA of Neverfail? {#how-does-safekit-compare-with-opentext-availability-arcserve-rha-or-neverfail}

**Deze producten repliceren ook bestandswijzigingen op byteniveau en voeren automatisch een failover uit, met andere afwegingen.** OpenText Availability, voorheen Double-Take en daarna Carbonite Availability, en Arcserve RHA repliceren asynchroon op Windows en Linux: de meest recente schrijfbewerkingen die nog niet naar de replicaserver zijn verzonden, kunnen bij een failover verloren gaan. Neverfail Continuous repliceert bestands- en registerwijzigingen en kloont de serveridentiteit, met dezelfde naam en hetzelfde IP-adres op beide servers. Ook SafeKit behoudt met zijn Hyper-V- en KVM-modules (hyperv.safe en kvm.safe) de volledige identiteit van een machine: de hele virtuele machine wordt synchroon gerepliceerd, met het besturingssysteem, de hostnaam, het IP-adres en het Windows-register, en op de andere server opnieuw gestart. Elke virtuele machine draait in een eigen module, zodat beide servers actief kunnen zijn: u kiest welke virtuele machines worden gerepliceerd en op welke server elke machine draait, wat flexibeler is dan een actief/passieve standby-server. SafeKit repliceert de applicatiemappen synchroon op Windows en Linux, zodat een failover geen bevestigde gegevens verliest, en hetzelfde product biedt ook farmclusters met netwerkloadbalancing en actief/actief-mirrorclusters met twee applicatiemodules. Asynchrone replicatieproducten blijven geschikt voor noodherstel over lange afstanden, waar de latentie synchrone replicatie uitsluit.

DRBD en LINBIT zijn handelsmerken van LINBIT. Microsoft en Windows Server zijn handelsmerken van Microsoft Corporation. SIOS DataKeeper en SIOS LifeKeeper zijn handelsmerken van SIOS Technology Corp. OpenText, Carbonite en Double-Take zijn handelsmerken van Open Text Corporation of haar dochterondernemingen. Arcserve is een handelsmerk van Arcserve, LLC. Neverfail is een handelsmerk van Neverfail LLC.


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}