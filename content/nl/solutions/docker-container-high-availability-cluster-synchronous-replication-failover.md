---
title: "Hoge beschikbaarheid voor Docker zonder gegevensverlies"
canonical: "https://safekit.eviden.com/nl/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor Docker met SafeKit: synchrone replicatie van volumes en automatische containerfailover op 2 servers, zonder Kubernetes, Swarm of SAN."
category: "solutions"
lang: "nl"
topics: "Hoe het SafeKit mirror-cluster zonder SAN werkt met Docker, Wat SafeKit beschermt in een Docker-omgeving, Hoe u de module mirror.safe configureert voor Docker, Hoe werkt het SafeKit mirror-cluster voor Docker?, Vergelijking: SafeKit en containerorchestrators (Kubernetes/Docker Swarm/Nomad), Vergelijking: SafeKit-cluster zonder SAN vs. traditionele Docker-HA, Vergelijking: SafeKit vs. open-source Linux HA (Pacemaker/Corosync/DRBD), Wanneer SafeKit niet de juiste keuze is voor Docker, FAQ: hoe implementeert SafeKit hoge beschikbaarheid voor Docker?, Gerelateerde pagina's"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-docker, what-safekit-protects-docker, docker-mirror-safe-configuration, safekit-mirror-cluster, safekit-vs-container-orchestrators, safekit-docker-comparison, safekit-vs-linux-ha-stack, safekit-ha-limitations, how-safekit-implements-docker-ha, related-pages"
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
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Hoge beschikbaarheid voor Docker zonder gegevensverlies {#docker-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Hoge beschikbaarheid voor Docker met SafeKit: een eenvoudig alternatief voor Kubernetes, met synchrone replicatie, failover en actief-actief op 2 servers.

</div>

![Hoge beschikbaarheid van containers met SafeKit: containers worden realtime tussen twee servers gerepliceerd met automatische failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit Docker actief-actief-cluster: container 1 is primair op server 1 en container 2 op server 2, elk in realtime gerepliceerd naar de andere server](/images/nl/safekit-docker-active-active-720-720.svg "w:512")

**Hoge beschikbaarheid voor Docker-containers met de SafeKit-architectuur zonder SAN.**

U kunt meerdere containers in hetzelfde cluster met 2 nodes uitvoeren. Implementeer de module **mirror.safe** meerdere keren onder verschillende namen, één module per container of groep containers. Elke module heeft een eigen virtueel IP-adres, eigen gerepliceerde mappen en eigen herstartscripts.

Elke module repliceert de gegevens van zijn container in realtime en voert de failover onafhankelijk uit. Container 1 kan op server 1 draaien terwijl container 2 op server 2 draait: beide servers zijn actief en verdelen de belasting. Dit is een **actief-actief-cluster**. Als een server uitvalt, voert de andere server alle containers uit.

Met de SafeKit-webconsole kunt u elke module van de ene server naar de andere verplaatsen om de belasting te verdelen. Dimensioneer elke server zo dat hij na een failover alle containers alleen kan uitvoeren. Een cluster kan maximaal 32 mirror-modules uitvoeren.

Dit is een eenvoudig alternatief voor **Kubernetes** voor locaties met twee servers. Het heeft duidelijke beperkingen: de lastverdeling is statisch (u bepaalt welke server elke container uitvoert), het cluster heeft maar 2 nodes en er is geen automatische planning of schaling van containers. Daar staat tegenover dat het veel eenvoudiger te implementeren en te beheren is: geen control plane, geen etcd-quorum met 3 nodes en geen Ingress of gedistribueerde opslaglaag om te beheren. Als u Kubernetes op twee servers nodig hebt, zie [hoge beschikbaarheid voor Kubernetes K3s met slechts twee nodes](</nl/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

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

## Wat SafeKit beschermt in een Docker-omgeving {#what-safekit-protects-docker}

Docker Engine is op beide servers geïnstalleerd en actief. SafeKit repliceert Docker zelf niet. Het repliceert alleen de **persistente gegevens** van uw containers:

  * de **Docker-volumes** die de containers gebruiken, standaard in `/var/lib/docker/volumes/<volume>/_data`,
  * de **hostmappen** die in de containers zijn gekoppeld (bind mounts),
  * optioneel uw **Compose-bestand** en configuratiebestanden, als u ze in een gerepliceerde map bewaart.

Repliceer niet de hele map `/var/lib/docker`: die bevat de status van Docker Engine, die op beide servers draait.

De **images** van de containers worden niet gerepliceerd. Haal ze op beide servers op, of uit hetzelfde register, met dezelfde tags. Maak de containers op beide servers aan zonder ze te starten, bijvoorbeeld met `docker compose up --no-start` of `docker create`.

Clients maken verbinding met de applicatie via een **virtueel IP-adres**. Na een failover maken ze opnieuw verbinding met hetzelfde adres op de andere server.

## Hoe u de module mirror.safe configureert voor Docker {#docker-mirror-safe-configuration}

Docker gebruikt de generieke module **mirror.safe**, die met SafeKit wordt geleverd. U stelt enkele waarden in via de SafeKit-webconsole:

| Instelling | Waarde voor Docker |
|---|---|
| Virtueel IP-adres | Het adres dat clients gebruiken. Publiceer de poorten van de containers op alle adressen van de host (de standaard `-p 8080:80`), zodat de container op het virtuele IP-adres antwoordt. |
| Gerepliceerde mappen | De mappen `_data` van de Docker-volumes (`docker volume inspect <volume>` geeft het pad) en de hostmappen die als bind mount zijn gekoppeld. |
| Script `start_prim` | Start de containers, bijvoorbeeld `docker compose -f /opt/app/compose.yaml start` of `docker start <container>`. |
| Script `stop_prim` | Stopt ze, bijvoorbeeld `docker compose -f /opt/app/compose.yaml stop` of `docker stop <container>`. |
| Herstartbeleid | Gebruik het herstartbeleid `no` (de standaard) voor deze containers. Docker mag ze niet bij het opstarten starten: SafeKit start ze alleen op de primaire server. |
| Docker Engine | De service `docker` blijft op beide servers ingeschakeld en actief. Ze maakt geen deel uit van de failover. |

SafeKit voert `start_prim` uit op de primaire server en `stop_prim` vóór een failover of een switchover. U kunt elke opdracht in deze scripts zetten, bijvoorbeeld om meerdere containers in een bepaalde volgorde te starten.

### De applicatie in de containers beschermen {#docker-application-checkers}

  * **Eén module per applicatie:** plaats de containers van één applicatie (bijvoorbeeld een webserver en de bijbehorende database) met hun volumes in dezelfde module. SafeKit start en stopt ze samen en voert er samen een failover van uit.
  * **Applicatiecheckers:** voeg een TCP-checker toe op het virtuele IP-adres en de poort van de applicatie, of een aangepaste checker: een script dat de applicatie test, bijvoorbeeld met een HTTP-verzoek of een SQL-query, of dat met `docker ps` controleert of de container draait. Wanneer een checker een storing detecteert, herstart SafeKit de containers op dezelfde server of voert het een failover uit naar de andere server.

## Hoe werkt het SafeKit mirror-cluster voor Docker? {#safekit-mirror-cluster}

  1. **Normale werking:** de containers draaien op de primaire server. SafeKit repliceert elke schrijfbewerking naar hun volumes en mappen in realtime en synchroon naar de secundaire server (RPO = 0).
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als een checker een applicatiestoring detecteert, herstart SafeKit de containers eerst op dezelfde server.
  3. **Failover:** de secundaire server neemt het virtuele IP-adres over en voert `start_prim` uit. De containers starten vanaf hun actuele volumes.
  4. **Herstel:** de applicaties in de containers starten zoals na een stroomstoring. Omdat elke schrijfbewerking synchroon is gerepliceerd, gaan er geen gecommitte gegevens verloren.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. De containers blijven in die tijd draaien.

De failovertijd is de detectietijd plus de opstarttijd van de containers.

Zie voor details over replicatie, heartbeats en bescherming tegen split-brain de [architectuur van het mirror-cluster](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Vergelijking: SafeKit en containerorchestrators (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Criterium | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Minimaal aantal nodes voor HA | 2 | 3 control-plane-nodes (etcd-quorum) | 3 managers (Raft-quorum) | 3 servers (Raft-quorum)  
Replicatie van persistente gegevens | Ingebouwd: synchrone replicatie | Aparte opslaglaag: SAN/NAS of gedistribueerde opslag (CSI) | Externe opslag (volume-plug-ins of CSI) | Externe opslag (CSI-plug-ins)  
Lastverdeling | Statisch: u kiest de server van elke container | Automatische planning en schaling | Automatische planning van gerepliceerde services | Automatische planning  
Implementatie en beheer | Eenvoudig: één product en een webconsole | Complex: control plane, netwerk en opslag te beheren | Eenvoudiger dan Kubernetes | Eenvoudiger dan Kubernetes  

Kubernetes is een geregistreerd handelsmerk van The Linux Foundation. Docker en Docker Swarm zijn handelsmerken van Docker, Inc. HashiCorp en Nomad zijn handelsmerken van HashiCorp, Inc. DRBD is een geregistreerd handelsmerk van LINBIT.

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
Fencing (STONITH) | Verplicht om gegevenscorruptie te voorkomen: STONITH (Shoot The Other Node In The Head) schakelt de defecte server uit of start hem opnieuw op via een fencing-apparaat, zoals de beheerkaart van de server (IPMI/iDRAC/iLO), een watchdog met SBD of een cloud-API. | Softwarematig: [oplossing voor split brain zonder extra hardware.](</nl/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Handmatig en technisch: risico op afwijkende gegevens of split brain tijdens de hersynchronisatie. | Automatisch en transparant: hersynchronisatie op de achtergrond en veilige failback.  
Onderhoud | Specialistische kennis is nodig om elk onderdeel bij te werken en problemen op te lossen. | Eenvoudig te onderhouden door systeembeheerders met de webconsole.  

## Wanneer SafeKit niet de juiste keuze is voor Docker {#safekit-ha-limitations}

  * **U hebt automatische planning, schaling of meer dan twee nodes nodig:** gebruik een orchestrator zoals Kubernetes of Docker Swarm. Met SafeKit kiest u welke server elke groep containers uitvoert.
  * **De containers zijn stateless:** als ze geen gegevens bewaren, kunnen meerdere instanties achter een load balancer volstaan. SafeKit biedt ook [farm-clusters](/nl/architectures/network-load-balancing-cluster/) met load balancing voor stateless applicaties.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie.
  * **De datavolumes zijn zeer groot of bevatten miljoenen bestanden:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s. Ze duurt ook langer bij meer dan ongeveer 1.000.000 bestanden.
  * **U hebt meer dan 32 onafhankelijke modules nodig:** een SafeKit-cluster voert maximaal 32 mirror-modules uit.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor Docker](/nl/quick-install/safekit-quick-installation-guide-with-docker/#safekit-ha-limitations).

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

### Kan ik meerdere Docker-containers in een actief-actief-cluster uitvoeren? {#can-i-run-several-docker-containers-in-an-active-active-cluster}

Ja. Implementeer voor elke container een **mirror.safe**-module onder een andere naam. Elke module repliceert en herstart zijn container onafhankelijk, met een eigen virtueel IP-adres. Sommige containers draaien op server 1 en andere op server 2, zodat beide servers actief zijn. Met de SafeKit-console kunt u elke container van de ene server naar de andere verplaatsen om de belasting te verdelen.

### Welke Docker-gegevens moeten worden gerepliceerd? {#docker-which-data-to-replicate}

Alleen de persistente gegevens van de containers: de mappen `_data` van hun Docker-volumes en de hostmappen die erin zijn gekoppeld. De images, de containerdefinities en de status van Docker Engine blijven op elke server.

### Kan ik Docker Compose gebruiken? {#docker-compose}

Ja. Maak de applicatie op beide servers aan met `docker compose up --no-start`. Zet vervolgens `docker compose start` in `start_prim` en `docker compose stop` in `stop_prim`. Repliceer de volumes van het Compose-bestand.

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: Docker (mirror.safe)](/nl/quick-install/safekit-quick-installation-guide-with-docker/)
  * [Hoge beschikbaarheid voor Podman](/nl/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Hoge beschikbaarheid voor Kubernetes K3s met twee nodes](/nl/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid voor KVM](/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

{{%  insert-safekit-4-buttons-nl  %}}
