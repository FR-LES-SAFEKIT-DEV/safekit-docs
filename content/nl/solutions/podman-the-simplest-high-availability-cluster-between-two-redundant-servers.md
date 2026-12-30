---
title: "Hoge beschikbaarheid voor Podman zonder gegevensverlies"
canonical: "https://safekit.eviden.com/nl/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Hoge beschikbaarheid voor Podman met SafeKit: een eenvoudig alternatief voor Kubernetes, met synchrone replicatie, failover en actief-actief op 2 servers."
category: "solutions"
lang: "nl"
topics: "Hoe het SafeKit mirror-cluster zonder SAN werkt met Podman, Hoe werkt het SafeKit mirror-cluster voor Podman?, Beperkingen van de hoge beschikbaarheid van SafeKit, Vergelijking: SafeKit en containerorchestrators (Kubernetes/Docker Swarm/Nomad), Vergelijking: SafeKit-cluster zonder SAN vs. traditionele Podman-HA, Vergelijking: SafeKit vs. open-source Linux HA (Pacemaker/Corosync/DRBD), Samenvatting: hoge beschikbaarheid voor Podman, FAQ: hoe implementeert SafeKit hoge beschikbaarheid voor Podman?"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, safekit-mirror-cluster, safekit-ha-limitations, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, podman-ha-summary-quick-installation-guide, how-safekit-implements-podman-ha"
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
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Hoge beschikbaarheid voor Podman zonder gegevensverlies {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Hoge beschikbaarheid voor Podman met SafeKit: een eenvoudig alternatief voor Kubernetes, met synchrone replicatie, failover en actief-actief op 2 servers.

</div>

![Hoge beschikbaarheid van containers met SafeKit: containers worden realtime tussen twee servers gerepliceerd met automatische failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit Podman actief-actief-cluster: container 1 is primair op server 1 en container 2 op server 2, elk in realtime gerepliceerd naar de andere server](/images/nl/safekit-podman-active-active-720-720.svg "w:512")

**Hoge beschikbaarheid voor Podman-containers met de SafeKit-architectuur zonder SAN.**

U kunt meerdere containers in hetzelfde cluster met 2 nodes uitvoeren. Implementeer de module **mirror.safe** meerdere keren onder verschillende namen, één module per container of groep containers. Elke module heeft een eigen virtueel IP-adres, eigen gerepliceerde mappen en eigen herstartscripts.

Elke module repliceert de gegevens van zijn container in realtime en voert de failover onafhankelijk uit. Container 1 kan op server 1 draaien terwijl container 2 op server 2 draait: beide servers zijn actief en verdelen de belasting. Dit is een **actief-actief-cluster**. Als een server uitvalt, voert de andere server alle containers uit.

Met de SafeKit-webconsole kunt u elke module van de ene server naar de andere verplaatsen om de belasting te verdelen. Dimensioneer elke server zo dat hij na een failover alle containers alleen kan uitvoeren. Een cluster kan maximaal 32 mirror-modules uitvoeren.

Dit is een eenvoudig alternatief voor **Kubernetes** voor locaties met twee servers. Het heeft duidelijke beperkingen: de lastverdeling is statisch (u bepaalt welke server elke container uitvoert), het cluster heeft maar 2 nodes en er is geen automatische planning of schaling van containers. Daar staat tegenover dat het veel eenvoudiger te implementeren en te beheren is: geen control plane, geen etcd-quorum met 3 nodes en geen Ingress of gedistribueerde opslaglaag om te beheren. Als u Kubernetes op twee servers nodig hebt, zie [hoge beschikbaarheid voor Kubernetes K3s met slechts twee nodes](</nl/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## Hoe het SafeKit mirror-cluster zonder SAN werkt met Podman {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit is een eenvoudige oplossing voor hoge beschikbaarheid van containers. Ze is bedoeld voor organisaties die **Kubernetes** te zwaar of te complex vinden voor lokale of edge-workloads.

**SafeKit** biedt een **cluster voor hoge beschikbaarheid met 2 nodes voor Podman** op Linux, in één softwarepakket. Het vervangt de complexe Linux HA-stack die u zelf moet bouwen: **Corosync** voor het lidmaatschap van de nodes, **Pacemaker** voor het beheer van resources en **DRBD** voor replicatie op blokniveau.

SafeKit gebruikt synchrone realtime replicatie en een **automatisch omgeschakeld virtueel IP-adres**. Het resultaat is een **cluster zonder SAN**: er is geen dure gedeelde opslag nodig. Clients maken transparant opnieuw verbinding, de failover is snel en automatisch, en er is **geen gegevensverlies (RPO=0)**.

  * ✅ **Alternatief voor Kubernetes:** hoge beschikbaarheid voor containers zonder het netwerk (Ingress, load balancers) en de orkestratie van Kubernetes.
  * ✅ **Eenvoudige architectuur:** één softwarepakket vervangt Corosync, Pacemaker en DRBD.
  * ✅ **Geen gedeelde opslag:** architectuur zonder SAN met lokale schijven en replicatie op byteniveau.
  * ✅ **Automatische failover van het virtuele IP (VIP):** clients maken na een failover transparant opnieuw verbinding.
  * ✅ **Synchrone replicatie:** geen gegevensverlies (RPO=0) tussen de twee nodes.
  * ✅ **Automatische failover en failback:** de applicatie start snel opnieuw op de andere node, zonder handmatige scripts.



<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Snelle installatiegids voor HA met Podman ></a>

{{%  insert-safekit-mirror-nl app="Podman"  %}}

{{%  insert-safekit-usage-nl  %}}
 

## Vergelijking: SafeKit en containerorchestrators (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Criterium | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Minimaal aantal nodes voor HA | 2 | 3 control-plane-nodes (etcd-quorum) | 3 managers (Raft-quorum) | 3 servers (Raft-quorum)  
Replicatie van persistente gegevens | Ingebouwd: synchrone replicatie | Aparte opslaglaag: SAN/NAS of gedistribueerde opslag (CSI) | Externe opslag (volume-plug-ins of CSI) | Externe opslag (CSI-plug-ins)  
Lastverdeling | Statisch: u kiest de server van elke container | Automatische planning en schaling | Automatische planning van gerepliceerde services | Automatische planning  
Implementatie en beheer | Eenvoudig: één product en een webconsole | Complex: control plane, netwerk en opslag te beheren | Eenvoudiger dan Kubernetes | Eenvoudiger dan Kubernetes  

Kubernetes is een geregistreerd handelsmerk van The Linux Foundation. Docker en Docker Swarm zijn handelsmerken van Docker, Inc. HashiCorp en Nomad zijn handelsmerken van HashiCorp, Inc. DRBD is een geregistreerd handelsmerk van LINBIT.

## Vergelijking: SafeKit-cluster zonder SAN vs. traditionele Podman-HA {#safekit-podman-comparison}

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
Fencing (STONITH) | Verplicht om gegevenscorruptie te voorkomen: STONITH (Shoot The Other Node In The Head) schakelt de defecte server uit of start hem opnieuw op via een fencing-apparaat, zoals de beheerkaart van de server (IPMI/iDRAC/iLO), een watchdog met SBD of een cloud-API. | Softwarematig: [oplossing voor split brain zonder extra hardware.](</nl/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Handmatig en technisch: risico op afwijkende gegevens of split brain tijdens de hersynchronisatie. | Automatisch en transparant: hersynchronisatie op de achtergrond en veilige failback.  
Onderhoud | Specialistische kennis is nodig om elk onderdeel bij te werken en problemen op te lossen. | Eenvoudig te onderhouden door systeembeheerders met de webconsole.  
  
## Samenvatting: hoge beschikbaarheid voor Podman {#podman-ha-summary-quick-installation-guide}

**SafeKit** biedt een eenvoudig **HA-cluster met 2 nodes voor Podman**. Het is een licht **alternatief voor Kubernetes** voor kritieke workloads. Het vervangt de complexe stack van **Corosync, Pacemaker en DRBD** en vereist geen dure gedeelde **SAN/NAS**-opslag.

Met **synchrone realtime replicatie** en **automatische failover van het virtuele IP (VIP)** zorgt SafeKit voor **geen gegevensverlies (RPO=0)** en een transparant herstel van de applicatie. Het is de juiste oplossing voor organisaties die **hoge beschikbaarheid zonder SAN** nodig hebben, met weinig configuratie en beheer.

## FAQ: hoe implementeert SafeKit hoge beschikbaarheid voor Podman? {#how-safekit-implements-podman-ha}

### Hoe bereik ik hoge beschikbaarheid voor Podman op twee servers? {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

**SafeKit** biedt hoge beschikbaarheid tussen twee redundante servers, zonder gedeelde schijf. U configureert **realtime replicatie** van de mappen met de persistente gegevens van de containers. Als een server uitvalt, voert SafeKit automatisch een failover uit en start het de containers binnen enkele seconden opnieuw op de andere server.

### Hoe werkt de automatische netwerkfailover voor Podman-containers? {#how-does-automatic-network-failover-work-for-podman-containers}

SafeKit gebruikt een **automatisch omgeschakeld virtueel IP-adres (VIP)**. Clients maken verbinding met dit ene adres. Als de primaire server uitvalt, verplaatst SafeKit het virtuele IP naar de andere server met een **gratuitous ARP**. Clients maken dan transparant opnieuw verbinding met hetzelfde IP-adres, op de server waar de applicatie opnieuw is gestart.

### Wat is een cluster "zonder SAN" voor Podman? {#what-is-a-sanless-cluster-for-podman}

Een **cluster zonder SAN** biedt hoge beschikbaarheid zonder een duur storage area network (SAN) of network attached storage (NAS). **SafeKit** gebruikt **synchrone replicatie** om gegevens te kopiëren tussen de lokale schijven van de twee servers. Gedeelde opslag is niet langer een single point of failure en het **recovery point objective (RPO) is nul**: er gaan geen gegevens verloren bij een failover.

### Kan ik een Podman-cluster opzetten zonder kennis van Kubernetes? {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

Ja. Dit artikel legt uit hoe u [snel een Podman-cluster opzet](</nl/quick-install/safekit-quick-installation-guide-with-podman/>) zonder kennis van clustering en zonder Kubernetes. De **herstartscripts** van SafeKit starten en stoppen de containers automatisch. Deze oplossing is veel eenvoudiger te implementeren en te onderhouden dan Kubernetes.

### Waarin verschilt de replicatie van SafeKit van oplossingen op blokniveau zoals DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

De meeste oplossingen zonder SAN, zoals DRBD, gebruiken **replicatie op blokniveau**. **SafeKit** gebruikt **replicatie op bestandsniveau**. Dit is transparant voor de applicatie: u hoeft de gegevens niet naar een nieuw gerepliceerd schijfvolume te verplaatsen. U configureert gewoon de bestaande mappen van de applicatie voor replicatie, zelfs op de **systeemschijf**. Hoge beschikbaarheid wordt geïmplementeerd waar de applicatie al is geïnstalleerd, zonder herconfiguratie van schijven en zonder wijziging van de applicatie.

### Kan SafeKit hoge beschikbaarheid bieden voor andere applicaties? {#can-safekit-provide-high-availability-for-applications-beyond-podman}

Ja. **SafeKit** is generieke software voor hoge beschikbaarheid voor **Windows en Linux**. Het biedt **realtime replicatie en automatische failover** voor elke map, service of database. Het ondersteunt veel technologieën: **virtuele machines met Hyper-V en KVM**, **Podman**, **K3s** en **cloudapplicaties**. SafeKit beschermt kritieke workloads in elke IT-omgeving, zonder speciale hardware.

### Kan ik meerdere Podman-containers in een actief-actief-cluster uitvoeren? {#can-i-run-several-podman-containers-in-an-active-active-cluster}

Ja. Implementeer voor elke container een **mirror.safe**-module onder een andere naam. Elke module repliceert en herstart zijn container onafhankelijk, met een eigen virtueel IP-adres. Sommige containers draaien op server 1 en andere op server 2, zodat beide servers actief zijn. Met de SafeKit-console kunt u elke container van de ene server naar de andere verplaatsen om de belasting te verdelen.


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}
