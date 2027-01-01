---
title: "MariaDB: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/"
description: "Hoge beschikbaarheid voor MariaDB met SafeKit: synchrone replicatie en automatische failover op 2 nodes, zonder derde Galera-node, zonder MaxScale en zonder SAN."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt in een MariaDB-omgeving, Hoe de module mysql.safe werkt voor MariaDB, Wat er gebeurt tijdens een MariaDB-failover, Native hoge beschikbaarheid voor MariaDB en SafeKit, Wanneer SafeKit niet de juiste keuze is voor MariaDB, Veelgestelde vragen over hoge beschikbaarheid voor MariaDB, Gerelateerde pagina's"
hashpart: "what-safekit-protects-mariadb, mariadb-safe-module, mariadb-failover-sequence, native-mariadb-high-availability-vs-safekit, mariadb-safekit-limits, mariadb-ha-faq, related-pages"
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
schemaMentions: [{"name": "MariaDB Galera Cluster", "maker": "MariaDB"}, {"name": "MariaDB MaxScale", "maker": "MariaDB"}, {"name": "MariaDB replication", "maker": "MariaDB"}]
schemaApplications: ["MariaDB"]
---

# MariaDB: hoge beschikbaarheid zonder dataverlies {#mariadb-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit beschermt MariaDB met een mirror-cluster van twee servers met synchrone replicatie en automatische failover, zonder gedeelde opslag.

Als een server uitvalt, verplaatst SafeKit het virtuele IP-adres en start MariaDB opnieuw op de andere server. De oplossing werkt op Windows en Linux.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror-cluster voor MariaDB: virtueel IP-adres, automatische failover, automatische failback en realtime replicatie](/images/nl/safekit-mariadb-1024.svg "w:512")

## Wat SafeKit beschermt in een MariaDB-omgeving {#what-safekit-protects-mariadb}

MariaDB wordt op beide servers op dezelfde manier geïnstalleerd. SafeKit repliceert de MariaDB-software niet. Het repliceert de **MariaDB-datamap**, die het volgende bevat:

  * de **databases** en de InnoDB-tablespaces,
  * de **InnoDB-redo log** en de **binaire logs**,
  * op Windows het configuratiebestand `my.ini`, dat standaard in de datamap staat.

De replicatie is synchroon en op byteniveau. Een schrijfbewerking wordt pas bevestigd als ze op beide servers staat, zodat een gecommitte transactie nooit verloren gaat (RPO = 0).

Clients maken verbinding met MariaDB via een **virtueel IP-adres**. Na een failover maken ze opnieuw verbinding met hetzelfde adres, zonder wijziging aan de clientzijde.

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-mariadb/">⚡ Snelle installatiehandleiding: MariaDB (mysql.safe) ></a>

## Hoe de module mysql.safe werkt voor MariaDB {#mariadb-safe-module}

MariaDB gebruikt de module **mysql.safe**, een kant-en-klare SafeKit-configuratie voor MySQL en MariaDB. Ze bestaat voor Windows en Linux. U stelt enkele waarden in via de SafeKit-webconsole:

| Instelling | Windows | Linux |
|---|---|---|
| MariaDB-services die SafeKit start (macro SERVICES) | Voer de naam van uw MariaDB-service in, standaard `MariaDB`. | Voer `mariadb` in, de naam van de systemd-service van MariaDB. |
| Automatisch starten bij opstarten | SafeKit zet deze services op **Handmatig**. | SafeKit **schakelt** het automatisch starten van deze services bij het opstarten **uit**. |
| Proceschecker | Voer `mariadbd.exe` (MariaDB 10.5 en later) of `mysqld.exe` in. | Voer `mariadbd` (MariaDB 10.5 en later) of `mysqld` in. |
| Virtueel IP-adres | Clients en applicaties maken er verbinding mee, standaard op poort 3306. | Zelfde als Windows. |
| Gerepliceerde mappen | Voer de datamap in, bijvoorbeeld `C:\Program Files\MariaDB <version>\data`. | Standaard `/var/lib/mysql`. |

Om andere services samen met MariaDB opnieuw te starten, voegt u ze toe aan de lijst SERVICES.

De scripts `start_prim` en `stop_prim` van de module zijn generiek: ze starten de services in de volgorde van de lijst SERVICES en stoppen ze in omgekeerde volgorde. Als een service niet start, stopt SafeKit de module en registreert de fout in het logboek. U hoeft geen scripts te schrijven. Als u een specifieke opstart- of afsluitvolgorde nodig hebt, kunt u `start_prim` en `stop_prim` aanpassen via de webconsole.

### Een applicatie op basis van MariaDB beschermen {#mariadb-based-application}

Als uw applicatie MariaDB gebruikt, kan SafeKit de hele applicatie beschermen, niet alleen de database:

  * **Applicatieservices:** voeg de services van uw applicatie toe aan de lijst SERVICES, na de MariaDB-services. SafeKit start ze na MariaDB, stopt ze vóór MariaDB en voert samen met de database een failover van deze services uit.
  * **Applicatiemappen:** voeg de mappen van uw applicatie (bestanden, configuratie, documenten) toe aan de gerepliceerde mappen, naast de mappen van de MariaDB-database. SafeKit repliceert ze synchroon, net als de database.
  * **Applicatiecheckers:** voeg een proceschecker toe voor elk proces van uw applicatie, zoals de checker `mariadbd` van de module. Voor een grondigere test voegt u een TCP-checker toe op de poort van uw applicatie, of een aangepaste checker: een script dat u zelf schrijft om de applicatie te testen, bijvoorbeeld met een SQL-query of een HTTP-verzoek. Wanneer een checker een storing detecteert, herstart SafeKit de applicatie op dezelfde server of voert het een failover uit naar de andere server.

Dit is een echt verschil met de native oplossingen van MariaDB. MariaDB-replicatie, MaxScale en Galera Cluster beschermen alleen MariaDB: de applicatieservers, hun services en hun bestanden hebben een andere oplossing voor hoge beschikbaarheid nodig.

## Wat er gebeurt tijdens een MariaDB-failover {#mariadb-failover-sequence}

  1. **Normale werking:** MariaDB draait op de primaire server. SafeKit repliceert elke schrijfbewerking in de gerepliceerde mappen in realtime naar de secundaire server.
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als een MariaDB-proces uitvalt, start SafeKit MariaDB eerst opnieuw op dezelfde server.
  3. **Failover:** de secundaire server neemt het virtuele IP-adres over en start de MariaDB-services.
  4. **Herstel:** MariaDB start en InnoDB voert het normale crashherstel uit op basis van de redo log. Omdat de redo log synchroon is gerepliceerd, is elke gecommitte transactie aanwezig.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. MariaDB blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstart- en hersteltijd van MariaDB.

Zie voor details over replicatie, heartbeats en bescherming tegen split-brain de [architectuur van het mirror-cluster](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native hoge beschikbaarheid voor MariaDB en SafeKit {#native-mariadb-high-availability-vs-safekit}

MariaDB biedt native opties voor hoge beschikbaarheid. Ze zijn in sommige gevallen de juiste keuze, bijvoorbeeld voor leesbare replica's, meer dan twee nodes of een zeer korte databasefailover. **SafeKit** is eenvoudiger als u één oplossing met 2 nodes wilt die de database of de applicatie samen met haar bestanden beschermt, met elke editie en zonder gedeelde opslag.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
MariaDB replication + MaxScale | Ja, met MariaDB MaxScale | 2 servers + MaxScale | Alleen de database  
MariaDB Galera Cluster | Ja | 3 servers | Alleen de database; multi-primary  
SafeKit | Ja | 2 servers | Schakelt de hele applicatie om: de database, andere applicatieservices en hun gegevensmappen; alle edities  

## Wanneer SafeKit niet de juiste keuze is voor MariaDB {#mariadb-safekit-limits}

  * **U hebt leesreplica's nodig** om de leesbelasting te spreiden: gebruik MariaDB-replicatie. Met SafeKit is de secundaire server een standby-kopie die MariaDB niet opent.
  * **U hebt meer dan twee nodes of multi-primary schrijfbewerkingen nodig:** gebruik MariaDB Galera Cluster.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie.
  * **De database is zeer groot:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s.

Een alternatief is hoge beschikbaarheid op VM-niveau met de module [hyperv.safe](/nl/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) of [kvm.safe](/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): MariaDB wordt maar één keer geïnstalleerd, in een virtuele machine, en SafeKit repliceert de hele virtuele machine en voert er een failover van uit. U configureert de services, checkers en mappen van MariaDB niet: de hele server wordt beschermd zoals hij is. De failover duurt langer, omdat de hele virtuele machine opnieuw opstart.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor MariaDB](/nl/quick-install/safekit-quick-installation-guide-with-mariadb/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor MariaDB {#mariadb-ha-faq}

### Waarom gebruikt MariaDB de module mysql.safe? {#mariadb-mysql-module}

MariaDB is compatibel met MySQL en wordt op dezelfde manier beheerd: een service, een proces en een datamap. U wijzigt in de module alleen de servicenaam, de checker en de datamap.

### Heb ik een derde server of MaxScale nodig? {#mariadb-no-third-server}

Nee. Galera Cluster heeft minstens drie servers nodig, en automatische failover met replicatie vereist MaxScale. SafeKit heeft twee servers nodig en levert zelf het virtuele IP-adres.

### Kan SafeKit ook de applicatie beschermen die MariaDB gebruikt? {#mariadb-application-protection}

Ja. Zie [Een applicatie op basis van MariaDB beschermen](#mariadb-based-application).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: MariaDB (mysql.safe)](/nl/quick-install/safekit-quick-installation-guide-with-mariadb/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid voor SQL Server](/nl/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor PostgreSQL](/nl/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MySQL](/nl/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor Firebird](/nl/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor Oracle](/nl/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

{{%  insert-safekit-4-buttons-nl  %}}