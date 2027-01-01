---
title: "PostgreSQL: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "PostgreSQL-Hochverfügbarkeit mit SafeKit: synchrone Replikation auf 2 Knoten und automatisches Failover von Datenbank und Anwendung, ohne Patroni, etcd oder SAN."
category: "solutions"
lang: "de"
topics: "Was SafeKit in einer PostgreSQL-Umgebung schützt, So funktioniert das Modul postgresql.safe, Ablauf eines PostgreSQL-Failovers, Native Hochverfügbarkeit für PostgreSQL und SafeKit, Wann SafeKit für PostgreSQL nicht die richtige Wahl ist, FAQ zur PostgreSQL-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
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
schemaMentions: [{"name": "PostgreSQL", "maker": "PostgreSQL Global Development Group"}, {"name": "Patroni", "maker": "Zalando"}, {"name": "PostgreSQL streaming replication", "maker": "PostgreSQL Global Development Group"}, {"name": "etcd", "maker": "Cloud Native Computing Foundation"}]
schemaApplications: ["PostgreSQL"]
---

# PostgreSQL: Hochverfügbarkeit ohne Datenverlust {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit schützt PostgreSQL mit einem Mirror-Cluster aus zwei Servern durch synchrone Replikation und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server aus, überträgt SafeKit die virtuelle IP-Adresse und startet PostgreSQL auf dem anderen Server neu. Die Lösung funktioniert unter Windows und Linux.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit-Mirror-Cluster für PostgreSQL: virtuelle IP, automatisches Failover, automatischer Failback und Echtzeitreplikation](/images/de/safekit-postgresql-1024.svg "w:512")

## Was SafeKit in einer PostgreSQL-Umgebung schützt {#safekit-mirror-ha-cluster}

PostgreSQL wird auf beiden Servern auf dieselbe Weise installiert. SafeKit repliziert nicht die PostgreSQL-Software. Es repliziert das **Datenverzeichnis** des Datenbankclusters (`PGDATA`), das Folgendes enthält:

  * die **Datenbanken**,
  * das **Write-Ahead-Log** (WAL, `pg_wal`),
  * die im Datenverzeichnis gespeicherten Konfigurationsdateien (`postgresql.conf`, `pg_hba.conf`).

Wenn Sie Tablespaces außerhalb des Datenverzeichnisses verwenden, fügen Sie deren Verzeichnisse zu den replizierten Verzeichnissen hinzu.

Die Replikation ist synchron und erfolgt auf Byte-Ebene. Ein Schreibvorgang wird erst bestätigt, wenn er auf beiden Servern vorliegt. Eine festgeschriebene Transaktion geht daher nie verloren (RPO = 0).

Clients verbinden sich über eine **virtuelle IP-Adresse** mit PostgreSQL. Nach einem Failover verbinden sie sich wieder mit derselben Adresse, ohne Änderung auf Client-Seite.

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ Schnellinstallationsanleitung: PostgreSQL (postgresql.safe) ></a>

## So funktioniert das Modul postgresql.safe {#postgresql-safe-module}

Das Modul **postgresql.safe** ist eine sofort einsetzbare SafeKit-Konfiguration für PostgreSQL. Es gibt sie für Windows und für Linux. Sie legen einige Werte in der SafeKit-Webkonsole fest:

| Einstellung | Windows | Linux |
|---|---|---|
| Von SafeKit gestartete PostgreSQL-Dienste (Makro SERVICES) | Standardmäßig `postgresql-9.5`. Geben Sie den Namen Ihres Dienstes ein, zum Beispiel `postgresql-x64-16`. | Standardmäßig `postgresql`. Geben Sie den Namen Ihres systemd-Dienstes ein, falls er abweicht. |
| Start beim Booten | SafeKit setzt diese Dienste auf **Manuell**. | SafeKit **deaktiviert** den Start dieser Dienste beim Booten. |
| Prozess-Checker | Überwacht `pg_ctl.exe`. | Überwacht den Zustand des systemd-Dienstes `postgresql`. |
| Virtuelle IP-Adresse | Clients und Anwendungen verbinden sich mit ihr, standardmäßig über Port 5432. | Wie unter Windows. |
| Replizierte Verzeichnisse | Das Datenverzeichnis, festgelegt im Makro POSTGRESQLDIR (standardmäßig `C:\Program Files\PostgreSQL\9.5\data\`; passen Sie es an Ihre Version an). `pg_stat_tmp` und `postmaster.pid` werden nicht repliziert. | Standardmäßig `/var/lib/pgsql/data` (Red-Hat-Familie). `pg_stat_tmp` wird nicht repliziert. Unter Debian und Ubuntu geben Sie `/var/lib/postgresql/<version>/main` ein und fügen `/etc/postgresql/<version>/main` hinzu, das die Konfiguration enthält. |
| Erzwungener Stopp | Stoppt der Dienst nicht, löscht `stop_prim` die Datei `postmaster.pid` und beendet die verbleibenden `postgres`-Prozesse. | Normaler Stopp des Dienstes. |

Um weitere Dienste mit PostgreSQL neu zu starten, zum Beispiel pgBouncer, fügen Sie sie zur Liste SERVICES hinzu.

Die Skripte `start_prim` und `stop_prim` des Moduls sind generisch: Sie starten die Dienste in der Reihenfolge der Liste SERVICES und stoppen sie in umgekehrter Reihenfolge. Startet ein Dienst nicht, stoppt SafeKit das Modul und protokolliert den Fehler. Sie müssen keine Skripte schreiben. Wenn Sie eine bestimmte Start- oder Stoppreihenfolge benötigen, können Sie `start_prim` und `stop_prim` in der Webkonsole anpassen.

### Schutz einer PostgreSQL-basierten Anwendung {#postgresql-based-application}

Wenn Ihre Anwendung PostgreSQL verwendet, kann SafeKit die gesamte Anwendung schützen, nicht nur die Datenbank:

  * **Anwendungsdienste:** Fügen Sie die Dienste Ihrer Anwendung zur Liste SERVICES hinzu, nach den PostgreSQL-Diensten. SafeKit startet sie nach PostgreSQL, stoppt sie vor PostgreSQL und schaltet sie zusammen mit der Datenbank um.
  * **Anwendungsverzeichnisse:** Fügen Sie die Verzeichnisse Ihrer Anwendung (Dateien, Konfiguration, Dokumente) zusätzlich zu den Verzeichnissen der PostgreSQL-Datenbank zu den replizierten Verzeichnissen hinzu. SafeKit repliziert sie synchron, wie die Datenbank.
  * **Anwendungs-Checker:** Fügen Sie für jeden Prozess Ihrer Anwendung einen Prozess-Checker hinzu, wie den Checker für `pg_ctl.exe` (Windows) oder für den Dienst `postgresql` (Linux) des Moduls. Für einen gründlicheren Test fügen Sie einen TCP-Checker auf dem Port Ihrer Anwendung hinzu oder einen benutzerdefinierten Checker: ein Skript, das Sie selbst schreiben, um die Anwendung zu testen, zum Beispiel mit einer SQL-Abfrage oder einer HTTP-Anfrage. Erkennt ein Checker einen Fehler, startet SafeKit die Anwendung auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

Das ist ein echter Unterschied zu den nativen PostgreSQL-Lösungen. Streaming Replication und Patroni schützen nur PostgreSQL: Die Anwendungsserver, ihre Dienste und ihre Dateien benötigen eine weitere Hochverfügbarkeitslösung.

## Ablauf eines PostgreSQL-Failovers {#safekit-mirror-cluster}

  1. **Normalbetrieb:** PostgreSQL läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in den replizierten Verzeichnissen in Echtzeit auf den sekundären Server.
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Fällt ein PostgreSQL-Prozess aus, startet SafeKit PostgreSQL zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server übernimmt die virtuelle IP-Adresse und startet die PostgreSQL-Dienste.
  4. **Wiederherstellung:** PostgreSQL startet und spielt das Write-Ahead-Log wieder ein, wie nach einem Stromausfall. Da das WAL synchron repliziert wurde, ist jede festgeschriebene Transaktion vorhanden.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. PostgreSQL läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Zeit für den Start und die Wiederherstellung von PostgreSQL.

Details zu Replikation, Heartbeats und Schutz vor Split-Brain finden Sie unter [Architektur des Mirror-Clusters](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native Hochverfügbarkeit für PostgreSQL und SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel für lesbare Replikate, mehr als zwei Knoten oder ein sehr kurzes Datenbank-Failover. **SafeKit** ist einfacher, wenn Sie eine einzige 2-Knoten-Lösung möchten, die die Datenbank oder die Anwendung zusammen mit ihren Dateien schützt, mit jeder Edition und ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
PostgreSQL streaming replication | Nein: manuell oder mit einem externen Tool | 2 Server | Nur die Datenbank  
Patroni | Ja | 2 Datenbankserver + etcd-Cluster mit 3 Knoten | Nur die Datenbank; mehrere Komponenten (Patroni, etcd, Proxy)  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Datenbank, weitere Anwendungsdienste und ihre Datenverzeichnisse; alle Editionen  

## Wann SafeKit für PostgreSQL nicht die richtige Wahl ist {#safekit-ha-limitations}

  * **Sie benötigen einen lesbaren Standby-Server** (Hot Standby) für Berichte: Verwenden Sie die Streaming Replication von PostgreSQL. Mit SafeKit ist der sekundäre Server eine Standby-Kopie, die PostgreSQL nicht öffnet.
  * **Sie benötigen mehr als zwei Knoten:** Verwenden Sie Streaming Replication mit Patroni.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation.
  * **Die Datenbank ist sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s.

Eine Alternative ist Hochverfügbarkeit auf VM-Ebene mit dem Modul [hyperv.safe](/de/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) oder [kvm.safe](/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): PostgreSQL wird nur einmal installiert, in einer virtuellen Maschine, und SafeKit repliziert die gesamte virtuelle Maschine und schaltet sie um. Sie müssen die Dienste, Checker und Verzeichnisse von PostgreSQL nicht konfigurieren: Der gesamte Server wird unverändert geschützt. Das Failover dauert länger, da die gesamte virtuelle Maschine neu startet.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für PostgreSQL](/de/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## FAQ zur PostgreSQL-Hochverfügbarkeit {#postgresql-ha-faq}

### Welche PostgreSQL-Versionen unterstützt SafeKit? {#postgresql-versions}

SafeKit hängt nicht von der PostgreSQL-Version ab. Es startet den PostgreSQL-Dienst und repliziert dessen Datenverzeichnis. Sie geben den Dienstnamen und das Datenverzeichnis Ihrer Version ein.

### Benötige ich Patroni, etcd oder einen Proxy? {#postgresql-no-patroni}

Nein. SafeKit stellt mit zwei Servern das Failover, die Replikation und die virtuelle IP-Adresse bereit. Sie müssen keinen etcd-Cluster, keinen dritten Knoten und keinen Verbindungs-Proxy installieren.

### Kann ich mehrere PostgreSQL-Cluster auf denselben Servern schützen? {#postgresql-several-clusters}

Ja. Tragen Sie den Dienst jedes Clusters in der Liste SERVICES ein und nehmen Sie das Datenverzeichnis jedes Clusters in die replizierten Verzeichnisse auf.

### Kann SafeKit auch die Anwendung schützen, die PostgreSQL verwendet? {#postgresql-application-protection}

Ja. Siehe [Schutz einer PostgreSQL-basierten Anwendung](#postgresql-based-application).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: PostgreSQL (postgresql.safe)](/de/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit für SQL Server](/de/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MySQL](/de/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MariaDB](/de/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Hochverfügbarkeit für Firebird](/de/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für Oracle](/de/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

{{%  insert-safekit-4-buttons-de  %}}