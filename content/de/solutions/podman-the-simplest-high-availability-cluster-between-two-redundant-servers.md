---
title: "Podman-Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/"
description: "Podman-Hochverfügbarkeit mit SafeKit: eine einfache Kubernetes-Alternative mit synchroner Replikation, Failover und Aktiv-aktiv auf 2 Servern."
category: "solutions"
lang: "de"
topics: "So funktioniert der SafeKit-Mirror-Cluster ohne SAN mit Podman, Wie funktioniert der SafeKit-Mirror-Cluster für Podman?, Einschränkungen der SafeKit-Hochverfügbarkeit, Vergleich: SafeKit und Container-Orchestratoren (Kubernetes/Docker Swarm/Nomad), Vergleich: SafeKit-Cluster ohne SAN vs. herkömmliche Podman-HA, Vergleich: SafeKit vs. Open-Source-Linux-HA (Pacemaker/Corosync/DRBD), Zusammenfassung: Podman-Hochverfügbarkeit, FAQ: Wie implementiert SafeKit Hochverfügbarkeit für Podman?"
hashpart: "how-the-sanless-safekit-mirror-cluster-works-with-podman, safekit-mirror-cluster, safekit-ha-limitations, safekit-vs-container-orchestrators, safekit-podman-comparison, safekit-vs-linux-ha-stack, podman-ha-summary-quick-installation-guide, how-safekit-implements-podman-ha"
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
schemaApplications: ["Podman"]
schemaMentions: [{"name": "Kubernetes", "maker": "The Linux Foundation"}, {"name": "Docker Swarm", "maker": "Docker, Inc."}, {"name": "HashiCorp Nomad", "maker": "HashiCorp"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
translation: "manual 2026-11-30 | glossary 2026-11-25.4"
---

# Podman-Hochverfügbarkeit ohne Datenverlust {#podman-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Podman-Hochverfügbarkeit mit SafeKit: eine einfache Kubernetes-Alternative mit synchroner Replikation, Failover und Aktiv-aktiv auf 2 Servern.

</div>

![Container-Hochverfügbarkeit mit SafeKit: Container werden zwischen zwei Servern in Echtzeit repliziert und automatisch übernommen](/images/en/safekit-high-availability-solutions-containers.webp)

</div>

![SafeKit-Podman-Aktiv-aktiv-Cluster: Container 1 ist auf Server 1 primär und Container 2 auf Server 2, jeweils in Echtzeit auf den anderen Server repliziert](/images/de/safekit-podman-active-active-720-720.svg "w:512")

**Hochverfügbarkeit für Podman-Container mit der SafeKit-Architektur ohne SAN.**

Sie können mehrere Container im selben 2-Knoten-Cluster betreiben. Stellen Sie das Modul **mirror.safe** mehrmals unter verschiedenen Namen bereit, ein Modul pro Container oder Containergruppe. Jedes Modul hat eine eigene virtuelle IP-Adresse, eigene replizierte Verzeichnisse und eigene Neustartskripte.

Jedes Modul repliziert die Daten seines Containers in Echtzeit und führt das Failover unabhängig aus. Container 1 kann auf Server 1 laufen, während Container 2 auf Server 2 läuft: Beide Server sind aktiv und teilen sich die Last. Das ist ein **Aktiv-aktiv-Cluster**. Fällt ein Server aus, führt der andere Server alle Container aus.

Mit der SafeKit-Webkonsole können Sie jedes Modul von einem Server auf den anderen verschieben, um die Last zu verteilen. Dimensionieren Sie jeden Server so, dass er nach einem Failover alle Container allein ausführen kann. Ein Cluster kann bis zu 32 Mirror-Module ausführen.

Dies ist eine einfache Alternative zu **Kubernetes** für Standorte mit zwei Servern. Sie hat klare Grenzen: Die Lastverteilung ist statisch (Sie legen fest, welcher Server welchen Container ausführt), der Cluster hat nur 2 Knoten, und es gibt keine automatische Planung oder Skalierung der Container. Dafür ist sie viel einfacher bereitzustellen und zu betreiben: keine Control Plane, kein etcd-Quorum mit 3 Knoten und weder Ingress noch eine verteilte Speicherschicht, die verwaltet werden müssen. Wenn Sie Kubernetes auf zwei Servern benötigen, lesen Sie [Kubernetes-K3s-Hochverfügbarkeit mit nur zwei Knoten](</de/solutions/kubernetes-k3s-the-simplest-high-availability-cluster-with-synchronous-replication-and-failover-between-two-redundant-servers/>).

## So funktioniert der SafeKit-Mirror-Cluster ohne SAN mit Podman {#how-the-sanless-safekit-mirror-cluster-works-with-podman}

SafeKit ist eine einfache Hochverfügbarkeitslösung für Container. Sie ist für Organisationen gedacht, denen **Kubernetes** für lokale oder Edge-Workloads zu schwer oder zu komplex ist.

**SafeKit** bietet einen **Hochverfügbarkeitscluster mit 2 Knoten für Podman** unter Linux, in einer einzigen Software. Er ersetzt den komplexen Linux-HA-Stack, den Sie selbst aufbauen müssen: **Corosync** für die Knotenmitgliedschaft, **Pacemaker** für die Ressourcenverwaltung und **DRBD** für die Replikation auf Blockebene.

SafeKit nutzt synchrone Echtzeitreplikation und eine **automatisch umgeschaltete virtuelle IP-Adresse**. Das Ergebnis ist ein **Cluster ohne SAN**: Es wird kein teurer gemeinsamer Speicher benötigt. Clients verbinden sich transparent neu, das Failover erfolgt schnell und automatisch, und es gibt **keinen Datenverlust (RPO=0)**.

  * ✅ **Alternative zu Kubernetes:** Hochverfügbarkeit für Container ohne das Netzwerk (Ingress, Load Balancer) und die Orchestrierung von Kubernetes.
  * ✅ **Einfache Architektur:** Eine einzige Software ersetzt Corosync, Pacemaker und DRBD.
  * ✅ **Kein gemeinsamer Speicher:** Architektur ohne SAN mit lokalen Festplatten und Replikation auf Byte-Ebene.
  * ✅ **Automatisches Failover der virtuellen IP (VIP):** Clients verbinden sich nach einem Failover transparent neu.
  * ✅ **Synchrone Replikation:** kein Datenverlust (RPO=0) zwischen den beiden Knoten.
  * ✅ **Automatisches Failover und Failback:** Die Anwendung startet schnell auf dem anderen Knoten neu, ohne manuelle Skripte.



<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-podman/">⚡ Schnellinstallationsanleitung für HA mit Podman ></a>

{{%  insert-safekit-mirror-de app="Podman"  %}}

{{%  insert-safekit-usage-de  %}}
 

## Vergleich: SafeKit und Container-Orchestratoren (Kubernetes/Docker Swarm/Nomad) {#safekit-vs-container-orchestrators}

Kriterium | SafeKit | Kubernetes | Docker Swarm | HashiCorp Nomad  
---|---|---|---|---  
Mindestanzahl Knoten für HA | 2 | 3 Control-Plane-Knoten (etcd-Quorum) | 3 Manager (Raft-Quorum) | 3 Server (Raft-Quorum)  
Replikation persistenter Daten | Integriert: synchrone Replikation | Separate Speicherschicht: SAN/NAS oder verteilter Speicher (CSI) | Externer Speicher (Volume-Plugins oder CSI) | Externer Speicher (CSI-Plugins)  
Lastverteilung | Statisch: Sie wählen den Server jedes Containers | Automatische Planung und Skalierung | Automatische Planung replizierter Dienste | Automatische Planung  
Bereitstellung und Betrieb | Einfach: ein Produkt und eine Webkonsole | Komplex: Control Plane, Netzwerk und Speicher zu verwalten | Einfacher als Kubernetes | Einfacher als Kubernetes  

Kubernetes ist eine eingetragene Marke der Linux Foundation. Docker und Docker Swarm sind Marken von Docker, Inc. HashiCorp und Nomad sind Marken von HashiCorp, Inc. DRBD ist eine eingetragene Marke von LINBIT.

## Vergleich: SafeKit-Cluster ohne SAN vs. herkömmliche Podman-HA {#safekit-podman-comparison}

Merkmal | Herkömmliche HA (Kubernetes / gemeinsamer Speicher) | SafeKit (Mirror ohne SAN)  
---|---|---  
Speicherarchitektur | Erfordert ein teures **SAN oder NAS** (gemeinsame Festplatte) | Shared-Nothing: nur lokale Festplatten  
Replikationsart | Oft auf Blockebene (komplex zu konfigurieren) | Dateireplikation auf Byte-Ebene (transparent)  
Datenkonsistenz | Hängt von der Zuverlässigkeit des externen Speichers ab | Synchrone Replikation (RPO=0)  
Netzwerkeinrichtung | Komplex (Load Balancer, Ingress usw.) | Automatisches Failover der virtuellen IP (VIP)  
Erforderliche Kenntnisse | Experte (Kubernetes- und Cluster-Spezialisten) | Einfach: keine besonderen Kenntnisse erforderlich  
Failback | Manuelle oder komplexe Resynchronisation | Automatische Resynchronisation der geänderten Daten  
  
## Vergleich: SafeKit vs. Open-Source-Linux-HA (Pacemaker/Corosync/DRBD) {#safekit-vs-linux-ha-stack}

Merkmal | Linux-HA-Stack (Pacemaker + Corosync + DRBD) | SafeKit (Mirror ohne SAN)  
---|---|---  
Architektur | Modular: 3 oder mehr separate Tools und Kernelmodule zu verwalten. | All-in-One: eine einzige Software für Replikation und Failover.  
Replikationsebene | Blockebene (DRBD): repliziert die gesamte Partition bzw. das gesamte Volume. | Byte-Ebene (SafeKit): repliziert nur die geänderten Daten in den Dateien.  
Konfiguration | Komplex: Kommandozeilen-Know-how ist nötig, um Reihenfolgeregeln (virtuelle IP, Mounts), Wiederherstellungsskripte und Quorum-/Fencing-Regeln zu programmieren. | Einfach: Webkonsole und sofort einsetzbare Anwendungsmodule.  
Fencing (STONITH) | Erforderlich, um Datenbeschädigung zu verhindern: STONITH (Shoot The Other Node In The Head) schaltet den ausgefallenen Server über ein Fencing-Gerät ab oder startet ihn neu, zum Beispiel über den Management-Controller des Servers (IPMI/iDRAC/iLO), einen Watchdog mit SBD oder eine Cloud-API. | Softwarebasiert: [Split-Brain-Auflösung ohne zusätzliche Hardware.](</de/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)  
Failback | Manuell und technisch: Risiko von Datenabweichungen oder Split-Brain bei der Resynchronisation. | Automatisch und transparent: Resynchronisation im Hintergrund und sicherer Failback.  
Wartung | Spezialkenntnisse sind nötig, um jede Komponente zu aktualisieren und Fehler zu beheben. | Einfach zu warten durch Systemadministratoren mit der Webkonsole.  
  
## Zusammenfassung: Podman-Hochverfügbarkeit {#podman-ha-summary-quick-installation-guide}

**SafeKit** bietet einen einfachen **HA-Cluster mit 2 Knoten für Podman**. Er ist eine schlanke **Alternative zu Kubernetes** für kritische Workloads. Er ersetzt den komplexen Stack aus **Corosync, Pacemaker und DRBD** und benötigt keinen teuren gemeinsamen **SAN/NAS**-Speicher.

Mit **synchroner Echtzeitreplikation** und **automatischem Failover der virtuellen IP (VIP)** gewährleistet SafeKit **keinen Datenverlust (RPO=0)** und eine transparente Wiederherstellung der Anwendung. Es ist die richtige Lösung für Organisationen, die **Hochverfügbarkeit ohne SAN** mit wenig Konfiguration und Verwaltung benötigen.

## FAQ: Wie implementiert SafeKit Hochverfügbarkeit für Podman? {#how-safekit-implements-podman-ha}

### Wie erreiche ich Hochverfügbarkeit für Podman auf zwei Servern? {#how-can-i-achieve-high-availability-for-podman-on-two-servers}

**SafeKit** bietet Hochverfügbarkeit zwischen zwei redundanten Servern, ohne gemeinsame Festplatte. Sie konfigurieren die **Echtzeitreplikation** der Verzeichnisse, die die persistenten Daten der Container enthalten. Fällt ein Server aus, führt SafeKit automatisch ein Failover durch und startet die Container in wenigen Sekunden auf dem anderen Server neu.

### Wie funktioniert das automatische Netzwerk-Failover für Podman-Container? {#how-does-automatic-network-failover-work-for-podman-containers}

SafeKit verwendet eine **automatisch umgeschaltete virtuelle IP-Adresse (VIP)**. Clients verbinden sich mit dieser einzigen Adresse. Fällt der primäre Server aus, verschiebt SafeKit die virtuelle IP mit einem **Gratuitous ARP** auf den anderen Server. Die Clients verbinden sich dann transparent mit derselben IP-Adresse neu, auf dem Server, auf dem die Anwendung neu gestartet wurde.

### Was ist ein Cluster „ohne SAN“ für Podman? {#what-is-a-sanless-cluster-for-podman}

Ein **Cluster ohne SAN** bietet Hochverfügbarkeit ohne teures Storage Area Network (SAN) oder Network Attached Storage (NAS). **SafeKit** nutzt **synchrone Replikation**, um die Daten zwischen den lokalen Festplatten der beiden Server zu kopieren. Der gemeinsame Speicher ist kein Single Point of Failure mehr, und das **Recovery Point Objective (RPO) ist null**: Bei einem Failover gehen keine Daten verloren.

### Kann man einen Podman-Cluster ohne Kubernetes-Kenntnisse einrichten? {#is-it-possible-to-set-up-a-podman-cluster-without-kubernetes-skills}

Ja. Dieser Artikel erklärt, wie Sie [schnell einen Podman-Cluster einrichten](</de/quick-install/safekit-quick-installation-guide-with-podman/>), ohne Cluster-Kenntnisse und ohne Kubernetes. Die **Neustartskripte** von SafeKit starten und stoppen die Container automatisch. Diese Lösung ist viel einfacher bereitzustellen und zu warten als Kubernetes.

### Worin unterscheidet sich die SafeKit-Replikation von Lösungen auf Blockebene wie DRBD? {#how-does-safekit-replication-differ-from-block-level-solutions-like-drbd-for-podman}

Die meisten Lösungen ohne SAN, wie DRBD, nutzen **Replikation auf Blockebene**. **SafeKit** nutzt **Replikation auf Dateiebene**. Das ist für die Anwendung transparent: Sie müssen die Daten nicht auf ein neues repliziertes Volume verschieben. Sie konfigurieren einfach die vorhandenen Anwendungsordner für die Replikation, auch auf der **Systemfestplatte**. Die Hochverfügbarkeit wird dort umgesetzt, wo die Anwendung bereits installiert ist, ohne Neukonfiguration der Festplatten und ohne Änderung der Anwendung.

### Kann SafeKit Hochverfügbarkeit für andere Anwendungen bieten? {#can-safekit-provide-high-availability-for-applications-beyond-podman}

Ja. **SafeKit** ist eine generische Hochverfügbarkeitssoftware für **Windows und Linux**. Sie bietet **Echtzeitreplikation und automatisches Failover** für jedes Verzeichnis, jeden Dienst und jede Datenbank. Sie unterstützt viele Technologien: **virtuelle Maschinen mit Hyper-V und KVM**, **Podman**, **K3s** und **Cloud-Anwendungen**. SafeKit schützt kritische Workloads in jeder IT-Umgebung, ohne spezielle Hardware.

### Kann ich mehrere Podman-Container in einem Aktiv-aktiv-Cluster betreiben? {#can-i-run-several-podman-containers-in-an-active-active-cluster}

Ja. Stellen Sie für jeden Container ein **mirror.safe**-Modul unter einem anderen Namen bereit. Jedes Modul repliziert und startet seinen Container unabhängig neu, mit einer eigenen virtuellen IP-Adresse. Einige Container laufen auf Server 1, andere auf Server 2, sodass beide Server aktiv sind. Mit der SafeKit-Konsole können Sie jeden Container von einem Server auf den anderen verschieben, um die Last zu verteilen.


{{%  insert-safekit-hub-de  %}}

{{%  insert-safekit-4-buttons-de  %}}
