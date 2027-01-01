---
title: "MySQL: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/mysql-high-availability-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor MySQL met SafeKit: synchrone replicatie en automatische failover op 2 nodes voor Community of Enterprise, zonder InnoDB Cluster of SAN."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt in een MySQL-omgeving, Hoe de module mysql.safe werkt, Wat er gebeurt tijdens een MySQL-failover, Native hoge beschikbaarheid voor MySQL en SafeKit, Wanneer SafeKit niet de juiste keuze is voor MySQL, Veelgestelde vragen over hoge beschikbaarheid voor MySQL, Gerelateerde pagina's"
hashpart: "what-safekit-protects-mysql, mysql-safe-module, mysql-failover-sequence, native-mysql-high-availability-vs-safekit, mysql-safekit-limits, mysql-ha-faq, related-pages"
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
schemaMentions: [{"name": "MySQL InnoDB Cluster", "maker": "Oracle"}, {"name": "MySQL replication", "maker": "Oracle"}]
schemaApplications: ["MySQL"]
---

# MySQL: hoge beschikbaarheid zonder dataverlies {#mysql-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit beschermt MySQL met een mirror-cluster van twee servers met synchrone replicatie en automatische failover, zonder gedeelde opslag.

Als een server uitvalt, verplaatst SafeKit het virtuele IP-adres en start MySQL opnieuw op de andere server. De oplossing werkt op Windows en Linux.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror-cluster voor MySQL: virtueel IP-adres, automatische failover, automatische failback en realtime replicatie](/images/nl/safekit-mysql-1024.svg "w:512")

## Wat SafeKit beschermt in een MySQL-omgeving {#what-safekit-protects-mysql}

MySQL wordt op beide servers op dezelfde manier geïnstalleerd. SafeKit repliceert de MySQL-software niet. Het repliceert de **MySQL-datamap**, die het volgende bevat:

  * de **databases** en de InnoDB-tablespaces,
  * de **InnoDB-redo logs** en de **binaire logs**,
  * op Windows het configuratiebestand `my.ini`, dat standaard in dezelfde map staat.

De replicatie is synchroon en op byteniveau. Een schrijfbewerking wordt pas bevestigd als ze op beide servers staat, zodat een gecommitte transactie nooit verloren gaat (RPO = 0).

Clients maken verbinding met MySQL via een **virtueel IP-adres**. Na een failover maken ze opnieuw verbinding met hetzelfde adres, zonder wijziging aan de clientzijde.

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-mysql/">⚡ Snelle installatiehandleiding: MySQL (mysql.safe) ></a>

## Hoe de module mysql.safe werkt {#mysql-safe-module}

De module **mysql.safe** is een kant-en-klare SafeKit-configuratie voor MySQL. Ze bestaat voor Windows en Linux. U stelt enkele waarden in via de SafeKit-webconsole:

| Instelling | Windows | Linux |
|---|---|---|
| MySQL-services die SafeKit start (macro SERVICES) | Standaard `mysql`. Voer de naam van uw service in, bijvoorbeeld `MySQL80`. | Standaard `mysqld` (Red Hat-familie). Op Debian en Ubuntu is de service `mysql`. |
| Automatisch starten bij opstarten | SafeKit zet deze services op **Handmatig**. | SafeKit **schakelt** het automatisch starten van deze services bij het opstarten **uit**. |
| Proceschecker | Bewaakt `mysqld.exe`. | Bewaakt `mysqld`. |
| Virtueel IP-adres | Clients en applicaties maken er verbinding mee, standaard op poort 3306. | Zelfde als Windows. |
| Gerepliceerde mappen | Standaard `C:\ProgramData\MySQL\MySQL Server 5.7`. Pas deze map aan voor uw versie, bijvoorbeeld `MySQL Server 8.0`. | Standaard `/var/lib/mysql`. |

Om andere services samen met MySQL opnieuw te starten, voegt u ze toe aan de lijst SERVICES.

De scripts `start_prim` en `stop_prim` van de module zijn generiek: ze starten de services in de volgorde van de lijst SERVICES en stoppen ze in omgekeerde volgorde. Als een service niet start, stopt SafeKit de module en registreert de fout in het logboek. U hoeft geen scripts te schrijven. Als u een specifieke opstart- of afsluitvolgorde nodig hebt, kunt u `start_prim` en `stop_prim` aanpassen via de webconsole.

### Een applicatie op basis van MySQL beschermen {#mysql-based-application}

Als uw applicatie MySQL gebruikt, kan SafeKit de hele applicatie beschermen, niet alleen de database:

  * **Applicatieservices:** voeg de services van uw applicatie toe aan de lijst SERVICES, na de MySQL-services. SafeKit start ze na MySQL, stopt ze vóór MySQL en voert samen met de database een failover van deze services uit.
  * **Applicatiemappen:** voeg de mappen van uw applicatie (bestanden, configuratie, documenten) toe aan de gerepliceerde mappen, naast de mappen van de MySQL-database. SafeKit repliceert ze synchroon, net als de database.
  * **Applicatiecheckers:** voeg een proceschecker toe voor elk proces van uw applicatie, zoals de checker `mysqld` van de module. Voor een grondigere test voegt u een TCP-checker toe op de poort van uw applicatie, of een aangepaste checker: een script dat u zelf schrijft om de applicatie te testen, bijvoorbeeld met een SQL-query of een HTTP-verzoek. Wanneer een checker een storing detecteert, herstart SafeKit de applicatie op dezelfde server of voert het een failover uit naar de andere server.

Dit is een echt verschil met de native oplossingen van MySQL. MySQL-replicatie en InnoDB Cluster beschermen alleen MySQL: de applicatieservers, hun services en hun bestanden hebben een andere oplossing voor hoge beschikbaarheid nodig.

## Wat er gebeurt tijdens een MySQL-failover {#mysql-failover-sequence}

  1. **Normale werking:** MySQL draait op de primaire server. SafeKit repliceert elke schrijfbewerking in de gerepliceerde mappen in realtime naar de secundaire server.
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als een MySQL-proces uitvalt, start SafeKit MySQL eerst opnieuw op dezelfde server.
  3. **Failover:** de secundaire server neemt het virtuele IP-adres over en start de MySQL-services.
  4. **Herstel:** MySQL start en InnoDB voert het normale crashherstel uit op basis van de redo logs. Omdat de redo logs synchroon zijn gerepliceerd, is elke gecommitte transactie aanwezig.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. MySQL blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstart- en hersteltijd van MySQL.

Zie voor details over replicatie, heartbeats en bescherming tegen split-brain de [architectuur van het mirror-cluster](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native hoge beschikbaarheid voor MySQL en SafeKit {#native-mysql-high-availability-vs-safekit}

MySQL biedt native opties voor hoge beschikbaarheid. Ze zijn in sommige gevallen de juiste keuze, bijvoorbeeld voor leesbare replica's, meer dan twee nodes of een zeer korte databasefailover. **SafeKit** is eenvoudiger als u één oplossing met 2 nodes wilt die de database of de applicatie samen met haar bestanden beschermt, met elke editie en zonder gedeelde opslag.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
MySQL replication | Nee: handmatig of met een externe tool | 2 servers | Alleen de database  
MySQL InnoDB Cluster | Ja | 3 servers | Alleen de database  
SafeKit | Ja | 2 servers | Schakelt de hele applicatie om: de database, andere applicatieservices en hun gegevensmappen; alle edities  

## Wanneer SafeKit niet de juiste keuze is voor MySQL {#mysql-safekit-limits}

  * **U hebt leesreplica's nodig** om de leesbelasting te spreiden: gebruik MySQL-replicatie. Met SafeKit is de secundaire server een standby-kopie die MySQL niet opent.
  * **U hebt meer dan twee nodes of multi-primary schrijfbewerkingen nodig:** gebruik MySQL InnoDB Cluster.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie.
  * **De database is zeer groot:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s.

Als u MySQL Enterprise Edition gebruikt, controleer dan de licentievoorwaarden van Oracle voor de secundaire server. Een alternatief is hoge beschikbaarheid op VM-niveau met de module [hyperv.safe](/nl/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) of [kvm.safe](/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): MySQL wordt maar één keer geïnstalleerd, in een virtuele machine, en SafeKit repliceert de hele virtuele machine en voert er een failover van uit. U configureert de services, checkers en mappen van MySQL niet: de hele server wordt beschermd zoals hij is. De failover duurt langer, omdat de hele virtuele machine opnieuw opstart.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor MySQL](/nl/quick-install/safekit-quick-installation-guide-with-mysql/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor MySQL {#mysql-ha-faq}

### Werkt SafeKit met MySQL Community Edition? {#mysql-community}

Ja. SafeKit repliceert de bestanden van de databases, dus het werkt met MySQL Community Edition en MySQL Enterprise Edition.

### Heb ik een derde server nodig? {#mysql-no-third-server}

Nee. InnoDB Cluster heeft minstens drie servers nodig. SafeKit heeft twee servers nodig, zonder witness.

### Werkt SafeKit ook met MariaDB? {#mysql-mariadb}

Ja. Dezelfde module mysql.safe beschermt MariaDB. Zie [Hoge beschikbaarheid voor MariaDB](/nl/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/).

### Kan SafeKit ook de applicatie beschermen die MySQL gebruikt? {#mysql-application-protection}

Ja. Zie [Een applicatie op basis van MySQL beschermen](#mysql-based-application).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: MySQL (mysql.safe)](/nl/quick-install/safekit-quick-installation-guide-with-mysql/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid voor SQL Server](/nl/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor PostgreSQL](/nl/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MariaDB](/nl/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Hoge beschikbaarheid voor Firebird](/nl/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor Oracle](/nl/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

Oracle en MySQL zijn geregistreerde handelsmerken van Oracle en/of haar dochterondernemingen.

{{%  insert-safekit-4-buttons-nl  %}}