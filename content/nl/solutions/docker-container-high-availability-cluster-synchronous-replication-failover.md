---
title: "Hoge beschikbaarheid voor Docker zonder gegevensverlies"
canonical: "https://safekit.eviden.com/nl/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor Docker met SafeKit: synchrone replicatie van containergegevens en automatische failover tussen twee Linux-servers, zonder SAN."
category: "solutions"
lang: "nl"
topics: "Hoe het SafeKit mirror-cluster zonder SAN werkt met Docker, Hoe werkt het SafeKit mirror-cluster voor Docker?, Beperkingen van SafeKit-hoge beschikbaarheid, Vergelijking: SafeKit-cluster zonder SAN vs. traditionele Docker-HA, Vergelijking: SafeKit vs. open-source Linux HA (Pacemaker/Corosync/DRBD), Samenvatting: hoge beschikbaarheid voor Docker, FAQ: hoe implementeert SafeKit hoge beschikbaarheid voor Docker?"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-docker, safekit-mirror-cluster, safekit-ha-limitations, safekit-docker-comparison, safekit-vs-linux-ha-stack, docker-ha-summary-quick-installation-guide, how-safekit-implements-docker-ha"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Hoge beschikbaarheid van containers met SafeKit: containers worden realtime tussen twee servers gerepliceerd met automatische failover"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Docker"]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Hoge beschikbaarheid voor Docker zonder gegevensverlies {#docker-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Hoge beschikbaarheid voor Docker met SafeKit: synchrone replicatie van containergegevens en automatische failover tussen twee Linux-servers, zonder SAN.

</div>

![Hoge beschikbaarheid van containers met SafeKit: containers worden realtime tussen twee servers gerepliceerd met automatische failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![Architectuur van het SafeKit-cluster voor hoge beschikbaarheid voor Docker: virtueel IP, automatische failover, automatische failback en realtime replicatie](/images/nl/safekit-docker-5-1024.svg "w:512")

**Hoge beschikbaarheid voor Docker-containers met de SafeKit-architectuur zonder SAN.**

## Hoe het SafeKit mirror-cluster zonder SAN werkt met Docker {#how-the-sanless-safekit-mirror-cluster-works-with-docker}

SafeKit is een eenvoudige oplossing voor hoge beschikbaarheid van containers. Ze is bedoeld voor organisaties die **Kubernetes** te zwaar of te complex vinden voor lokale of edge-workloads.

**SafeKit** biedt een **cluster voor hoge beschikbaarheid met 2 nodes voor Docker** op Linux, in één softwarepakket. Het vervangt de complexe Linux HA-stack die u zelf moet bouwen: **Corosync** voor het lidmaatschap van de nodes, **Pacemaker** voor het beheer van resources en **DRBD** voor replicatie op blokniveau.

SafeKit gebruikt synchrone realtime replicatie en een **automatisch omgeschakeld virtueel IP-adres**. Het resultaat is een **cluster zonder SAN**: er is geen dure gedeelde opslag nodig. Clients maken transparant opnieuw verbinding, de failover is snel en automatisch, en er is **geen gegevensverlies (RPO=0)**.

  * ✅ **Alternatief voor Kubernetes:** hoge beschikbaarheid voor containers zonder het netwerk (Ingress, load balancers) en de orkestratie van Kubernetes.
  * ✅ **Eenvoudige architectuur:** één softwarepakket vervangt Corosync, Pacemaker en DRBD.
  * ✅ **Geen gedeelde opslag:** architectuur zonder SAN met lokale schijven en replicatie op byteniveau.
  * ✅ **Automatische failover van het virtuele IP (VIP):** clients maken na een failover transparant opnieuw verbinding.
  * ✅ **Synchrone replicatie:** geen gegevensverlies (RPO=0) tussen de twee nodes.
  * ✅ **Automatische failover en failback:** de applicatie start snel opnieuw op de andere node, zonder handmatige scripts.



<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-docker/">⚡ Snelle installatiegids voor HA met Docker ></a>

{{%  insert-safekit-mirror-nl app="Docker"  %}}

{{%  insert-safekit-usage-nl  %}}
 

## Vergelijking: SafeKit-cluster zonder SAN vs. traditionele Docker-HA {#safekit-docker-comparison}

Functie | Traditionele HA (Kubernetes / gedeelde opslag) | SafeKit (mirror zonder SAN)  
---|---|---  
Opslagarchitectuur | Vereist een dure **SAN of NAS** (gedeelde schijf) | Shared-nothing: alleen lokale schijven  
Type replicatie | Vaak op blokniveau (complex om te configureren) | Bestandsreplicatie op byteniveau (transparant)  
Gegevensconsistentie | Hangt af van de betrouwbaarheid van de externe opslag | Synchrone replicatie (RPO=0)  
Netwerkconfiguratie | Complex (load balancers, Ingress, enz.) | Automatische failover van het virtuele IP (VIP)  
Vereiste kennis | Expert (specialisten in Kubernetes en clustering) | Eenvoudig: geen speciale kennis nodig  
Failback | Handmatige of complexe hersynchronisatie | Automatische hersynchronisatie van gewijzigde gegevens  
  
## Vergelijking: SafeKit vs. open-source Linux HA (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

Functie | Linux HA-stack (Pacemaker + Corosync + DRBD) | SafeKit (mirror zonder SAN)  
---|---|---  
Architectuur | Modulair: 3 of meer afzonderlijke tools en kernelmodules om te beheren. | Alles-in-één: één software voor replicatie en failover.  
Replicatieniveau | Blokniveau (DRBD): repliceert de hele partitie of het hele schijfvolume. | Byteniveau (SafeKit): repliceert alleen de gewijzigde gegevens in de bestanden.  
Configuratie | Complex: kennis van de opdrachtregel is nodig om volgorderegels (virtueel IP, mounts), herstelscripts en quorum-/fencingregels te programmeren. | Eenvoudig: webconsole en kant-en-klare applicatiemodules.  
Fencing (STONITH) | Verplicht om gegevenscorruptie te voorkomen: STONITH (Shoot The Other Node In The Head) vereist speciale hardware (IPMI/iDRAC) om de defecte server uit te schakelen of opnieuw op te starten. | Softwarematig: [oplossing voor split brain zonder extra hardware.](</nl/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Handmatig en technisch: risico op afwijkende gegevens of split brain tijdens de hersynchronisatie. | Automatisch en transparant: hersynchronisatie op de achtergrond en veilige failback.  
Onderhoud | Specialistische kennis is nodig om elk onderdeel bij te werken en problemen op te lossen. | Eenvoudig te onderhouden door systeembeheerders met de webconsole.  
  
## Samenvatting: hoge beschikbaarheid voor Docker {#docker-ha-summary-quick-installation-guide}

**SafeKit** biedt een eenvoudig **HA-cluster met 2 nodes voor Docker**. Het is een licht **alternatief voor Kubernetes** voor kritieke workloads. Het vervangt de complexe stack van **Corosync, Pacemaker en DRBD** en vereist geen dure gedeelde **SAN/NAS**-opslag.

Met **synchrone realtime replicatie** en **automatische failover van het virtuele IP (VIP)** zorgt SafeKit voor **geen gegevensverlies (RPO=0)** en een transparant herstel van de applicatie. Het is de juiste oplossing voor organisaties die **hoge beschikbaarheid zonder SAN** nodig hebben, met weinig configuratie en beheer.

## FAQ: hoe implementeert SafeKit hoge beschikbaarheid voor Docker? {#how-safekit-implements-docker-ha}

### Hoe bereik ik hoge beschikbaarheid voor Docker op twee servers? {#how-can-i-achieve-high-availability-for-docker-on-two-servers}

**SafeKit** biedt hoge beschikbaarheid tussen twee redundante servers, zonder gedeelde schijf. U configureert **realtime replicatie** van de mappen met de persistente gegevens van de containers. Als een server uitvalt, voert SafeKit automatisch een failover uit en start het de containers binnen enkele seconden opnieuw op de andere server.

### Hoe werkt de automatische netwerkfailover voor Docker-containers? {#how-does-automatic-network-failover-work-for-docker-containers}

SafeKit gebruikt een **automatisch omgeschakeld virtueel IP-adres (VIP)**. Clients maken verbinding met dit ene adres. Als de primaire server uitvalt, verplaatst SafeKit het virtuele IP naar de andere server met een **gratuitous ARP**. Clients maken dan transparant opnieuw verbinding met hetzelfde IP-adres, op de server waar de applicatie opnieuw is gestart.

### Wat is een cluster "zonder SAN" voor Docker? {#what-is-a-sanless-cluster-for-docker}

Een **cluster zonder SAN** biedt hoge beschikbaarheid zonder een duur storage area network (SAN) of network attached storage (NAS). **SafeKit** gebruikt **synchrone replicatie** om gegevens te kopiëren tussen de lokale schijven van de twee servers. Gedeelde opslag is niet langer een single point of failure en het **recovery point objective (RPO) is nul**: er gaan geen gegevens verloren bij een failover.

### Kan ik een Docker-cluster opzetten zonder kennis van Kubernetes? {#is-it-possible-to-set-up-a-docker-cluster-without-kubernetes-skills}

Ja. Dit artikel legt uit hoe u [snel een Docker-cluster opzet](</nl/quick-install/safekit-quick-installation-guide-with-docker/>) zonder kennis van clustering en zonder Kubernetes. De **herstartscripts** van SafeKit starten en stoppen de containers automatisch. Deze oplossing is veel eenvoudiger te implementeren en te onderhouden dan Kubernetes.

### Waarin verschilt de replicatie van SafeKit van oplossingen op blokniveau zoals DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-docker}

De meeste oplossingen zonder SAN, zoals DRBD, gebruiken **replicatie op blokniveau**. **SafeKit** gebruikt **replicatie op bestandsniveau**. Dit is transparant voor de applicatie: u hoeft de gegevens niet naar een nieuw gerepliceerd schijfvolume te verplaatsen. U configureert gewoon de bestaande mappen van de applicatie voor replicatie, zelfs op de **systeemschijf**. Hoge beschikbaarheid wordt geïmplementeerd waar de applicatie al is geïnstalleerd, zonder herconfiguratie van schijven en zonder wijziging van de applicatie.

### Kan SafeKit hoge beschikbaarheid bieden voor andere applicaties? {#can-safekit-provide-high-availability-for-applications-beyond-docker}

Ja. **SafeKit** is generieke software voor hoge beschikbaarheid voor **Windows en Linux**. Het biedt **realtime replicatie en automatische failover** voor elke map, service of database. Het ondersteunt veel technologieën: **virtuele machines met Hyper-V en KVM**, **Docker**, **K3s** en **cloudapplicaties**. SafeKit beschermt kritieke workloads in elke IT-omgeving, zonder speciale hardware.


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}
