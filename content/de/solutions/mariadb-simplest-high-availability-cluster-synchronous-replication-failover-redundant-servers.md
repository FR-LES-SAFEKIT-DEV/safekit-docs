---
title: "MariaDB: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "MariaDB-Hochverfügbarkeit mit SafeKit: synchrone Replikation und automatisches Failover auf 2 Knoten, ohne dritten Galera-Knoten, ohne MaxScale und ohne SAN."
category: "solutions"
lang: "de"
topics: "Was SafeKit in einer MariaDB-Umgebung schützt, So funktioniert das Modul mysql.safe für MariaDB, Ablauf eines MariaDB-Failovers, Native Hochverfügbarkeit für MariaDB und SafeKit, Wann SafeKit für MariaDB nicht die richtige Wahl ist, FAQ zur MariaDB-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 34 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB: Hochverfügbarkeit ohne Datenverlust {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit schützt MariaDB mit einem Mirror-Cluster aus zwei Servern durch synchrone Replikation und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server aus, überträgt SafeKit die virtuelle IP-Adresse und startet MariaDB auf dem anderen Server neu. Die Lösung funktioniert unter Windows und Linux.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit-Mirror-Cluster für MariaDB: virtuelle IP, automatisches Failover, automatischer Failback und Echtzeitreplikation](/images/de/safekit-mariadb-1024.svg "w:512")

## Was SafeKit in einer MariaDB-Umgebung schützt {#what-safekit-protects-mariadb}

MariaDB wird auf beiden Servern auf dieselbe Weise installiert. SafeKit repliziert nicht die MariaDB-Software. Es repliziert das **MariaDB-Datenverzeichnis**, das Folgendes enthält:

  * die **Datenbanken** und die InnoDB-Tablespaces,
  * das **InnoDB-Redo-Log** und die **Binärlogs** (Binary Logs),
  * unter Windows die Konfigurationsdatei `my.ini`, die standardmäßig im Datenverzeichnis liegt.

Die Replikation ist synchron und erfolgt auf Byte-Ebene. Ein Schreibvorgang wird erst bestätigt, wenn er auf beiden Servern vorliegt. Eine festgeschriebene Transaktion geht daher nie verloren (RPO = 0).

Clients verbinden sich über eine **virtuelle IP-Adresse** mit MariaDB. Nach einem Failover verbinden sie sich wieder mit derselben Adresse, ohne Änderung auf Client-Seite.

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ Schnellinstallationsanleitung: MariaDB (mysql.safe) ></a>

## So funktioniert das Modul mysql.safe für MariaDB {#mariadb-safe-module}

MariaDB verwendet das Modul **mysql.safe**, eine sofort einsetzbare SafeKit-Konfiguration für MySQL und MariaDB. Es gibt sie für Windows und für Linux. Sie legen einige Werte in der SafeKit-Webkonsole fest:

| Einstellung | Windows | Linux |
|---|---|---|
| Von SafeKit gestartete MariaDB-Dienste (Makro SERVICES) | Geben Sie den Namen Ihres MariaDB-Dienstes ein, standardmäßig `MariaDB`. | Geben Sie `mariadb` ein, den Namen des systemd-Dienstes von MariaDB. |
| Start beim Booten | SafeKit setzt diese Dienste auf **Manuell**. | SafeKit **deaktiviert** den Start dieser Dienste beim Booten. |
| Prozess-Checker | Geben Sie `mariadbd.exe` (ab MariaDB 10.5) oder `mysqld.exe` ein. | Geben Sie `mariadbd` (ab MariaDB 10.5) oder `mysqld` ein. |
| Virtuelle IP-Adresse | Clients und Anwendungen verbinden sich mit ihr, standardmäßig über Port 3306. | Wie unter Windows. |
| Replizierte Verzeichnisse | Geben Sie das Datenverzeichnis ein, zum Beispiel `C:\Program Files\MariaDB <version>\data`. | Standardmäßig `/var/lib/mysql`. |

Um weitere Dienste mit MariaDB neu zu starten, fügen Sie sie zur Liste SERVICES hinzu.

Die Skripte `start_prim` und `stop_prim` des Moduls sind generisch: Sie starten die Dienste in der Reihenfolge der Liste SERVICES und stoppen sie in umgekehrter Reihenfolge. Startet ein Dienst nicht, stoppt SafeKit das Modul und protokolliert den Fehler. Sie müssen keine Skripte schreiben. Wenn Sie eine bestimmte Start- oder Stoppreihenfolge benötigen, können Sie `start_prim` und `stop_prim` in der Webkonsole anpassen.

### Schutz einer MariaDB-basierten Anwendung {#mariadb-based-application}

Wenn Ihre Anwendung MariaDB verwendet, kann SafeKit die gesamte Anwendung schützen, nicht nur die Datenbank:

  * **Anwendungsdienste:** Fügen Sie die Dienste Ihrer Anwendung zur Liste SERVICES hinzu, nach den MariaDB-Diensten. SafeKit startet sie nach MariaDB, stoppt sie vor MariaDB und schaltet sie zusammen mit der Datenbank um.
  * **Anwendungsverzeichnisse:** Fügen Sie die Verzeichnisse Ihrer Anwendung (Dateien, Konfiguration, Dokumente) zusätzlich zu den Verzeichnissen der MariaDB-Datenbank zu den replizierten Verzeichnissen hinzu. SafeKit repliziert sie synchron, wie die Datenbank.
  * **Anwendungs-Checker:** Fügen Sie für jeden Prozess Ihrer Anwendung einen Prozess-Checker hinzu, wie den Checker `mariadbd` des Moduls. Für einen gründlicheren Test fügen Sie einen TCP-Checker auf dem Port Ihrer Anwendung hinzu oder einen benutzerdefinierten Checker: ein Skript, das Sie selbst schreiben, um die Anwendung zu testen, zum Beispiel mit einer SQL-Abfrage oder einer HTTP-Anfrage. Erkennt ein Checker einen Fehler, startet SafeKit die Anwendung auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

Das ist ein echter Unterschied zu den nativen MariaDB-Lösungen. Die MariaDB-Replikation, MaxScale und Galera Cluster schützen nur MariaDB: Die Anwendungsserver, ihre Dienste und ihre Dateien benötigen eine weitere Hochverfügbarkeitslösung.

## Ablauf eines MariaDB-Failovers {#mariadb-failover-sequence}

  1. **Normalbetrieb:** MariaDB läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in den replizierten Verzeichnissen in Echtzeit auf den sekundären Server.
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Fällt ein MariaDB-Prozess aus, startet SafeKit MariaDB zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server übernimmt die virtuelle IP-Adresse und startet die MariaDB-Dienste.
  4. **Wiederherstellung:** MariaDB startet und InnoDB führt seine normale Crash-Recovery anhand des Redo-Logs durch. Da das Redo-Log synchron repliziert wurde, ist jede festgeschriebene Transaktion vorhanden.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. MariaDB läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Zeit für den Start und die Wiederherstellung von MariaDB.

Details zu Replikation, Heartbeats und Schutz vor Split-Brain finden Sie unter [Architektur des Mirror-Clusters](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native Hochverfügbarkeit für MariaDB und SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel für lesbare Replikate, mehr als zwei Knoten oder ein sehr kurzes Datenbank-Failover. **SafeKit** ist einfacher, wenn Sie eine einzige 2-Knoten-Lösung möchten, die die Datenbank oder die Anwendung zusammen mit ihren Dateien schützt, mit jeder Edition und ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
MariaDB replication + MaxScale | Ja, mit MariaDB MaxScale | 2 Server + MaxScale | Nur die Datenbank  
MariaDB Galera Cluster | Ja | 3 Server | Nur die Datenbank; Multi-Primary  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Datenbank, weitere Anwendungsdienste und ihre Datenverzeichnisse; alle Editionen  

## Wann SafeKit für MariaDB nicht die richtige Wahl ist {#mariadb-safekit-limits}

  * **Sie benötigen Lesereplikate**, um die Leselast zu verteilen: Verwenden Sie die MariaDB-Replikation. Mit SafeKit ist der sekundäre Server eine Standby-Kopie, die MariaDB nicht öffnet.
  * **Sie benötigen mehr als zwei Knoten oder Multi-Primary-Schreibzugriffe:** Verwenden Sie MariaDB Galera Cluster.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die Datenbank ist sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s.

Eine Alternative ist Hochverfügbarkeit auf VM-Ebene mit dem Modul [hyperv.safe](/de/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) oder [kvm.safe](/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): MariaDB wird nur einmal installiert, in einer virtuellen Maschine, und SafeKit repliziert die gesamte virtuelle Maschine und schaltet sie um. Sie müssen die Dienste, Checker und Verzeichnisse von MariaDB nicht konfigurieren: Der gesamte Server wird unverändert geschützt. Das Failover dauert länger, da die gesamte virtuelle Maschine neu startet.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für MariaDB](/de/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## FAQ zur MariaDB-Hochverfügbarkeit {#mariadb-ha-faq}

### Warum verwendet MariaDB das Modul mysql.safe? {#mariadb-mysql-module}

MariaDB ist mit MySQL kompatibel und wird auf dieselbe Weise verwaltet: ein Dienst, ein Prozess und ein Datenverzeichnis. Sie ändern im Modul nur den Dienstnamen, den Checker und das Datenverzeichnis.

### Benötige ich einen dritten Server oder MaxScale? {#mariadb-no-third-server}

Nein. Galera Cluster benötigt mindestens drei Server, und ein automatisches Failover mit Replikation erfordert MaxScale. SafeKit benötigt zwei Server und stellt die virtuelle IP-Adresse selbst bereit.

### Kann SafeKit auch die Anwendung schützen, die MariaDB verwendet? {#mariadb-application-protection}

Ja. Siehe [Schutz einer MariaDB-basierten Anwendung](#mariadb-based-application).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: MariaDB (mysql.safe)](/de/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit für SQL Server](/de/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MySQL](/de/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für Firebird](/de/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für Oracle](/de/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

{{%  insert-safekit-4-buttons-de  %}}