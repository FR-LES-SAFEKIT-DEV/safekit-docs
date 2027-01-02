---
title: "Windows-Hochverfügbarkeitssoftware: Failover-Cluster ohne SAN"
canonical: "https://safekit.eviden.com/de/solutions/windows-high-availability-software-synchronous-replication-failover/"
description: "Windows-Hochverfügbarkeit für jede Anwendung: 2-Knoten-Cluster mit synchroner Replikation, virtueller IP und automatischem Failover, ohne SAN und AD."
category: "solutions"
lang: "de"
topics: "Was SafeKit unter Windows schützt, So funktioniert das Modul mirror.safe unter Windows, Wie funktioniert der SafeKit-Mirror-Cluster für Windows?, Native Hochverfügbarkeit für Windows und SafeKit, Wann SafeKit für Windows nicht die richtige Wahl ist, FAQ zur Windows-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "what-safekit-protects-windows, windows-mirror-safe-module, safekit-mirror-cluster, native-windows-high-availability-vs-safekit, safekit-ha-limitations, windows-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 34 expressions"
image: "/images/en/safekit-high-availability-solutions-windows.jpg"
display_image: "/images/en/safekit-high-availability-solutions-windows.webp"
image_alt: "Windows-Hochverfügbarkeit mit SafeKit: zwei Server mit Desktop-Anwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
---

# Windows-Hochverfügbarkeitssoftware: Failover-Cluster ohne SAN {#windows-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit ist eine Hochverfügbarkeitssoftware für Windows. Sie schützt jede Anwendung mit einem Mirror-Cluster aus zwei Servern: synchrone Replikation, virtuelle IP-Adresse und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server oder die Anwendung aus, verschiebt SafeKit die virtuelle IP-Adresse und startet die Anwendung mit ihren aktuellen Daten auf dem anderen Server neu.

</div>

![Windows-Hochverfügbarkeit mit SafeKit: zwei Server mit Desktop-Anwendungen und Echtzeitreplikation, Benutzer über eine virtuelle IP verbunden](/images/en/safekit-high-availability-solutions-windows.webp)

</div>

![SafeKit-Mirror-Cluster für Windows: virtuelle IP, automatisches Failover, automatischer Failback und Echtzeitreplikation](/images/de/safekit-windows-app-1024.svg "w:512")

## Was SafeKit unter Windows schützt {#what-safekit-protects-windows}

Ihre Anwendung wird auf beiden Servern auf dieselbe Weise installiert. SafeKit repliziert weder die Anwendungssoftware noch das Betriebssystem. Es repliziert nur die Verzeichnisse, die sich während des Anwendungsbetriebs ändern, zum Beispiel `C:\ProgramData\<app>` oder `D:\<app>\data`, auch auf der Systemfestplatte:

  * die **Daten** der Anwendung, einschließlich ihrer Datenbanken,
  * ihre **Konfigurationsdateien**,
  * ihre **Logs** oder jedes andere Verzeichnis, das ein Failover überstehen muss.

Die Replikation ist synchron und erfolgt auf Byte-Ebene, innerhalb der Dateien. Ein Schreibvorgang wird erst bestätigt, wenn er auf beiden Servern vorliegt. Bei einem Failover gehen daher keine Daten verloren (RPO = 0). Die Verzeichnisse bleiben dort, wo die Anwendung sie erwartet: Sie verschieben sie nicht auf eine gemeinsame Festplatte.

Clients verbinden sich über eine **virtuelle IP-Adresse** mit der Anwendung. Nach einem Failover verbinden sie sich wieder mit derselben Adresse, ohne Änderung auf Client-Seite.

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/">⚡ Schnellinstallationsanleitung: Windows (mirror.safe) ></a>

## So funktioniert das Modul mirror.safe unter Windows {#windows-mirror-safe-module}

Das Modul **mirror.safe** ist das generische SafeKit-Modul für jede Windows-Anwendung. Es wird mit SafeKit ausgeliefert. Es ist ein leeres Modul, das Sie in der SafeKit-Webkonsole anpassen: Es hat keinen vordefinierten Dienst und kein vordefiniertes repliziertes Verzeichnis. Sie geben die Werte Ihrer Anwendung ein, ohne ein Skript zu schreiben:

| Einstellung | Wert |
|---|---|
| Von SafeKit gestartete Dienste (Makro SERVICES) | Standardmäßig leer. Geben Sie die Namen der Windows-Dienste Ihrer Anwendung in ihrer Startreihenfolge ein, durch Kommas getrennt. |
| Start beim Booten | SafeKit setzt diese Dienste auf **Manuell**: Nur SafeKit startet sie, auf dem primären Server. |
| Virtuelle IP-Adresse | Eine Adresse im selben Subnetz wie die beiden Server. Clients verwenden sie oder einen DNS-Namen, der auf sie verweist. In der Cloud ersetzt ein Cloud-Load-Balancer sie. |
| Replizierte Verzeichnisse | Standardmäßig leer. Geben Sie die Verzeichnisse der Daten, der Konfiguration und der Logs der Anwendung ein, auch auf der Systemfestplatte. Sie müssen auf beiden Servern vorhanden sein. |
| Prozess-Checker | Standardmäßig keine. Fügen Sie die Prozesse der Anwendung hinzu, zum Beispiel `myapp.exe`. Stoppt ein überwachter Prozess, startet SafeKit die Anwendung neu. |
| Skripte `start_prim.ps1` und `stop_prim.ps1` | Dieselben wie in den anderen Anwendungsmodulen: Sie starten die Dienste in der Reihenfolge der Liste SERVICES und stoppen sie in umgekehrter Reihenfolge. Startet ein Dienst nicht, stoppt SafeKit das Modul und protokolliert den Fehler. Sie können sie in der Webkonsole bearbeiten. |

### Schutz der gesamten Anwendung {#windows-application-protection}

  * **Mehrere Dienste:** Tragen Sie alle Dienste der Anwendung im Makro SERVICES ein, zum Beispiel einen Datenbankdienst, dann den Anwendungsserver, dann ein Web-Frontend. SafeKit startet sie in dieser Reihenfolge und schaltet sie gemeinsam um.
  * **Anwendungen, die keine Windows-Dienste sind:** Tragen Sie ihre Start- und Stoppbefehle in die Skripte `start_prim` und `stop_prim` ein.
  * **Anwendungs-Checker:** Fügen Sie zusätzlich zu den Prozess-Checkern einen TCP-Checker auf dem Port der Anwendung hinzu oder einen benutzerdefinierten Checker: ein Skript, das Sie selbst schreiben, um die Anwendung zu testen, zum Beispiel mit einer HTTP-Anfrage oder einer SQL-Abfrage. Erkennt ein Checker einen Fehler, startet SafeKit die Anwendung auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

## Wie funktioniert der SafeKit-Mirror-Cluster für Windows? {#safekit-mirror-cluster}

  1. **Normalbetrieb:** Die Anwendung läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in die replizierten Verzeichnisse synchron und in Echtzeit auf den sekundären Server (RPO = 0).
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Erkennt ein Checker einen Anwendungsfehler, startet SafeKit die Anwendung zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server übernimmt die virtuelle IP-Adresse und führt `start_prim` aus, das die Dienste der Anwendung startet.
  4. **Wiederherstellung:** Die Anwendung startet wie nach einem Stromausfall, mit ihren aktuellen Daten. Eine Datenbank führt ihre normale Crash-Recovery durch.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. Die Anwendung läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Startzeit der Anwendung.

Details zu Replikation, Heartbeats und Schutz vor Split-Brain finden Sie unter [Architektur des Mirror-Clusters](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native Hochverfügbarkeit für Windows und SafeKit {#native-windows-high-availability-vs-safekit}

Windows bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel um mehr als zwei Knoten zu betreiben oder um Anwendungen zu schützen, die für einen Failover-Cluster ausgelegt sind. **SafeKit** ist einfacher, wenn Sie ein einziges 2-Knoten-Produkt möchten, das die Anwendung zusammen mit ihren Dateien schützt, ohne gemeinsamen Speicher und ohne Active Directory.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
Windows Server Failover Clustering | Ja | 2 Server + Quorumzeuge | Gemeinsamer oder replizierter Speicher; Active Directory oder Arbeitsgruppe  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Anwendungsdienste und ihre Datenverzeichnisse; kein gemeinsamer Speicher, kein Active Directory  

Microsoft und Windows Server sind Marken der Microsoft-Unternehmensgruppe.

## Wann SafeKit für Windows nicht die richtige Wahl ist {#safekit-ha-limitations}

  * **Sie benötigen mehr als zwei Knoten oder Scale-out derselben Anwendung:** Verwenden Sie einen Cluster-Stack oder das native Clustering der Anwendung. Ein SafeKit-Mirror-Modul läuft auf zwei Servern.
  * **Die Anwendung speichert keine Daten:** Mehrere Instanzen hinter einem Load Balancer können genügen. SafeKit bietet auch [Farm-Cluster](/de/architectures/network-load-balancing-cluster/) mit Lastausgleich für zustandslose Anwendungen.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die Datenvolumes sind sehr groß oder enthalten Millionen von Dateien:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s. Bei mehr als etwa 1.000.000 Dateien dauert sie ebenfalls länger.
  * **Sie benötigen mehr als 32 unabhängige Module:** Ein SafeKit-Cluster führt höchstens 32 Mirror-Module aus.

Wenn Sie die Anwendung nicht gut kennen, ist Hochverfügbarkeit auf VM-Ebene mit dem Modul [hyperv.safe](/de/solutions/hyper-v-replication-automatic-failover-load-balancing/) eine Alternative: SafeKit repliziert die gesamte virtuelle Maschine und schaltet sie um. Das Failover dauert länger, weil die gesamte virtuelle Maschine neu startet.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für Windows](/de/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## FAQ zur Windows-Hochverfügbarkeit {#windows-ha-faq}

### Muss ich meine Anwendung ändern? {#windows-application-changes}

Nein. Die Anwendung bleibt in ihren üblichen Verzeichnissen. Clients verbinden sich mit der virtuellen IP-Adresse statt mit der Adresse eines Servers.

### Benötige ich Active Directory oder eine Domäne? {#windows-active-directory}

Nein. Der SafeKit-Cluster hängt nicht von Active Directory oder LDAP ab. Die beiden Server können in einer Arbeitsgruppe sein.

### Kann ich eine Anwendung schützen, die kein Windows-Dienst ist? {#windows-non-service-application}

Ja. Tragen Sie ihre Start- und Stoppbefehle in der Webkonsole in die Skripte `start_prim.ps1` und `stop_prim.ps1` des Moduls ein.

### Kann ich mehrere Anwendungen auf denselben zwei Servern schützen? {#windows-several-applications}

Ja. Erstellen Sie ein Mirror-Modul pro Anwendung, jeweils mit eigener virtueller IP-Adresse und eigenen Verzeichnissen. Jedes Modul kann auf einem anderen primären Server laufen, was einen [Aktiv-Aktiv-Cluster](/de/architectures/active-active-cluster-real-time-replication/) ergibt.

### Funktioniert es in der Cloud? {#windows-cloud}

Ja. In AWS, Azure oder Google Cloud ersetzt ein Cloud-Load-Balancer die virtuelle IP-Adresse. Siehe [Cloud-Hochverfügbarkeit mit einem Mirror-Cluster](/de/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: Windows (mirror.safe)](/de/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
  * [Hochverfügbarkeit für Linux](/de/solutions/linux-high-availability-software-synchronous-replication-failover/)
  * [Lastausgleich und Failover für Windows](/de/solutions/windows-load-balancing-failover/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, Failover und Quorum in einem 2-Knoten-Cluster](/de/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

{{%  insert-safekit-4-buttons-de  %}}