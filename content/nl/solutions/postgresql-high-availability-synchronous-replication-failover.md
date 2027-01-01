---
title: "PostgreSQL: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/postgresql-high-availability-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor PostgreSQL met SafeKit: synchrone replicatie en automatische failover op 2 nodes van database en applicatie, zonder Patroni, etcd of SAN."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt in een PostgreSQL-omgeving, Hoe de module postgresql.safe werkt, Wat er gebeurt tijdens een PostgreSQL-failover, Native hoge beschikbaarheid voor PostgreSQL en SafeKit, Wanneer SafeKit niet de juiste keuze is voor PostgreSQL, Veelgestelde vragen over hoge beschikbaarheid voor PostgreSQL, Gerelateerde pagina's"
hashpart: "safekit-mirror-ha-cluster, postgresql-safe-module, safekit-mirror-cluster, native-postgresql-high-availability-vs-safekit, safekit-ha-limitations, postgresql-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-db.jpg"
display_image: "/images/en/safekit-high-availability-solutions-db.webp"
image_alt: "Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder"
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

# PostgreSQL: hoge beschikbaarheid zonder dataverlies {#postgresql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit beschermt PostgreSQL met een mirror-cluster van twee servers met synchrone replicatie en automatische failover, zonder gedeelde opslag.

Als een server uitvalt, verplaatst SafeKit het virtuele IP-adres en start PostgreSQL opnieuw op de andere server. De oplossing werkt op Windows en Linux.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror-cluster voor PostgreSQL: virtueel IP-adres, automatische failover, automatische failback en realtime replicatie](/images/nl/safekit-postgresql-1024.svg "w:512")

## Wat SafeKit beschermt in een PostgreSQL-omgeving {#safekit-mirror-ha-cluster}

PostgreSQL wordt op beide servers op dezelfde manier geïnstalleerd. SafeKit repliceert de PostgreSQL-software niet. Het repliceert de **datamap** van het databasecluster (`PGDATA`), die het volgende bevat:

  * de **databases**,
  * de **write-ahead log** (WAL, `pg_wal`),
  * de configuratiebestanden die in de datamap staan (`postgresql.conf`, `pg_hba.conf`).

Als u tablespaces buiten de datamap gebruikt, voegt u hun mappen toe aan de gerepliceerde mappen.

De replicatie is synchroon en op byteniveau. Een schrijfbewerking wordt pas bevestigd als ze op beide servers staat, zodat een gecommitte transactie nooit verloren gaat (RPO = 0).

Clients maken verbinding met PostgreSQL via een **virtueel IP-adres**. Na een failover maken ze opnieuw verbinding met hetzelfde adres, zonder wijziging aan de clientzijde.

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-postgresql/">⚡ Snelle installatiehandleiding: PostgreSQL (postgresql.safe) ></a>

## Hoe de module postgresql.safe werkt {#postgresql-safe-module}

De module **postgresql.safe** is een kant-en-klare SafeKit-configuratie voor PostgreSQL. Ze bestaat voor Windows en Linux. U stelt enkele waarden in via de SafeKit-webconsole:

| Instelling | Windows | Linux |
|---|---|---|
| PostgreSQL-services die SafeKit start (macro SERVICES) | Standaard `postgresql-9.5`. Voer de naam van uw service in, bijvoorbeeld `postgresql-x64-16`. | Standaard `postgresql`. Voer de naam van uw systemd-service in als die anders is. |
| Automatisch starten bij opstarten | SafeKit zet deze services op **Handmatig**. | SafeKit **schakelt** het automatisch starten van deze services bij het opstarten **uit**. |
| Proceschecker | Bewaakt `pg_ctl.exe`. | Bewaakt de status van de systemd-service `postgresql`. |
| Virtueel IP-adres | Clients en applicaties maken er verbinding mee, standaard op poort 5432. | Zelfde als Windows. |
| Gerepliceerde mappen | De datamap, ingesteld in de macro POSTGRESQLDIR (standaard `C:\Program Files\PostgreSQL\9.5\data\`; pas deze aan voor uw versie). `pg_stat_tmp` en `postmaster.pid` worden niet gerepliceerd. | Standaard `/var/lib/pgsql/data` (Red Hat-familie). `pg_stat_tmp` wordt niet gerepliceerd. Voer op Debian en Ubuntu `/var/lib/postgresql/<version>/main` in en voeg `/etc/postgresql/<version>/main` toe, dat de configuratie bevat. |
| Geforceerd stoppen | Als de service niet stopt, verwijdert `stop_prim` het bestand `postmaster.pid` en stopt het de resterende processen `postgres`. | Standaard stoppen van de service. |

Om andere services samen met PostgreSQL opnieuw te starten, bijvoorbeeld pgBouncer, voegt u ze toe aan de lijst SERVICES.

De scripts `start_prim` en `stop_prim` van de module zijn generiek: ze starten de services in de volgorde van de lijst SERVICES en stoppen ze in omgekeerde volgorde. Als een service niet start, stopt SafeKit de module en registreert de fout in het logboek. U hoeft geen scripts te schrijven. Als u een specifieke opstart- of afsluitvolgorde nodig hebt, kunt u `start_prim` en `stop_prim` aanpassen via de webconsole.

### Een applicatie op basis van PostgreSQL beschermen {#postgresql-based-application}

Als uw applicatie PostgreSQL gebruikt, kan SafeKit de hele applicatie beschermen, niet alleen de database:

  * **Applicatieservices:** voeg de services van uw applicatie toe aan de lijst SERVICES, na de PostgreSQL-services. SafeKit start ze na PostgreSQL, stopt ze vóór PostgreSQL en voert samen met de database een failover van deze services uit.
  * **Applicatiemappen:** voeg de mappen van uw applicatie (bestanden, configuratie, documenten) toe aan de gerepliceerde mappen, naast de mappen van de PostgreSQL-database. SafeKit repliceert ze synchroon, net als de database.
  * **Applicatiecheckers:** voeg een proceschecker toe voor elk proces van uw applicatie, zoals de checker `pg_ctl.exe` (Windows) of de checker van de service `postgresql` (Linux) van de module. Voor een grondigere test voegt u een TCP-checker toe op de poort van uw applicatie, of een aangepaste checker: een script dat u zelf schrijft om de applicatie te testen, bijvoorbeeld met een SQL-query of een HTTP-verzoek. Wanneer een checker een storing detecteert, herstart SafeKit de applicatie op dezelfde server of voert het een failover uit naar de andere server.

Dit is een echt verschil met de native oplossingen van PostgreSQL. Streaming replication en Patroni beschermen alleen PostgreSQL: de applicatieservers, hun services en hun bestanden hebben een andere oplossing voor hoge beschikbaarheid nodig.

## Wat er gebeurt tijdens een PostgreSQL-failover {#safekit-mirror-cluster}

  1. **Normale werking:** PostgreSQL draait op de primaire server. SafeKit repliceert elke schrijfbewerking in de gerepliceerde mappen in realtime naar de secundaire server.
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als een PostgreSQL-proces uitvalt, start SafeKit PostgreSQL eerst opnieuw op dezelfde server.
  3. **Failover:** de secundaire server neemt het virtuele IP-adres over en start de PostgreSQL-services.
  4. **Herstel:** PostgreSQL start en speelt de write-ahead log opnieuw af, zoals na een stroomstoring. Omdat de WAL synchroon is gerepliceerd, is elke gecommitte transactie aanwezig.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. PostgreSQL blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstart- en hersteltijd van PostgreSQL.

Zie voor details over replicatie, heartbeats en bescherming tegen split-brain de [architectuur van het mirror-cluster](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native hoge beschikbaarheid voor PostgreSQL en SafeKit {#native-postgresql-high-availability-vs-safekit}

PostgreSQL biedt native opties voor hoge beschikbaarheid. Ze zijn in sommige gevallen de juiste keuze, bijvoorbeeld voor leesbare replica's, meer dan twee nodes of een zeer korte databasefailover. **SafeKit** is eenvoudiger als u één oplossing met 2 nodes wilt die de database of de applicatie samen met haar bestanden beschermt, met elke editie en zonder gedeelde opslag.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
PostgreSQL streaming replication | Nee: handmatig of met een externe tool | 2 servers | Alleen de database  
Patroni | Ja | 2 databaseservers + etcd-cluster met 3 nodes | Alleen de database; meerdere componenten (Patroni, etcd, proxy)  
SafeKit | Ja | 2 servers | Schakelt de hele applicatie om: de database, andere applicatieservices en hun gegevensmappen; alle edities  

## Wanneer SafeKit niet de juiste keuze is voor PostgreSQL {#safekit-ha-limitations}

  * **U hebt een leesbare standby nodig** (hot standby) voor rapporten: gebruik PostgreSQL streaming replication. Met SafeKit is de secundaire server een standby-kopie die PostgreSQL niet opent.
  * **U hebt meer dan twee nodes nodig:** gebruik streaming replication met Patroni.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie.
  * **De database is zeer groot:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s.

Een alternatief is hoge beschikbaarheid op VM-niveau met de module [hyperv.safe](/nl/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) of [kvm.safe](/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): PostgreSQL wordt maar één keer geïnstalleerd, in een virtuele machine, en SafeKit repliceert de hele virtuele machine en voert er een failover van uit. U configureert de services, checkers en mappen van PostgreSQL niet: de hele server wordt beschermd zoals hij is. De failover duurt langer, omdat de hele virtuele machine opnieuw opstart.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor PostgreSQL](/nl/quick-install/safekit-quick-installation-guide-with-postgresql/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor PostgreSQL {#postgresql-ha-faq}

### Welke PostgreSQL-versies ondersteunt SafeKit? {#postgresql-versions}

SafeKit is niet afhankelijk van de PostgreSQL-versie. Het start de PostgreSQL-service en repliceert de datamap ervan. U voert de servicenaam en de datamap van uw versie in.

### Heb ik Patroni, etcd of een proxy nodig? {#postgresql-no-patroni}

Nee. SafeKit zorgt met twee servers voor de failover, de replicatie en het virtuele IP-adres. U hoeft geen etcd-cluster, geen derde node en geen verbindingsproxy te installeren.

### Kan ik meerdere PostgreSQL-clusters op dezelfde servers beschermen? {#postgresql-several-clusters}

Ja. Vermeld de service van elk cluster in de lijst SERVICES en voeg de datamap van elk cluster toe aan de gerepliceerde mappen.

### Kan SafeKit ook de applicatie beschermen die PostgreSQL gebruikt? {#postgresql-application-protection}

Ja. Zie [Een applicatie op basis van PostgreSQL beschermen](#postgresql-based-application).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: PostgreSQL (postgresql.safe)](/nl/quick-install/safekit-quick-installation-guide-with-postgresql/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid voor SQL Server](/nl/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MySQL](/nl/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MariaDB](/nl/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Hoge beschikbaarheid voor Firebird](/nl/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor Oracle](/nl/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

{{%  insert-safekit-4-buttons-nl  %}}