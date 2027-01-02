---
title: "Linux-Hochverfügbarkeitssoftware: Failover-Cluster ohne SAN"
canonical: "https://safekit.eviden.com/de/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "Linux-Hochverfügbarkeit für jede Anwendung: 2-Knoten-Cluster mit synchroner Replikation, virtueller IP und automatischem Failover, ohne SAN und Pacemaker."
category: "solutions"
lang: "de"
topics: "Was SafeKit unter Linux schützt, So funktioniert das Modul mirror.safe unter Linux, Wie funktioniert der SafeKit-Mirror-Cluster für Linux?, Native Hochverfügbarkeit für Linux und SafeKit, Wann SafeKit für Linux nicht die richtige Wahl ist, FAQ zur Linux-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "what-safekit-protects-linux, linux-mirror-safe-module, safekit-mirror-cluster, native-linux-high-availability-vs-safekit, safekit-ha-limitations, linux-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 34 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Linux-Hochverfügbarkeit mit SafeKit: zwei Server mit Befehlszeilenanwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Linux-Hochverfügbarkeitssoftware: Failover-Cluster ohne SAN {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit ist eine Hochverfügbarkeitssoftware für Linux. Sie schützt jede Anwendung mit einem Mirror-Cluster aus zwei Servern: synchrone Replikation, virtuelle IP-Adresse und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server oder die Anwendung aus, verschiebt SafeKit die virtuelle IP-Adresse und startet die Anwendung mit ihren aktuellen Daten auf dem anderen Server neu.

</div>

![Linux-Hochverfügbarkeit mit SafeKit: zwei Server mit Befehlszeilenanwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![SafeKit-Mirror-Cluster für Linux: virtuelle IP, automatisches Failover, automatischer Failback und Echtzeitreplikation](/images/de/safekit-linux-app-1024.svg "w:512")

## Was SafeKit unter Linux schützt {#what-safekit-protects-linux}

Ihre Anwendung wird auf beiden Servern auf dieselbe Weise installiert. SafeKit repliziert weder die Anwendungssoftware noch das Betriebssystem. Es repliziert nur die Verzeichnisse, die sich während des Anwendungsbetriebs ändern, zum Beispiel `/var/lib/<app>`, `/etc/<app>` oder `/opt/<app>/data`:

  * die **Daten** der Anwendung, einschließlich ihrer Datenbanken,
  * ihre **Konfigurationsdateien**,
  * ihre **Logs** oder jedes andere Verzeichnis, das ein Failover überstehen muss.

Die Replikation ist synchron und erfolgt auf Byte-Ebene, innerhalb der Dateien. Ein Schreibvorgang wird erst bestätigt, wenn er auf beiden Servern vorliegt. Bei einem Failover gehen daher keine Daten verloren (RPO = 0). Die Verzeichnisse bleiben dort, wo die Anwendung sie erwartet: Sie verschieben sie nicht auf eine gemeinsame Festplatte.

Clients verbinden sich über eine **virtuelle IP-Adresse** mit der Anwendung. Nach einem Failover verbinden sie sich wieder mit derselben Adresse, ohne Änderung auf Client-Seite.

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/">⚡ Schnellinstallationsanleitung: Linux (mirror.safe) ></a>

## So funktioniert das Modul mirror.safe unter Linux {#linux-mirror-safe-module}

Das Modul **mirror.safe** ist das generische SafeKit-Modul für jede Linux-Anwendung. Es wird mit SafeKit ausgeliefert. Es ist ein leeres Modul, das Sie in der SafeKit-Webkonsole anpassen: Es hat keinen vordefinierten Dienst und kein vordefiniertes repliziertes Verzeichnis. Sie geben die Werte Ihrer Anwendung ein, ohne ein Skript zu schreiben:

| Einstellung | Wert |
|---|---|
| Von SafeKit gestartete Dienste (Makro SERVICES) | Standardmäßig leer. Geben Sie die Namen der systemd-Dienste Ihrer Anwendung in ihrer Startreihenfolge ein, durch Kommas getrennt. |
| Start beim Booten | SafeKit **deaktiviert** den Start dieser Dienste beim Booten: Nur SafeKit startet sie, auf dem primären Server. |
| Virtuelle IP-Adresse | Eine Adresse im selben Subnetz wie die beiden Server. Clients verwenden sie oder einen DNS-Namen, der auf sie verweist. In der Cloud ersetzt ein Cloud-Load-Balancer sie. |
| Replizierte Verzeichnisse | Standardmäßig leer. Geben Sie die Verzeichnisse der Daten, der Konfiguration und der Logs der Anwendung ein. Sie müssen auf beiden Servern vorhanden sein. |
| Prozess-Checker | Standardmäßig keine. Fügen Sie die Prozesse der Anwendung hinzu. Stoppt ein überwachter Prozess, startet SafeKit die Anwendung neu. |
| Skripte `start_prim` und `stop_prim` | Dieselben wie in den anderen Anwendungsmodulen: Sie starten die Dienste in der Reihenfolge der Liste SERVICES und stoppen sie in umgekehrter Reihenfolge. Startet ein Dienst nicht, stoppt SafeKit das Modul und protokolliert den Fehler. Sie können sie in der Webkonsole bearbeiten, zum Beispiel um eigene Start- und Stoppbefehle auszuführen. |

### Schutz der gesamten Anwendung {#linux-application-protection}

  * **Mehrere Dienste:** Tragen Sie alle Dienste der Anwendung im Makro SERVICES ein, zum Beispiel einen Datenbankdienst, dann den Anwendungsserver, dann ein Web-Frontend. SafeKit startet sie in dieser Reihenfolge und schaltet sie gemeinsam um.
  * **Anwendungen, die keine systemd-Dienste sind:** Tragen Sie ihre Start- und Stoppbefehle in die Skripte `start_prim` und `stop_prim` ein.
  * **Anwendungs-Checker:** Fügen Sie zusätzlich zu den Prozess-Checkern einen TCP-Checker auf dem Port der Anwendung hinzu oder einen benutzerdefinierten Checker: ein Skript, das Sie selbst schreiben, um die Anwendung zu testen, zum Beispiel mit einer HTTP-Anfrage oder einer SQL-Abfrage. Erkennt ein Checker einen Fehler, startet SafeKit die Anwendung auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

## Wie funktioniert der SafeKit-Mirror-Cluster für Linux? {#safekit-mirror-cluster}

  1. **Normalbetrieb:** Die Anwendung läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in die replizierten Verzeichnisse synchron und in Echtzeit auf den sekundären Server (RPO = 0).
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Erkennt ein Checker einen Anwendungsfehler, startet SafeKit die Anwendung zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server übernimmt die virtuelle IP-Adresse und führt `start_prim` aus, das die Dienste der Anwendung startet.
  4. **Wiederherstellung:** Die Anwendung startet wie nach einem Stromausfall, mit ihren aktuellen Daten. Eine Datenbank führt ihre normale Crash-Recovery durch.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. Die Anwendung läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Startzeit der Anwendung.

Details zu Replikation, Heartbeats und Schutz vor Split-Brain finden Sie unter [Architektur des Mirror-Clusters](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native Hochverfügbarkeit für Linux und SafeKit {#native-linux-high-availability-vs-safekit}

Linux bietet native Tools für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel um mehr als zwei Knoten zu betreiben oder einen eigenen Cluster-Stack aufzubauen. **SafeKit** ist einfacher, wenn Sie ein einziges 2-Knoten-Produkt möchten, das die Anwendung zusammen mit ihren Dateien schützt, ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
Pacemaker + Corosync + DRBD | Ja | 2 Server (Quorumgerät empfohlen) | Mehrere Tools zu konfigurieren; Fencing erforderlich  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Anwendungsdienste und ihre Datenverzeichnisse; ein einziges Produkt für Replikation, virtuelle IP und Failover  

DRBD ist eine eingetragene Marke von LINBIT.

## Wann SafeKit für Linux nicht die richtige Wahl ist {#safekit-ha-limitations}

  * **Sie benötigen mehr als zwei Knoten oder Scale-out derselben Anwendung:** Verwenden Sie einen Cluster-Stack oder das native Clustering der Anwendung. Ein SafeKit-Mirror-Modul läuft auf zwei Servern.
  * **Die Anwendung speichert keine Daten:** Mehrere Instanzen hinter einem Load Balancer können genügen. SafeKit bietet auch [Farm-Cluster](/de/architectures/network-load-balancing-cluster/) mit Lastausgleich für zustandslose Anwendungen.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die Datenvolumes sind sehr groß oder enthalten Millionen von Dateien:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s. Bei mehr als etwa 1.000.000 Dateien dauert sie ebenfalls länger.
  * **Sie benötigen mehr als 32 unabhängige Module:** Ein SafeKit-Cluster führt höchstens 32 Mirror-Module aus.

Wenn Sie die Anwendung nicht gut kennen, ist Hochverfügbarkeit auf VM-Ebene mit dem Modul [kvm.safe](/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) eine Alternative: SafeKit repliziert die gesamte virtuelle Maschine und schaltet sie um. Das Failover dauert länger, weil die gesamte virtuelle Maschine neu startet.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für Linux](/de/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## FAQ zur Linux-Hochverfügbarkeit {#linux-ha-faq}

### Muss ich meine Anwendung ändern? {#linux-application-changes}

Nein. Die Anwendung bleibt in ihren üblichen Verzeichnissen. Clients verbinden sich mit der virtuellen IP-Adresse statt mit der Adresse eines Servers.

### Kann ich eine Anwendung schützen, die kein systemd-Dienst ist? {#linux-non-service-application}

Ja. Tragen Sie ihre Start- und Stoppbefehle in der Webkonsole in die Skripte `start_prim` und `stop_prim` des Moduls ein.

### Was tun, wenn ein repliziertes Verzeichnis ein Mountpunkt ist? {#linux-mount-point}

Die Konfiguration kann in diesem Fall fehlschlagen. Die Lösung finden Sie unter SK-0030 in der [SafeKit-Wissensdatenbank](https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/SafeKit_8.2_Knowledge_Base.pdf).

### Kann ich mehrere Anwendungen auf denselben zwei Servern schützen? {#linux-several-applications}

Ja. Erstellen Sie ein Mirror-Modul pro Anwendung, jeweils mit eigener virtueller IP-Adresse und eigenen Verzeichnissen. Jedes Modul kann auf einem anderen primären Server laufen, was einen [Aktiv-Aktiv-Cluster](/de/architectures/active-active-cluster-real-time-replication/) ergibt.

### Funktioniert es in der Cloud? {#linux-cloud}

Ja. In AWS, Azure oder Google Cloud ersetzt ein Cloud-Load-Balancer die virtuelle IP-Adresse. Siehe [Cloud-Hochverfügbarkeit mit einem Mirror-Cluster](/de/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: Linux (mirror.safe)](/de/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
  * [Hochverfügbarkeit für Windows](/de/solutions/windows-high-availability-software-synchronous-replication-failover/)
  * [Lastausgleich und Failover für Linux](/de/solutions/linux-load-balancing-failover/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, Failover und Quorum in einem 2-Knoten-Cluster](/de/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

{{%  insert-safekit-4-buttons-de  %}}