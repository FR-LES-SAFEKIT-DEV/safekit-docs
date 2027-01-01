---
title: "Oracle: Hochverfügbarkeit ohne Datenverlust"
canonical: "https://safekit.eviden.com/de/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Oracle-Hochverfügbarkeit mit SafeKit: synchrone Replikation und automatisches Failover auf 2 Knoten für jede Edition, auch SE2, ohne RAC, Data Guard oder SAN."
category: "solutions"
lang: "de"
topics: "Was SafeKit in einer Oracle-Umgebung schützt, So funktioniert das Modul oracle.safe, Ablauf eines Oracle-Failovers, Native Hochverfügbarkeit für Oracle und SafeKit, Wann SafeKit für Oracle nicht die richtige Wahl ist, FAQ zur Oracle-Hochverfügbarkeit, Verwandte Seiten"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle: Hochverfügbarkeit ohne Datenverlust {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit schützt Oracle mit einem Mirror-Cluster aus zwei Servern durch synchrone Replikation und automatisches Failover, ohne gemeinsamen Speicher.

Fällt ein Server aus, überträgt SafeKit die virtuelle IP-Adresse und startet Oracle auf dem anderen Server neu. Die Lösung funktioniert unter Windows und Linux.

</div>

![Datenbank-Hochverfügbarkeit mit SafeKit: zwei Datenbankserver mit synchroner Replikation und automatischem Failover, darunter verbundene Anwendungen](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit-Mirror-Cluster für Oracle: virtuelle IP, automatisches Failover, automatischer Failback und Echtzeitreplikation](/images/de/safekit-oracle-1024.svg "w:512")

## Was SafeKit in einer Oracle-Umgebung schützt {#what-safekit-protects-oracle}

Oracle wird auf beiden Servern auf dieselbe Weise installiert. SafeKit repliziert nicht die Oracle-Software. Es repliziert nur die Verzeichnisse, die sich während des Datenbankbetriebs ändern:

  * die **Datendateien** (Datafiles) Ihrer Datenbank,
  * die **Kontrolldateien**,
  * die **Online-Redo-Logs** sowie die archivierten Redo-Logs, wenn Sie den ARCHIVELOG-Modus verwenden.

Die Replikation ist synchron und erfolgt auf Byte-Ebene. Ein Schreibvorgang wird erst bestätigt, wenn er auf beiden Servern vorliegt. Eine festgeschriebene Transaktion geht daher nie verloren (RPO = 0).

Clients verbinden sich über eine **virtuelle IP-Adresse** mit Oracle. Nach einem Failover verbinden sie sich wieder mit derselben Adresse, ohne Änderung auf Client-Seite.

<a class="btn-quick-install" href="/de/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ Schnellinstallationsanleitung: Oracle (oracle.safe) ></a>

## So funktioniert das Modul oracle.safe {#oracle-safe-module}

Das Modul **oracle.safe** ist eine sofort einsetzbare SafeKit-Konfiguration für Oracle. Es gibt sie für Windows und für Linux. Sie legen einige Werte in der SafeKit-Webkonsole fest:

| Einstellung | Windows | Linux |
|---|---|---|
| Von SafeKit gestartete Oracle-Dienste (Makro SERVICES) | Standardmäßig `OracleService`. Geben Sie den Namen Ihres Instanzdienstes ein, zum Beispiel `OracleServiceORCL`. Sie können den Listener-Dienst zur Liste hinzufügen. | Standardmäßig `oracle`. Geben Sie den Namen Ihres systemd-Dienstes für Oracle ein, meist `dbora`, der den Listener und die Datenbanken mit `dbstart` und `dbshut` startet. Falls er nicht existiert, legen Sie ihn an, bevor Sie das Modul konfigurieren. |
| Start beim Booten | SafeKit setzt diese Dienste auf **Manuell**. | SafeKit **deaktiviert** den Start dieser Dienste beim Booten. |
| Prozess-Checker | Überwacht `oracle.exe`. Um nur eine Instanz zu überwachen, fügen Sie deren SID zum Checker hinzu. | Überwacht die Oracle-Hintergrundprozesse (`ora_*`). Um nur eine Instanz zu überwachen, fügen Sie deren SID zum Checker hinzu. |
| Listener-Checker | Optional (`tnslsnr.exe`), standardmäßig deaktiviert. | Optional (`tnslsnr`), standardmäßig deaktiviert. |
| Virtuelle IP-Adresse | Wird vom Listener von Oracle Net (SQL\*Net) verwendet. Richten Sie `tnsnames.ora` oder Ihre Verbindungszeichenfolgen auf diese Adresse aus. | Wie unter Windows. |
| Replizierte Verzeichnisse | Standardmäßig leer: Sie geben die Verzeichnisse der Datendateien, Kontrolldateien und Redo-Logs ein. | Wie unter Windows. |

Um weitere Dienste mit Oracle neu zu starten, zum Beispiel den Listener, fügen Sie sie zur Liste SERVICES hinzu.

Die Skripte `start_prim` und `stop_prim` des Moduls sind generisch: Sie starten die Dienste in der Reihenfolge der Liste SERVICES und stoppen sie in umgekehrter Reihenfolge. Startet ein Dienst nicht, stoppt SafeKit das Modul und protokolliert den Fehler. Sie müssen keine Skripte schreiben. Wenn Sie eine bestimmte Start- oder Stoppreihenfolge benötigen, können Sie `start_prim` und `stop_prim` in der Webkonsole anpassen.

### Schutz einer Oracle-basierten Anwendung {#oracle-based-application}

Wenn Ihre Anwendung Oracle verwendet, kann SafeKit die gesamte Anwendung schützen, nicht nur die Datenbank:

  * **Anwendungsdienste:** Fügen Sie die Dienste Ihrer Anwendung zur Liste SERVICES hinzu, nach den Oracle-Diensten. SafeKit startet sie nach Oracle, stoppt sie vor Oracle und schaltet sie zusammen mit der Datenbank um.
  * **Anwendungsverzeichnisse:** Fügen Sie die Verzeichnisse Ihrer Anwendung (Dateien, Konfiguration, Dokumente) zusätzlich zu den Verzeichnissen der Oracle-Datenbank zu den replizierten Verzeichnissen hinzu. SafeKit repliziert sie synchron, wie die Datenbank.
  * **Anwendungs-Checker:** Fügen Sie für jeden Prozess Ihrer Anwendung einen Prozess-Checker hinzu, wie den Checker `oracle.exe` (Windows) oder `ora_*` (Linux) des Moduls. Für einen gründlicheren Test fügen Sie einen TCP-Checker auf dem Port Ihrer Anwendung hinzu oder einen benutzerdefinierten Checker: ein Skript, das Sie selbst schreiben, um die Anwendung zu testen, zum Beispiel mit einer SQL-Abfrage oder einer HTTP-Anfrage. Erkennt ein Checker einen Fehler, startet SafeKit die Anwendung auf demselben Server neu oder führt ein Failover auf den anderen Server durch.

Das ist ein echter Unterschied zu den nativen Oracle-Lösungen. Data Guard und RAC schützen nur die Datenbank: Die Anwendungsserver, ihre Dienste und ihre Dateien benötigen eine weitere Hochverfügbarkeitslösung.

## Ablauf eines Oracle-Failovers {#oracle-failover-sequence}

  1. **Normalbetrieb:** Oracle läuft auf dem primären Server. SafeKit repliziert jeden Schreibvorgang in die Datendateien, Kontrolldateien und Redo-Logs in Echtzeit auf den sekundären Server.
  2. **Ausfall:** Fällt der primäre Server aus, erkennt der sekundäre Server dies (standardmäßig nach 30 Sekunden). Fällt ein Oracle-Prozess aus, startet SafeKit Oracle zunächst auf demselben Server neu.
  3. **Failover:** Der sekundäre Server übernimmt die virtuelle IP-Adresse und startet die Oracle-Dienste.
  4. **Wiederherstellung:** Oracle öffnet die Datenbank und führt seine normale Crash-Recovery anhand der Redo-Logs durch. Da die Redo-Logs synchron repliziert wurden, ist jede festgeschriebene Transaktion vorhanden.
  5. **Failback:** Wenn der erste Server wieder verfügbar ist, resynchronisiert SafeKit im Hintergrund nur die geänderten Daten. Oracle läuft währenddessen weiter.

Die Failover-Zeit ist die Erkennungszeit plus die Zeit für den Start und die Crash-Recovery von Oracle.

Details zu Replikation, Heartbeats und Schutz vor Split-Brain finden Sie unter [Architektur des Mirror-Clusters](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native Hochverfügbarkeit für Oracle und SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle bietet native Optionen für Hochverfügbarkeit. Sie sind in manchen Fällen die richtige Wahl, zum Beispiel für lesbare Replikate, mehr als zwei Knoten oder ein sehr kurzes Datenbank-Failover. **SafeKit** ist einfacher, wenn Sie eine einzige 2-Knoten-Lösung möchten, die die Datenbank oder die Anwendung zusammen mit ihren Dateien schützt, mit jeder Edition und ohne gemeinsamen Speicher.

Lösung | Automatisches Failover | Minimale Infrastruktur | Hinweise  
---|---|---|---  
Oracle Data Guard | Ja, mit einem Observer (Fast-Start Failover) | 2 Server + Observer | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Ja | 2 Server + gemeinsamer Speicher | Gemeinsamer Speicher; Option der Enterprise Edition  
Oracle Standard Edition High Availability | Ja | 2 Server + gemeinsamer Speicher | Gemeinsamer Speicher (Oracle ASM); Standard Edition 2  
SafeKit | Ja | 2 Server | Schaltet die gesamte Anwendung um: die Datenbank, weitere Anwendungsdienste und ihre Datenverzeichnisse; alle Editionen  

## Wann SafeKit für Oracle nicht die richtige Wahl ist {#oracle-safekit-limits}

  * **Sie benötigen eine lesbare Standby-Datenbank** für Berichte oder Backups: Verwenden Sie Oracle Active Data Guard. Mit SafeKit ist der sekundäre Server eine Standby-Kopie, die Oracle nicht öffnet.
  * **Sie benötigen mehr als zwei Knoten oder Lastverteilung für die Datenbank:** Verwenden Sie Oracle RAC.
  * **Die beiden Standorte liegen weit auseinander:** Synchrone Replikation erfordert eine geringe Latenz, typischerweise eine Round-Trip-Zeit unter 5 ms. Bei hoher Latenz verwenden Sie eine asynchrone Replikation, zum Beispiel Data Guard.
  * **Die Datenbank ist sehr groß:** Nach einem Ausfall dauert die Resynchronisation etwa 3 Stunden pro TB in einem 1-Gb/s-Netzwerk und etwa 1 Stunde pro TB bei 10 Gb/s.
  * **Die Datenbank liegt in Oracle ASM:** SafeKit unterstützt Oracle ASM nicht. Es repliziert Verzeichnisse mit Dateien, daher muss die Datenbank in einem Dateisystem gespeichert sein.

Prüfen Sie die Lizenzbedingungen von Oracle für den sekundären Server. Eine Alternative ist Hochverfügbarkeit auf VM-Ebene mit dem Modul [hyperv.safe](/de/solutions/hyper-v-replication-automatic-failover-load-balancing/) oder [kvm.safe](/de/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): Oracle wird nur einmal installiert, in einer virtuellen Maschine, und SafeKit repliziert die gesamte virtuelle Maschine und schaltet sie um. Das Failover dauert länger, da die gesamte virtuelle Maschine neu startet.

Alle Einschränkungen finden Sie in der [Schnellinstallationsanleitung für Oracle](/de/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## FAQ zur Oracle-Hochverfügbarkeit {#oracle-ha-faq}

### Funktioniert SafeKit mit Oracle Standard Edition 2? {#oracle-se2}

Ja. SafeKit repliziert die Dateien der Datenbank und funktioniert daher mit jeder Oracle-Edition. Sie benötigen nicht die Enterprise Edition, die Data Guard voraussetzt.

### Kann ich mehrere Oracle-Instanzen auf denselben Servern schützen? {#oracle-several-instances}

Ja. Tragen Sie die Dienste jeder Instanz im Makro SERVICES ein, fügen Sie für jede SID einen Checker hinzu und nehmen Sie die Verzeichnisse jeder Datenbank in die replizierten Verzeichnisse auf.

### Muss ich meine Anwendung ändern? {#oracle-application-changes}

Nein. Die Anwendung verbindet sich mit der virtuellen IP-Adresse statt mit der Adresse eines Servers. Die Datenbank bleibt in ihren üblichen Verzeichnissen.

### Kann SafeKit auch die Anwendung schützen, die Oracle verwendet? {#oracle-application-protection}

Ja. Siehe [Schutz einer Oracle-basierten Anwendung](#oracle-based-application).

## Verwandte Seiten {#related-pages}

  * [Schnellinstallationsanleitung: Oracle (oracle.safe)](/de/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [Architektur des Mirror-Clusters: Echtzeitreplikation und Failover](/de/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hochverfügbarkeit für SQL Server](/de/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für PostgreSQL](/de/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hochverfügbarkeit für MySQL](/de/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-Hochverfügbarkeitslösungen](/de/solutions/)

Oracle und MySQL sind eingetragene Marken von Oracle und/oder seinen verbundenen Unternehmen.

{{%  insert-safekit-4-buttons-de  %}}