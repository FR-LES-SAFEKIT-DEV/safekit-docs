---
title: "Kubernetes-K3s-Hochverfügbarkeit mit nur zwei Knoten"
canonical: "https://safekit.eviden.com/de/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/"
description: "K3s-HA auf 2 Knoten mit SafeKit: replizierter MariaDB-Datenspeicher und NFS-Volumes, virtuelle IP und automatisches Failover, ohne etcd-Quorum und ohne Longhorn."
category: "solutions"
lang: "de"
topics: "Einfache K3s-Hochverfügbarkeit: Warum SafeKit statt MetalLB und Longhorn?, Wie funktioniert der SafeKit-Mirror-Cluster mit Kubernetes K3s?, Funktionsweise des Moduls k3s.safe, Vergleich: SafeKit vs. Standard-K3s-Stack (MetalLB und Longhorn), Wann SafeKit für K3s nicht die richtige Wahl ist, FAQ: Wie implementiert SafeKit einen Kubernetes-K3s-Hochverfügbarkeitscluster?, Verwandte Seiten"
hashpart: "safekit-k3s-ha-introduction, safekit-mirror-cluster, k3s-safe-module, safekit-k3s-ha-comparison, safekit-ha-limitations, safekit-mirror-k3s-cluster, related-pages"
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
schemaMentions: [{"name": "MetalLB", "maker": "Cloud Native Computing Foundation"}, {"name": "Longhorn", "maker": "Cloud Native Computing Foundation"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}, {"name": "kube-vip", "maker": "kube-vip project"}]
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

## Funktionsweise des Moduls k3s.safe {#k3s-safe-module}

Das Modul **k3s.safe** ist eine sofort einsatzbereite SafeKit-Konfiguration für einen K3s-Cluster mit 2 Knoten unter Linux. Das mit dem Modul ausgelieferte Skript `k3sconfig.sh` installiert MariaDB, den NFS-Server, SafeKit und K3s auf zwei Knoten mit Ubuntu 24.04 und konfiguriert das Modul.

| Einstellung | Wert in k3s.safe |
|---|---|
| `VIRTUALIP` | Die virtuelle IP-Adresse des Clusters. MariaDB und der NFS-Server lauschen auf dieser Adresse, und die Clients erreichen die K3s-Dienste über sie. |
| K3s-Datenspeicher | K3s speichert den Clusterzustand in **MariaDB** (externer Datenspeicher) statt in etcd. SafeKit repliziert `/var/lib/mysql` und überwacht den Prozess `mariadbd` (Makro `MYSQLPROC`). |
| `STORAGEDIR` | Standardmäßig `/var/SKreplicated-storage`. Der Ordner enthält eine einzige Datei, `replicatedVolume`, die mit einem XFS-Dateisystem formatiert ist. SafeKit repliziert diesen Ordner. |
| `NFSPROVDIR` | Standardmäßig `/var/SKexported-storage`. Der primäre Knoten hängt die Datei des replizierten Volumes in diesen Ordner ein und exportiert sie über NFS. |
| Persistente Volumes | Das Helm-Chart `nfs-subdir-external-provisioner` erstellt die persistenten Volumes (PVs) der Pods auf dieser NFS-Freigabe, mit der Storage-Klasse `nfs-client`. |

Was die Skripte des Moduls tun:

  * **Auf dem primären Knoten (`start_prim`):** Startet MariaDB auf der virtuellen IP, hängt das replizierte Volume ein, startet den NFS-Server und exportiert die Freigabe, startet dann K3s und macht den Knoten wieder planbar (`kubectl uncordon`).
  * **Auf dem sekundären Knoten (`start_second`):** Startet K3s und macht den Knoten wieder planbar. Beide Knoten führen Pods aus.
  * **Beim Stoppen (`stop_prim`):** Leert den Knoten (`kubectl drain`), stoppt K3s, stoppt den NFS-Server und hängt das Volume aus, stoppt dann MariaDB.

Die Skripte lassen sich in der Webkonsole bearbeiten, wenn Ihre Bereitstellung weitere Aktionen erfordert.

### Schutz der Anwendungen, die in K3s laufen {#k3s-application-checkers}

Sie stellen Ihre Anwendungen mit den üblichen Kubernetes-Tools (Helm, YAML) bereit. Verwenden Sie für ihre persistenten Volumes die Storage-Klasse `nfs-client`: Dann repliziert SafeKit ihre Daten. Der Service-Load-Balancer von K3s (Klipper) lauscht auf der virtuellen IP-Adresse, sodass die Benutzer die Anwendungen nach einem Failover unter `http://<virtual-ip>:<port>` erreichen.

  * **Kubernetes-Probes:** K3s startet einen ausgefallenen Pod mit seinen Liveness-Probes neu, auf einem der beiden Knoten.
  * **SafeKit-Checker:** Fügen Sie einen TCP-Checker für die virtuelle IP-Adresse und den Port eines kritischen Dienstes hinzu, oder einen benutzerdefinierten Checker: ein Skript, das die Anwendung testet, zum Beispiel mit einer HTTP-Anfrage. Erkennt ein Checker einen Fehler, startet SafeKit das Modul auf demselben Knoten neu oder führt ein Failover auf den anderen Knoten durch.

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

## Wann SafeKit für K3s nicht die richtige Wahl ist {#safekit-ha-limitations}

  * **Sie benötigen mehr als zwei Knoten oder einen großen Cluster:** Verwenden Sie K3s mit eingebettetem etcd auf drei Serverknoten oder mit einem externen hochverfügbaren Datenspeicher, dazu einen verteilten Speicher wie Longhorn.
  * **Die Pods benötigen sehr schnellen Speicher:** Die persistenten Volumes werden vom primären Knoten über NFS bereitgestellt. Die Pods auf dem sekundären Knoten greifen über das Netzwerk darauf zu. Für I/O-intensive Datenbanken sollten Sie ein Modul auf Anwendungsebene in Betracht ziehen, zum Beispiel das Modul für [PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/) oder [MySQL](/de/solutions/mysql-high-availability-synchronous-replication-failover/) außerhalb von Kubernetes.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die Volumes sind sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s. Da die persistenten Volumes in einer einzigen Volume-Datei liegen, hat die Anzahl der Dateien in den Pods keinen Einfluss.
  * **Ihre Linux-Distribution ist nicht Ubuntu 24.04:** `k3sconfig.sh` ist für Ubuntu 24.04 geschrieben. Passen Sie auf einer anderen Distribution die Paketnamen und Pfade im Skript an.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für Kubernetes K3s](/de/quick-install/safekit-quick-installation-guide-with-kubernetes/#safekit-ha-limitations).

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

### Benötige ich einen dritten Knoten für das Quorum? {#k3s-no-third-node}

Nein. K3s verwendet MariaDB statt eingebettetem etcd als Datenspeicher und benötigt daher kein etcd-Quorum mit 3 Knoten. SafeKit repliziert MariaDB zwischen den beiden Knoten und löst Netzwerkisolation mit seinem Split-Brain-Checker. Sie können einen Split-Brain-Checker hinzufügen, der ein robustes Element des Netzwerks anpingt, zum Beispiel einen Router.

### Was passiert mit den Pods des ausgefallenen Knotens? {#k3s-pods-after-failover}

Der K3s-Server auf dem verbleibenden Knoten läuft weiter, weil sein Datenspeicher und die persistenten Volumes nach dem Failover bereits auf diesem Knoten liegen. Er plant die Pods des ausgefallenen Knotens neu ein. Wenn dieser Knoten primär wird, entfernt das Modul den anderen Knoten aus dem Cluster, damit Kubernetes nicht auf das Knoten-Timeout wartet.

### Welche Storage-Klasse müssen meine Anwendungen verwenden? {#k3s-storage-class}

Die Storage-Klasse `nfs-client`, die das Chart nfs-subdir-external-provisioner erstellt. Volumes, die mit einer anderen Storage-Klasse erstellt werden, zum Beispiel mit dem local-path-Provisioner von K3s, liegen auf der lokalen Festplatte eines einzigen Knotens und werden nicht repliziert.

### Gibt es eine einfachere Lösung ohne Kubernetes? {#k3s-simpler-without-kubernetes}

Ja. Wenn Sie weder die Kubernetes-API noch Helm-Charts noch automatische Planung benötigen, führen Sie Ihre Container direkt mit [Docker](/de/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/) oder [Podman](/de/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/) und dem generischen Modul mirror.safe aus. Sie stellen ein Modul pro Container oder Containergruppe bereit, mit eigener virtueller IP-Adresse und eigenen replizierten Volumes. Einige Container laufen auf Server 1, andere auf Server 2, sodass beide Server aktiv sind (Aktiv-aktiv). Jedes Modul führt das Failover unabhängig auf den anderen Server aus. Sie müssen weder eine Kubernetes-Control-Plane noch einen Datenspeicher noch eine NFS-Schicht verwalten. Dafür legen Sie fest, welcher Server welchen Container ausführt: Es gibt keine automatische Planung oder Skalierung.

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: Kubernetes K3s (k3s.safe)](/de/quick-install/safekit-quick-installation-guide-with-kubernetes/)
  * [Hochverfügbarkeit für Docker](/de/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/)
  * [Hochverfügbarkeit für Podman](/de/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit für KVM](/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

{{%  insert-safekit-4-buttons-de  %}}
