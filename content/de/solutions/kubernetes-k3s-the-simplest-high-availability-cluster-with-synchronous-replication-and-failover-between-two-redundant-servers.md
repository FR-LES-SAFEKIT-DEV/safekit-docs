---
title: "Kubernetes-K3s-Hochverfügbarkeit mit nur zwei Knoten"
canonical: "https://safekit.eviden.com/de/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "Kubernetes-K3s-Hochverfügbarkeit auf zwei Knoten mit SafeKit: synchrone Replikation und automatisches Failover, ohne externen Speicher und ohne etcd-Quorum."
category: "solutions"
lang: "de"
topics: "Einfache K3s-Hochverfügbarkeit: Warum SafeKit statt MetalLB und Longhorn?, Wie funktioniert der SafeKit-Mirror-Cluster mit Kubernetes K3s?, Einschränkungen der SafeKit-Hochverfügbarkeit, Vergleich: SafeKit vs. Standard-K3s-Stack (MetalLB und Longhorn), Videoanleitung: Konfiguration eines SafeKit-Mirror-HA-Clusters, FAQ: Wie implementiert SafeKit einen Kubernetes-K3s-Hochverfügbarkeitscluster?"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, safekit-ha-limitations, safekit-k3s-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-k3s-cluster"
image: "/images/en/safekit-high-availability-solutions-containers.jpg"
display_image: "/images/en/safekit-high-availability-solutions-containers.webp"
image_alt: "Container-Hochverfügbarkeit mit SafeKit: Container werden zwischen zwei Servern in Echtzeit repliziert und automatisch übernommen"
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

# Kubernetes-K3s-Hochverfügbarkeit mit nur zwei Knoten {#kubernetes-k3s-high-availability-with-just-two-nodes}

<div class="hero">

<div class="hero-copy">

Kubernetes-K3s-Hochverfügbarkeit auf zwei Knoten mit SafeKit: synchrone Replikation und automatisches Failover, ohne externen Speicher und ohne etcd-Quorum.

</div>

![Container-Hochverfügbarkeit mit SafeKit: Container werden zwischen zwei Servern in Echtzeit repliziert und automatisch übernommen](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit-Architektur für K3s-Hochverfügbarkeit mit 2 Knoten: virtuelle IP, Echtzeitreplikation und automatisches Failover](/images/de/safekit-mirror-k3s-1024.svg "w:512")

**Shared-Nothing-Hochverfügbarkeit (HA) für K3s-Cluster mit 2 Knoten**

## Einfache K3s-Hochverfügbarkeit: Warum SafeKit statt MetalLB und Longhorn? {#safekit-k3s-ha-introduction}

Die üblichen Open-Source-Erweiterungen für die Hochverfügbarkeit von K3s (MetalLB oder kube-vip für die virtuelle IP, Longhorn für replizierten Speicher) funktionieren gut in großen Rechenzentren, sind aber für On-Premises-Standorte mit 2 Knoten komplex. **SafeKit** ersetzt diese separaten Netzwerk- und Speichertools durch eine einzige Hochverfügbarkeits-Engine.

### Warum SafeKit für K3s-Hochverfügbarkeit (HA) mit 2 Knoten? {#why-use-safekit-for-2-node-k3s-high-availability-ha}

  * **Echte Hochverfügbarkeit mit 2 Knoten:** SafeKit bietet vollständige Redundanz mit nur **2 Knoten**. Sie benötigen keinen dritten Knoten für das _etcd_-Quorum.
  * **Kein Datenverlust (RPO=0):** Die **synchrone Replikation auf Byte-Ebene** ersetzt schweren Blockspeicher, mit der Leistung lokaler SSDs.
  * **Replikation auf Dateiebene:** Die Replikation ist für die Anwendung transparent. SafeKit schützt die Datenbanken und alle zugehörigen Ordner und Daten. Sie replizieren die vorhandenen Ordner dort, wo sie installiert sind, auch auf der **Systemfestplatte**.
  * **Integrierte virtuelle IP (VIP):** SafeKit verwaltet die IP-Adresse des Clusters auf Kernel-Ebene. Sie müssen **MetalLB** nicht konfigurieren.
  * **Automatisches Failover und Failback:** Fällt ein Knoten aus, übernimmt der andere Knoten sofort. Ist der ausgefallene Knoten repariert, **resynchronisiert SafeKit die Daten automatisch**, ohne manuellen Eingriff.
  * **Sehr geringer Overhead:** SafeKit benötigt weder Speicher-Pods (CSI/Longhorn) noch Netzwerk-Pods (CNI/MetalLB). Mehr RAM und CPU bleiben für Ihre Anwendungen verfügbar.
  * **Für IT-Generalisten:** Eine **einfache Webkonsole** und automatische Bereitstellungsskripte ersetzen komplexes **Infrastruktur-YAML** für Netzwerk und Speicher. Sie konzentrieren sich auf Ihre Anwendungen.


<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-kubernetes/">⚡ Schnellinstallationsanleitung für einen Kubernetes-HA-Cluster ></a>

## Wie funktioniert der SafeKit-Mirror-Cluster mit Kubernetes K3s? {#safekit-mirror-cluster}

### Wie sorgt SafeKit für K3s-Hochverfügbarkeit? {#safekit-k3s-architecture-table}

**Architektur und Redundanz eines K3s-Clusters mit 2 Knoten und SafeKit**

K3s-Cluster mit 2 Knoten | SafeKit PRIM (primärer Knoten) | SafeKit SECOND (sekundärer Knoten)  
---|---|---  
Workload | Die K3s-Master- und Agent-Dienste sind aktiv: Sie verwalten den Cluster und führen Pods aus. | Die K3s-Master- und Agent-Dienste sind ebenfalls aktiv: Sie teilen sich die Last und sorgen für Hochverfügbarkeit.  
NFS-Speicher und PVs |  • Hostet die virtuelle IP und den NFS-Port<br>• Verwaltet die aktiven NFS-Exports<br>• Speichert die persistenten K3s-Volumes (PVs)  | Synchrone Spiegelung: SafeKit repliziert alle persistenten Volumes in Echtzeit, ohne Datenverlust.  
Konfigurationsdatenbank |  • Hostet die virtuelle IP und den MariaDB-Port<br>• Verwaltet die aktive K3s-Konfigurationsdatenbank  | Datenbankreplikation: Die MariaDB-Datenbank wird synchron gespiegelt, sodass der Clusterzustand bei einem Failover erhalten bleibt.  
  
**Automatisches Failover:** Fällt der primäre Knoten aus, verschiebt SafeKit die virtuellen IPs und die Speicherdienste automatisch auf den sekundären Knoten. Der K3s-Cluster läuft weiter.

### Schritt 1: Dateireplikation auf Byte-Ebene in einem Mirror-Cluster {#step-1-byte-level-file-replication-in-a-mirror-cluster}

Dieser Schritt zeigt die Hochverfügbarkeitsarchitektur zwischen **Server 1 (PRIM)** und **Server 2 (SECOND)**. Beide Server führen die K3s-Master- und Agent-Komponenten aus, wie in der [Architekturtabelle](#safekit-k3s-architecture-table) gezeigt.


![Dateireplikation auf Byte-Ebene in einem Kubernetes-K3s-Mirror-Cluster](/images/en/safekit-prim-second-300.png "w:300")


Die **virtuelle IP (VIP)**, der **persistente NFS-Speicher** und **MariaDB** sind nur auf Server 1 (PRIM) aktiv. Die K3s-Master auf beiden Knoten lesen den Clusterzustand über die virtuelle IP und den MariaDB-Port. SafeKit sorgt für die [synchrone Replikation](</de/best-practises/synchronous-replication-vs-asynchronous-replication/>) von MariaDB und der persistenten NFS-Dateien: **Nach einem Ausfall gehen keine Daten verloren (RPO=0)**.

Die K3s-Master verteilen die Last auf beide Knoten (oder mehr), indem sie direkt mit den K3s-Agents kommunizieren. Externe Clients verbinden sich mit der [virtuellen IP-Adresse des Clusters](</de/best-practises/how-a-virtual-ip-address-works/>) auf dem PRIM-Knoten. Mit den Standardmechanismen von Kubernetes leitet der K3s-Master den Datenverkehr an die Pods auf den verschiedenen Knoten weiter. Die Pods greifen außerdem über die virtuelle IP und den NFS-Port auf ihre **persistenten Volumes (PVs)** auf dem PRIM-Server zu.

### Schritt 2: Automatisches Failover und Dienstkontinuität {#step-2-automatic-failover-and-service-continuity}

Fällt **Server 1 (PRIM)** aus, übernimmt **Server 2 (SECOND)** automatisch den Cluster.


![Failover in einem Kubernetes-K3s-Mirror-Cluster](/images/en/safekit-stop-alone-300.png "w:300")


SafeKit erkennt den Ausfall und verschiebt die **virtuelle IP-Adresse** des Clusters sofort auf Server 2. Dann startet es die lokalen **MariaDB**- und **NFS-Dienste**. Dank der synchronen Replikation aus Schritt 1 sind alle MariaDB-Datenbanken und NFS-Dateien der persistenten Volumes (PVs) auf Server 2 bereits aktuell: Es gehen keine Daten verloren.

Der Clusterzustand bleibt erhalten, daher läuft der **K3s-Master** auf Server 2 weiter. Er erkennt, dass der Agent von Server 1 verloren ist, und plant die betroffenen Pods automatisch auf den verbleibenden K3s-Agents neu ein. Die gesamte Failover-Zeit (RTO) ist die Zeit zur Erkennung des Ausfalls (standardmäßig 30 Sekunden) plus die Startzeit von K3s auf dem sekundären Knoten.

Solange Server 1 ausgefallen ist, laufen MariaDB und NFS auf Server 2 weiter und schreiben Änderungen nur lokal.

### Schritt 3: Failback und automatische Wiedereingliederung {#step-3-failback-and-automatic-reintegration}

Das **Failback** erfolgt, wenn Server 1 nach Behebung des Problems neu startet. SafeKit resynchronisiert die MariaDB- und NFS-Dateien automatisch und kopiert nur die Daten, die während des Ausfalls auf Server 2 geändert wurden. Die Wiedereingliederung **unterbricht den Dienst nicht**: K3s-Master und -Agent laufen auf Server 2 weiter.


![Automatische Resynchronisation und Failback in einem K3s-Mirror-Cluster](/images/en/safekit-resynchro-alone-300.png "w:300")


SafeKit passt die Wiederherstellungszeit an die Art an, wie der Server gestoppt wurde:

  * **Sauberes Herunterfahren:** Wurde SafeKit auf Server 1 normal gestoppt, werden nur die geänderten Bereiche in den Dateien resynchronisiert, mithilfe von **Bitmaps zur Änderungsverfolgung**. Die Wiedereingliederung ist sehr schnell.
  * **Systemabsturz (zum Beispiel Stromausfall):** Wurde Server 1 nicht ordnungsgemäß gestoppt, werden die Bitmaps aus Sicherheitsgründen nicht verwendet. SafeKit resynchronisiert alle nach dem letzten Synchronisationspunkt geänderten Dateien und garantiert so die **vollständige Datenintegrität**.


### Schritt 4: Hochverfügbarkeit und Lastverteilung wiederhergestellt {#step-4-restoring-high-availability-and-load-distribution}

Nach der Wiedereingliederung ist der Cluster wieder im **vollständigen Spiegelmodus**, wie in Schritt 1. Die Hochverfügbarkeit ist wiederhergestellt: **MariaDB** und **NFS** bleiben auf Server 2 aktiv, und SafeKit repliziert alle Dateiänderungen in Echtzeit auf Server 1.


![Rückkehr zum Normalbetrieb in einem Kubernetes-K3s-Mirror-Cluster](/images/en/safekit-second-prim-300.png "w:300")


**K3s-Master** und **K3s-Agent** starten auf Server 1 automatisch neu. Der Kubernetes-Scheduler sieht Server 1 wieder als gesunden Knoten und kann Pods zurückverschieben, um die Last auf beide Server zu verteilen.

Soll MariaDB und NFS wieder auf Server 1 laufen (seine ursprüngliche PRIM-Rolle), kann der Administrator zu einem geeigneten Zeitpunkt manuell in der Webkonsole ein **Umschalten** starten oder es in der Konfiguration automatisieren.

### Wie konfiguriert man einen SafeKit-Mirror-Cluster? {#safekit-mirror-cluster-configure}


![SafeKit-Webkonsole: Konfiguration eines Mirror-Clusters mit Heartbeat-Netzwerken, virtueller IP und Echtzeit-Replikation von Ordnern](/images/en/safekit-mirror-cluster-config.png "w:763")


Mit der **SafeKit-Webkonsole** richten Sie Hochverfügbarkeit für Ihre kritischen Anwendungen ein. In wenigen Schritten konfigurieren Sie einen **SafeKit-Mirror-Cluster**:

  * **Failover der Anwendung (Registerkarte Macros):** die Dienste der Anwendung, die nach einem Ausfall automatisch neu gestartet werden.
  * **Heartbeat-Netzwerk(e):** der oder die Netzwerkpfade, über die sich die Knoten gegenseitig überwachen und über das Failover entscheiden.
  * **Virtuelle IP:** Die virtuelle IP (VIP) ermöglicht es den Clients, sich nach einem Failover transparent neu zu verbinden.
  * **Echtzeit-Replikation:** die kritischen Ordner, die repliziert werden, mit synchroner Replikation auf Byte-Ebene.
  * **Checker:** Sie überwachen die Anwendung und starten eine automatische Wiederherstellung, wenn ein Prozess ausfällt.


Der SafeKit-Cluster enthält einen Split-Brain-Checker, der Netzwerkisolation ohne dritte Witness-Maschine und ohne zusätzliches Heartbeat-Netzwerk behandelt. Mehr über [Heartbeat, Failover und Quorum in einem Cluster](</de/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>).

### Wie überwacht man einen SafeKit-Mirror-Cluster? {#safekit-mirror-cluster-monitoring}


![SafeKit-Webkonsole: Echtzeitüberwachung eines Mirror-Clusters mit 2 Knoten in den Zuständen PRIM und SECOND mit aktiver Replikation](/images/en/safekit-mirror-cluster-monitor.png "w:478")


Die **SafeKit-Konsole** bietet eine einheitliche Sicht auf Ihre Hochverfügbarkeitsinfrastruktur. Administratoren sehen den **Zustand** des Clusters und verfolgen die Datensynchronisation in Echtzeit.

Bei einem Mirror-Cluster mit 2 Knoten zeigt die Konsole die Rolle jedes Servers:

  * **PRIM (primär):** der aktive Knoten, der die Anwendung ausführt und die virtuelle IP hält. Er schreibt auf seine lokale Festplatte und repliziert in Echtzeit auf den sekundären Knoten.
  * **SECOND (sekundär):** der Standby-Knoten, der die synchronen Aktualisierungen auf Byte-Ebene empfängt. Er ist bereit, sofort zu übernehmen, wenn der primäre Knoten ausfällt.
  * **ALONE-Zustand:** zeigt, dass der Cluster auf einem einzigen Knoten läuft (zum Beispiel während einer Wartung oder nach einem Ausfall): Die Redundanz ist vorübergehend verloren.
  * **Fortschritt der Resynchronisation:** Kommt ein ausgefallener Knoten zurück, ist sein Zustand orange, während die Daten im Hintergrund resynchronisiert werden, ohne Ausfallzeit.


Mit der Konsole können Sie außerdem die **primäre Rolle mit einem Klick verschieben**, für geplante Wartungen, während die Benutzer weiterarbeiten.


{{%  insert-safekit-usage-de  %}}
 

## Vergleich: SafeKit vs. Standard-K3s-Stack (MetalLB und Longhorn) {#safekit-k3s-ha-comparison}

**Vergleich: SafeKit vs. Standard-Open-Source-Stack (MetalLB + Longhorn)**

Merkmal | SafeKit (k3s.safe) | MetalLB + Longhorn (Standard-Kubernetes)  
---|---|---  
Architektur | All-in-One: Netzwerk, Replikation und Failover in einem einzigen Paket. | Selbst aufzubauender Stack: mehrere separate Pakete (CNI, CSI, Load Balancer).  
Hardware | Echte HA mit 2 Knoten: vollständige Redundanz ohne dritten Witness-Knoten. | 3 Serverknoten mit eingebettetem etcd oder 2 Serverknoten mit einem externen Datenspeicher, der selbst hochverfügbar sein muss. Longhorn hält standardmäßig 3 Replikate.  
Netzwerk (VIP) | Nativ: Die virtuelle IP wird vom Betriebssystem verwaltet, transparent für K3s. | Komplex: MetalLB muss mit einer L2- oder BGP-Konfiguration installiert werden, mit Speaker-Pods, die auf jedem Knoten CPU und RAM verbrauchen.  
Speicher | Synchrone Replikation auf Byte-Ebene: Echtzeitreplikation vorhandener Ordner auf Standard-Systemfestplatten, mit geringer CPU- und Netzwerklast. | Blockebene: verteilter Blockspeicher (Longhorn) mit Speicher-Pods, die mehr Ressourcen verbrauchen.  
Failover | Unabhängig: SafeKit läuft außerhalb der Container-Runtime. Es überwacht Betriebssystem und Hardware direkt, sodass das Failover auch funktioniert, wenn die Kubernetes-Control-Plane oder die Container-Engine hängt. | Abhängig von der Knotenerkennung durch Kubernetes: Ein ausgefallener Knoten ist nach etwa 1 Minute NotReady, und Pods mit einem Longhorn-Volume starten nach etwa 5 bis 7 Minuten auf einem anderen Knoten neu, mit der Longhorn-Einstellung „Pod Deletion Policy When Node is Down“ oder einem manuellen erzwungenen Löschen.  
Verwaltung | Einfach: eine einzige Webkonsole, kein Kubernetes-Experte nötig. | Spezialisiert: erfordert gute Kenntnisse von YAML, Helm und Kubernetes-Controllern.  
  
**Zusammengefasst** ist ein Standard-Stack (MetalLB + Longhorn) modular und für Kubernetes-Experten geeignet, aber das Failover von Netzwerk und Speicher hängt von der Knotenerkennung durch Kubernetes ab. **SafeKit** läuft als unabhängige Schicht außerhalb von Kubernetes: Es erkennt einen ausgefallenen Knoten mit eigenen Heartbeats und verschiebt die virtuelle IP, MariaDB und den NFS-Speicher auf den anderen Knoten. Die Wiederherstellung erfolgt automatisch und die Daten bleiben konsistent, ohne 3-Knoten-Quorum und ohne komplexe Konfiguration.

SafeKit hat auch Grenzen: Der Cluster hat nur 2 Knoten, und die persistenten Volumes werden vom primären Knoten über NFS bereitgestellt, sodass die Pods auf dem sekundären Knoten über das Netzwerk darauf zugreifen.

Kubernetes ist eine eingetragene Marke der Linux Foundation.

## Videoanleitung: Konfiguration eines SafeKit-Mirror-HA-Clusters {#videoguide-safekit-mirror-cluster}

### SafeKit-Video: Clustering auf Anwendungsebene (8:48) {#demo-mirror-ha-cluster}

Dieses Video zeigt die SafeKit-Hochverfügbarkeit für Microsoft SQL Server, gibt aber auch einen guten Überblick darüber, wie SafeKit K3s schützt. SafeKit funktioniert für jede Datenbank und jede kritische Anwendung auf die gleiche Weise.

### Highlights des Videos {#video-highlights}

  1. 🎬 [2 Knoten mit SQL Server](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=0s>) (0:32)
  2. 🎬 [Cluster und Modul mirror.safe konfigurieren](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=32s>) (3:58)
  3. 🎬 [SQL-Replikation, Migration und Failover bei Absturz starten und testen](<https://www.youtube.com/watch?v=T_6PsS4f9OQ&t=270s>) (4:17)

## FAQ: Wie implementiert SafeKit einen Kubernetes-K3s-Hochverfügbarkeitscluster? {#safekit-mirror-k3s-cluster}

### Wie implementiere ich Hochverfügbarkeit für einen Kubernetes-K3s-Cluster mit 2 Knoten? {#how-do-i-implement-high-availability-for-a-2-node-kubernetes-k3s-cluster}

Verwenden Sie das **SafeKit-Mirror-Modul k3s.safe**. Sie stellen eine redundante Umgebung bereit, ohne externen NFS-Speicher, ohne externe Konfigurationsdatenbank und ohne Kubernetes-Fachwissen.

### Warum K3s für Edge Computing und IoT verwenden? {#why-use-k3s-for-edge-and-iot-computing}

[K3s](<https://k3s.io/>) ist die bevorzugte Kubernetes-Engine für **IoT und Edge Computing**. Es ist eine schlanke, zertifizierte Distribution für Umgebungen mit begrenzten Ressourcen. Es ist einfacher zu betreiben als Standard-Kubernetes und bleibt voll kompatibel.

### Was sind die wichtigsten Funktionen des Mirror-Moduls k3s.safe? {#what-are-the-key-features-of-the-k3ssafe-mirror-module}

Das Modul k3s.safe bietet einen vollständigen HA-Stack für K3s:

  * **Zwei aktive Knoten:** 2 K3s-Master/-Agents laufen gleichzeitig und hosten Pods.
  * **Datenbankreplikation:** Echtzeitreplikation der MariaDB-Konfigurationsdatenbank zwischen den Knoten.
  * **Persistenter Speicher:** Replikation der persistenten Volumes über einen integrierten dynamischen NFS-Provisioner (nfs-client).
  * **Netzwerkkontinuität:** Eine virtuelle IP-Adresse bietet den Clients transparenten Zugriff.
  * **Automatische Wiederherstellung:** automatisches Failover und Failback.


### Welche anderen Anwendungen und Umgebungen kann SafeKit schützen? {#beyond-k3s-which-applications-and-environments-can-safekit-protect}

SafeKit ist eine vielseitige Hochverfügbarkeitslösung **für Windows und Linux**. Sie bietet **synchrone Echtzeitreplikation** und automatisches Failover für viele kritische Workloads:

  * **Virtuelle und physische Umgebungen:** vollständige virtuelle Hyper-V- oder KVM-Maschinen.
  * **Container:** Docker- und Podman-Umgebungen.
  * **Daten und Dienste:** Dateiverzeichnisse, Dienste und Datenbanken.
  * **Cloud-Infrastruktur:** Hochverfügbarkeit für Cloud-Anwendungen.


SafeKit bietet außerdem **<span class="notranslate farm-term" translate="no">Farm</span>-Cluster** mit nativem **Netzwerk-Lastausgleich und Failover** für zustandslose Anwendungen wie **Webserver**.

💡 [Siehe die vollständige Liste der unterstützten HA-Lösungen.](</de/solutions/>)


{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}
