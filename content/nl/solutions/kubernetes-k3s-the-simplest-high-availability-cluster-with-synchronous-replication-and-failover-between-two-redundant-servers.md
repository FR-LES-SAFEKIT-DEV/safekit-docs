---
title: "Hoge beschikbaarheid voor Kubernetes K3s met slechts twee nodes"
canonical: "https://safekit.eviden.com/nl/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Hoge beschikbaarheid voor Kubernetes K3s op twee nodes met SafeKit: synchrone replicatie en automatische failover, zonder externe opslag of etcd-quorum."
category: "solutions"
lang: "nl"
topics: "Eenvoudige hoge beschikbaarheid voor K3s: waarom SafeKit kiezen in plaats van MetalLB en Longhorn?, Hoe werkt het SafeKit mirror-cluster met Kubernetes K3s?, Beperkingen van de hoge beschikbaarheid van SafeKit, Vergelijking: SafeKit vs. de standaard K3s-stack (MetalLB en Longhorn), Videogids: een SafeKit mirror HA-cluster configureren, FAQ: hoe implementeert SafeKit een Kubernetes K3s-cluster voor hoge beschikbaarheid?"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, safekit-ha-limitations, safekit-k3s-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-k3s-cluster"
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
schemaApplications: ["K3s"]
schemaMentions: [{"name": "K3s", "maker": "Cloud Native Computing Foundation"}, {"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Hoge beschikbaarheid voor Kubernetes K3s met slechts twee nodes {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

Hoge beschikbaarheid voor Kubernetes K3s op twee nodes met SafeKit: synchrone replicatie en automatische failover, zonder externe opslag of etcd-quorum.

</div>

![Hoge beschikbaarheid van containers met SafeKit: containers worden realtime tussen twee servers gerepliceerd met automatische failover](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit-architectuur voor hoge beschikbaarheid van K3s met 2 nodes: virtueel IP, realtime replicatie en automatische failover](/images/nl/safekit-mirror-k3s-1024.svg "w:512")

**Shared-nothing hoge beschikbaarheid (HA) voor K3s-clusters met 2 nodes**

## Eenvoudige hoge beschikbaarheid voor K3s: waarom SafeKit kiezen in plaats van MetalLB en Longhorn? {#safekit-k3s-ha-introduction}

De gebruikelijke open-source-uitbreidingen voor hoge beschikbaarheid van K3s (MetalLB of kube-vip voor het virtuele IP-adres, Longhorn voor gerepliceerde opslag) werken goed in grote datacenters, maar zijn complex voor on-premises locaties met 2 nodes. **SafeKit** vervangt deze afzonderlijke netwerk- en opslagtools door één engine voor hoge beschikbaarheid.

### Waarom SafeKit gebruiken voor hoge beschikbaarheid (HA) van K3s met 2 nodes? {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **Echte hoge beschikbaarheid met 2 nodes:** SafeKit biedt volledige redundantie met slechts **2 nodes**. U hebt geen derde node nodig voor het _etcd_-quorum.
  * **Geen gegevensverlies (RPO=0):** **synchrone replicatie op byteniveau** vervangt zware blokopslag, met de prestaties van lokale SSD's.
  * **Replicatie op bestandsniveau:** de replicatie is transparant voor de applicatie. SafeKit beschermt de databases en alle bijbehorende mappen en gegevens. U repliceert de bestaande mappen waar ze zijn geïnstalleerd, zelfs op de **systeemschijf**.
  * **Ingebouwd virtueel IP (VIP):** SafeKit beheert het IP-adres van het cluster op kernelniveau. U hoeft **MetalLB** niet te configureren.
  * **Automatische failover en failback:** als een node uitvalt, neemt de andere node het direct over. Wanneer de uitgevallen node is hersteld, **hersynchroniseert SafeKit de gegevens automatisch**, zonder handmatige actie.
  * **Zeer weinig overhead:** SafeKit heeft geen opslagpods (CSI/Longhorn) of netwerkpods (CNI/MetalLB) nodig. Er blijft meer RAM en CPU beschikbaar voor uw applicaties.
  * **Voor IT-generalisten:** een **eenvoudige webconsole** en automatische implementatiescripts vervangen complexe **infrastructuur-YAML** voor netwerk en opslag. U richt zich op uw applicaties.


<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Snelle installatiegids voor een Kubernetes HA-cluster ></a>

## Hoe werkt het SafeKit mirror-cluster met Kubernetes K3s? {#safekit-mirror-cluster}

### Hoe biedt SafeKit hoge beschikbaarheid voor K3s? {#safekit-k3s-architecture-table}

**Architectuur en redundantie van een K3s-cluster met 2 nodes en SafeKit**

K3s-cluster met 2 nodes | SafeKit PRIM (primaire node) | SafeKit SECOND (secundaire node)  
---|---|---  
Workload | De K3s-master- en agentservices zijn actief: ze beheren het cluster en voeren pods uit. | De K3s-master- en agentservices zijn ook actief: ze delen de belasting en zorgen voor hoge beschikbaarheid.  
NFS-opslag en PV's |  • Host het virtuele IP en de NFS-poort<br>• Beheert de actieve NFS-exports<br>• Slaat de persistente volumes (PV's) van K3s op  | Synchrone mirroring: SafeKit repliceert alle persistente volumes in realtime, zonder gegevensverlies.  
Configuratiedatabase |  • Host het virtuele IP en de MariaDB-poort<br>• Beheert de actieve K3s-configuratiedatabase  | Databasereplicatie: de MariaDB-database wordt synchroon gespiegeld, zodat de clusterstatus bewaard blijft bij een failover.  
  
**Automatische failover:** als de primaire node uitvalt, verplaatst SafeKit de virtuele IP's en de opslagservices automatisch naar de secundaire node. Het K3s-cluster blijft draaien.

### Stap 1: bestandsreplicatie op byteniveau in een mirror-cluster {#step-1-byte-level-file-replication-in-a-mirror-cluster}

Deze stap toont de architectuur voor hoge beschikbaarheid tussen **server 1 (PRIM)** en **server 2 (SECOND)**. Beide servers voeren de K3s-master- en agentcomponenten uit, zoals weergegeven in de [architectuurtabel](#safekit-k3s-architecture-table).


![Bestandsreplicatie op byteniveau in een Kubernetes K3s mirror-cluster](/images/en/safekit-prim-second-300.png "w:300")


Het **virtuele IP (VIP)**, de **persistente NFS-opslag** en **MariaDB** zijn alleen actief op server 1 (PRIM). De K3s-masters op beide nodes lezen de clusterstatus via het virtuele IP en de MariaDB-poort. SafeKit zorgt voor [synchrone replicatie](</nl/best-practises/synchronous-replication-vs-asynchronous-replication/>) van MariaDB en van de persistente NFS-bestanden: **er gaan geen gegevens verloren (RPO=0)** na een storing.

De K3s-masters verdelen de workload over beide nodes (of meer) door rechtstreeks met de K3s-agents te communiceren. Externe clients maken verbinding met het [virtuele IP-adres van het cluster](</nl/best-practises/how-a-virtual-ip-address-works/>) op de PRIM-node. Met standaardmechanismen van Kubernetes stuurt de K3s-master het verkeer naar de pods op de verschillende nodes. De pods hebben ook toegang tot hun **persistente volumes (PV's)** op de PRIM-server via het virtuele IP en de NFS-poort.

### Stap 2: automatische failover en continuïteit van de service {#step-2-automatic-failover-and-service-continuity}

Als **server 1 (PRIM)** uitvalt, neemt **server 2 (SECOND)** het cluster automatisch over.


![Failover in een Kubernetes K3s mirror-cluster](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit detecteert de storing en verplaatst het **virtuele IP-adres** van het cluster direct naar server 2. Daarna start het de lokale **MariaDB**- en **NFS-services**. Dankzij de synchrone replicatie van stap 1 zijn alle MariaDB-databases en bestanden van de persistente NFS-volumes (PV's) al up-to-date op server 2: er gaan geen gegevens verloren.

De clusterstatus blijft bewaard, dus de **K3s-master** op server 2 blijft draaien. Hij detecteert dat de agent van server 1 verloren is en plant de betrokken pods automatisch opnieuw in op de overige K3s-agents. De totale failovertijd (RTO) is de tijd om de storing te detecteren (standaard 30 seconden) plus de tijd die K3s nodig heeft om op de secundaire node te starten.

Zolang server 1 uitgevallen is, blijven MariaDB en NFS draaien op server 2 en schrijven ze wijzigingen alleen lokaal weg.

### Stap 3: failback en automatische re-integratie {#step-3-failback-and-automatic-reintegration}

**Failback** vindt plaats wanneer server 1 opnieuw start nadat het probleem is opgelost. SafeKit hersynchroniseert de MariaDB- en NFS-bestanden automatisch en kopieert alleen de gegevens die tijdens de uitval op server 2 zijn gewijzigd. De re-integratie **onderbreekt de service niet**: de K3s-master en -agent blijven draaien op server 2.


![Automatische hersynchronisatie en failback in een K3s mirror-cluster](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit past de hersteltijd aan op de manier waarop de server is gestopt:

  * **Normale afsluiting:** als SafeKit normaal is gestopt op server 1, worden alleen de gewijzigde zones in de bestanden gehersynchroniseerd, met behulp van **bitmaps die wijzigingen bijhouden**. De re-integratie is zeer snel.
  * **Systeemcrash (bijvoorbeeld een stroomstoring):** als server 1 abnormaal is gestopt, worden de bitmaps voor de veiligheid niet gebruikt. SafeKit hersynchroniseert alle bestanden die na het laatste synchronisatiepunt zijn gewijzigd. Dit garandeert **volledige gegevensintegriteit**.


### Stap 4: hoge beschikbaarheid en belastingverdeling hersteld {#step-4-restoring-high-availability-and-load-distribution}

Na de re-integratie staat het cluster weer in **volledige mirror-modus**, zoals in stap 1. De hoge beschikbaarheid is hersteld: **MariaDB** en **NFS** blijven actief op server 2, en SafeKit repliceert alle bestandswijzigingen in realtime naar server 1.


![Terugkeer naar de normale werking in een Kubernetes K3s mirror-cluster](/images/en/safekit-second-prim-300.png "w:300")


De **K3s-master** en de **K3s-agent** starten automatisch opnieuw op server 1. De Kubernetes-scheduler ziet server 1 weer als een gezonde node en kan pods terugverplaatsen om de belasting over beide servers te verdelen.

Als de beheerder wil dat MariaDB en NFS weer op server 1 draaien (de oorspronkelijke PRIM-rol), kan op een geschikt moment handmatig een **switchover** worden gestart in de webconsole, of kan deze worden geautomatiseerd in de configuratie.

### Hoe configureert u een SafeKit mirror-cluster? {#safekit-mirror-cluster-configure}


![SafeKit-webconsole: configuratie van een mirror-cluster met heartbeatnetwerken, virtueel IP en realtime replicatie van mappen](/images/en/safekit-mirror-cluster-config.png "w:763")


Met de **SafeKit-webconsole** stelt u hoge beschikbaarheid in voor uw kritieke applicaties. In een paar stappen configureert u een **SafeKit mirror-cluster**:

  * **Failover van de applicatie (tabblad Macros):** de services van de applicatie die na een storing automatisch opnieuw starten.
  * **Heartbeatnetwerk(en):** de netwerkpaden die de nodes gebruiken om elkaar te bewaken en over failover te beslissen.
  * **Virtueel IP:** het virtuele IP (VIP) waarmee clients na een failover transparant opnieuw verbinding maken.
  * **Realtime replicatie:** de kritieke mappen die worden gerepliceerd, met synchrone replicatie op byteniveau.
  * **Checkers:** ze bewaken de applicatie en starten een automatisch herstel als een proces uitvalt.


Het SafeKit-cluster bevat een split-brain-checker die netwerkisolatie afhandelt zonder derde witness-machine en zonder extra heartbeatnetwerk. Meer informatie over [heartbeat, failover en quorum in een cluster](</nl/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>).

### Hoe bewaakt u een SafeKit mirror-cluster? {#safekit-mirror-cluster-monitoring}


![SafeKit-webconsole: realtime bewaking van een mirror-cluster met 2 nodes in de statussen PRIM en SECOND, met actieve replicatie](/images/en/safekit-mirror-cluster-monitor.png "w:478")


De **SafeKit-console** geeft één overzicht van uw infrastructuur voor hoge beschikbaarheid. Beheerders zien de **status** van het cluster en volgen de gegevenssynchronisatie in realtime.

Voor een mirror-cluster met 2 nodes toont de console de rol van elke server:

  * **PRIM (primair):** de actieve node die de applicatie uitvoert en het virtuele IP beheert. Hij schrijft naar zijn lokale schijf en repliceert in realtime naar de secundaire node.
  * **SECOND (secundair):** de standby-node die de synchrone updates op byteniveau ontvangt. Hij is klaar om direct over te nemen als de primaire node uitvalt.
  * **Status ALONE:** geeft aan dat het cluster op één node draait (bijvoorbeeld tijdens onderhoud of na een storing): de redundantie is tijdelijk verloren.
  * **Voortgang van de hersynchronisatie:** wanneer een uitgevallen node terugkomt, is zijn status oranje terwijl de gegevens op de achtergrond worden gehersynchroniseerd, zonder downtime.


Met de console kunt u ook **de primaire rol met één klik verplaatsen** voor gepland onderhoud, terwijl de gebruikers blijven werken.


{{%  insert-safekit-usage-nl  %}}
 

## Vergelijking: SafeKit vs. de standaard K3s-stack (MetalLB en Longhorn) {#safekit-k3s-ha-comparison}

**Vergelijking: SafeKit vs. de standaard open-source stack (MetalLB + Longhorn)**

Functie | SafeKit (k3s.safe) | MetalLB + Longhorn (standaard Kubernetes)  
---|---|---  
Architectuur | Alles-in-één: netwerk, replicatie en failover in één pakket. | Zelf te bouwen stack: meerdere afzonderlijke pakketten (CNI, CSI, load balancer).  
Hardware | Echte HA met 2 nodes: volledige redundantie zonder derde witness-node. | 3 servernodes met ingebouwde etcd, of 2 servernodes met een externe datastore die zelf hoog beschikbaar moet zijn. Longhorn bewaart standaard 3 replica's.  
Netwerk (VIP) | Native: het virtuele IP wordt beheerd door het besturingssysteem, transparant voor K3s. | Complex: MetalLB moet worden geïnstalleerd met een L2- of BGP-configuratie, met speaker-pods die CPU en RAM gebruiken op elke node.  
Opslag | Synchrone replicatie op byteniveau: realtime replicatie van bestaande mappen, op standaard systeemschijven, met weinig CPU- en netwerkoverhead. | Blokniveau: gedistribueerde blokopslag (Longhorn) met opslagpods, die meer resources gebruiken.  
Failover | Onafhankelijk: SafeKit draait buiten de container-runtime. Het bewaakt het besturingssysteem en de hardware rechtstreeks, dus de failover werkt zelfs als het Kubernetes-control plane of de container-engine vastloopt. | Afhankelijk van de nodedetectie door Kubernetes: een defecte node is na ongeveer 1 minuut NotReady, en pods met een Longhorn-volume starten na ongeveer 5 tot 7 minuten op een andere node opnieuw, met de Longhorn-instelling "Pod Deletion Policy When Node is Down" of een handmatige geforceerde verwijdering.  
Beheer | Eenvoudig: één webconsole, geen Kubernetes-expert nodig. | Gespecialiseerd: vereist goede kennis van YAML, Helm en Kubernetes-controllers.  
  
**Samengevat** is een standaardstack (MetalLB + Longhorn) modulair en geschikt voor Kubernetes-experts, maar de failover van netwerk en opslag hangt af van de nodedetectie door Kubernetes. **SafeKit** werkt als een onafhankelijke laag buiten Kubernetes: het detecteert een defecte node met eigen heartbeats en verplaatst het virtuele IP-adres, MariaDB en de NFS-opslag naar de andere node. Het herstel is automatisch en de gegevens blijven consistent, zonder quorum met 3 nodes en zonder complexe configuratie.

SafeKit heeft ook beperkingen: het cluster heeft maar 2 nodes, en de persistente volumes worden via NFS door de primaire node aangeboden, dus de pods op de secundaire node benaderen ze via het netwerk.

Kubernetes is een geregistreerd handelsmerk van The Linux Foundation.

## Videogids: een SafeKit mirror HA-cluster configureren {#videoguide-safekit-mirror-cluster}

### SafeKit-video: clustering op applicatieniveau (8:48) {#demo-mirror-ha-cluster}

Deze video toont SafeKit-hoge beschikbaarheid voor Microsoft SQL Server, maar geeft ook een goed overzicht van hoe SafeKit K3s beschermt. SafeKit werkt op dezelfde manier voor elke database of kritieke applicatie.

### Hoogtepunten van de video {#video-highlights}

  1. 🎬 [2 nodes met SQL Server](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=0s>) (0:32)
  2. 🎬 [Het cluster en de mirror.safe-module configureren](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=32s>) (3:58)
  3. 🎬 [SQL-replicatie, migratie en failover bij een crash starten en testen](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=270s>) (4:17)

## FAQ: hoe implementeert SafeKit een Kubernetes K3s-cluster voor hoge beschikbaarheid? {#safekit-mirror-k3s-cluster}

### Hoe implementeer ik hoge beschikbaarheid voor een Kubernetes K3s-cluster met 2 nodes? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

Gebruik de **SafeKit k3s.safe mirror-module**. U implementeert een redundante omgeving zonder externe NFS-opslag, zonder externe configuratiedatabase en zonder Kubernetes-expertise.

### Waarom K3s gebruiken voor edge computing en IoT? {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) is de favoriete Kubernetes-engine voor **IoT en edge computing**. Het is een lichte, gecertificeerde distributie die is ontworpen voor omgevingen met beperkte resources. Het is eenvoudiger te beheren dan standaard Kubernetes en blijft volledig compatibel.

### Wat zijn de belangrijkste functies van de k3s.safe mirror-module? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

De k3s.safe-module biedt een complete HA-stack voor K3s:

  * **Twee actieve nodes:** 2 K3s-masters/agents draaien tegelijk en hosten pods.
  * **Databasereplicatie:** realtime replicatie van de MariaDB-configuratiedatabase tussen de nodes.
  * **Persistente opslag:** replicatie van de persistente volumes via een ingebouwde dynamische NFS-provisioner (nfs-client).
  * **Netwerkcontinuïteit:** een virtueel IP-adres geeft clients transparante toegang.
  * **Automatisch herstel:** automatische failover en failback.


### Welke andere applicaties en omgevingen kan SafeKit beschermen? {#beyond-k3s-which-applications-and-environments-can-safekit-protect}

SafeKit is een veelzijdige oplossing voor hoge beschikbaarheid **voor Windows en Linux**. Het biedt **synchrone realtime replicatie** en automatische failover voor veel kritieke workloads:

  * **Virtuele en fysieke omgevingen:** complete virtuele machines met Hyper-V of KVM.
  * **Containers:** Docker- en Podman-omgevingen.
  * **Gegevens en services:** bestandsmappen, services en databases.
  * **Cloudinfrastructuur:** hoge beschikbaarheid voor cloudapplicaties.


SafeKit biedt ook **<span class="notranslate farm-term" translate="no">Farm</span>-clusters**, met native **netwerkloadbalancing en failover** voor stateless applicaties zoals **webservers**.

💡 [Bekijk de volledige lijst met ondersteunde HA-oplossingen.](</nl/solutions/>)


{{%  insert-safekit-hub-nl  %}}

{{%  insert-safekit-4-buttons-nl  %}}
