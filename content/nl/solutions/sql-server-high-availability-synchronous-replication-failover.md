---
title: "SQL Server: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/sql-server-high-availability-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor SQL Server met SafeKit: synchrone replicatie en automatische failover op 2 nodes voor elke editie, ook Express en Standard, zonder SAN."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt in een SQL Server-omgeving, Hoe de module sqlserver.safe werkt, Wat er gebeurt tijdens een SQL Server-failover, Native hoge beschikbaarheid voor SQL Server en SafeKit, Wanneer SafeKit niet de juiste keuze is voor SQL Server, Veelgestelde vragen over hoge beschikbaarheid voor SQL Server, Gerelateerde pagina's"
hashpart: "what-safekit-protects-sqlserver, sqlserver-safe-module, sqlserver-failover-sequence, native-sqlserver-high-availability-vs-safekit, sqlserver-safekit-limits, sqlserver-ha-faq, related-pages"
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
schemaMentions: [{"name": "SQL Server Always On availability groups", "maker": "Microsoft"}, {"name": "SQL Server Always On failover cluster instances", "maker": "Microsoft"}, {"name": "SQL Server Basic availability groups", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}]
schemaApplications: ["Microsoft SQL Server"]
---

# SQL Server: hoge beschikbaarheid zonder dataverlies {#sql-server-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit beschermt Microsoft SQL Server met een mirror-cluster van twee servers met synchrone replicatie en automatische failover, zonder gedeelde opslag.

Als een server uitvalt, verplaatst SafeKit het virtuele IP-adres en start SQL Server opnieuw op de andere server. De oplossing werkt met alle edities van SQL Server.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror-cluster voor Microsoft SQL Server: virtueel IP-adres, automatische failover, automatische failback en realtime replicatie](/images/nl/safekit-sql-server-6-1024.svg "w:512")

## Wat SafeKit beschermt in een SQL Server-omgeving {#what-safekit-protects-sqlserver}

SQL Server wordt op beide servers op dezelfde manier geïnstalleerd. SafeKit repliceert de SQL Server-software niet. Het repliceert alleen de mappen die wijzigen terwijl SQL Server draait:

  * de **gegevensbestanden** (`.mdf`, `.ndf`) van uw databases,
  * de **transactielogbestanden** (`.ldf`),
  * de **systeemdatabases** (`master`, `msdb`, `model`), zodat logins, SQL Server Agent-jobs en instellingen ook op de andere server staan.

De replicatie is synchroon en op byteniveau. Een schrijfbewerking wordt pas bevestigd als ze op beide servers staat, zodat een gecommitte transactie nooit verloren gaat (RPO = 0).

Clients maken verbinding met SQL Server via een **virtueel IP-adres**. Na een failover maken ze opnieuw verbinding met hetzelfde adres, zonder wijziging aan de clientzijde.

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/">⚡ Snelle installatiehandleiding: SQL Server (sqlserver.safe) ></a>

## Hoe de module sqlserver.safe werkt {#sqlserver-safe-module}

De module **sqlserver.safe** is een kant-en-klare SafeKit-configuratie voor Microsoft SQL Server op Windows. U stelt enkele waarden in via de SafeKit-webconsole:

| Instelling | Waarde in sqlserver.safe |
|---|---|
| SQL Server-services die SafeKit start (macro SERVICES) | Standaard `MSSQLServer`, voor de standaardinstantie. Voer voor een benoemde instantie `MSSQL$<instance>` in. |
| Automatisch starten bij opstarten | SafeKit zet deze services op **Handmatig**. |
| Proceschecker | Bewaakt `sqlservr.exe`. Als dit proces stopt, start SafeKit SQL Server opnieuw. |
| Virtueel IP-adres | Clients en applicaties maken er verbinding mee, bijvoorbeeld op poort 1433 voor de standaardinstantie. |
| Gerepliceerde mappen | Standaard de mappen `DATA` en `Log` van een standaardinstantie van SQL Server 2022 (`C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA` en `...\MSSQL\Log`). Pas ze aan voor uw versie, instantie en databasemappen. |

Om andere services samen met SQL Server opnieuw te starten, bijvoorbeeld SQL Server Agent (`SQLSERVERAGENT`, of `SQLAgent$<instance>` voor een benoemde instantie), voegt u ze toe aan de lijst SERVICES.

De scripts `start_prim` en `stop_prim` van de module zijn generiek: ze starten de services in de volgorde van de lijst SERVICES en stoppen ze in omgekeerde volgorde. Als een service niet start, stopt SafeKit de module en registreert de fout in het logboek. U hoeft geen scripts te schrijven. Als u een specifieke opstart- of afsluitvolgorde nodig hebt, kunt u `start_prim` en `stop_prim` aanpassen via de webconsole.

### Een applicatie op basis van SQL Server beschermen {#sqlserver-based-application}

Als uw applicatie SQL Server gebruikt, kan SafeKit de hele applicatie beschermen, niet alleen de database:

  * **Applicatieservices:** voeg de services van uw applicatie toe aan de lijst SERVICES, na de SQL Server-services. SafeKit start ze na SQL Server, stopt ze vóór SQL Server en voert samen met de database een failover van deze services uit.
  * **Applicatiemappen:** voeg de mappen van uw applicatie (bestanden, configuratie, documenten) toe aan de gerepliceerde mappen, naast de mappen van de SQL Server-database. SafeKit repliceert ze synchroon, net als de database.
  * **Applicatiecheckers:** voeg een proceschecker toe voor elk proces van uw applicatie, zoals de checker `sqlservr.exe` van de module. Voor een grondigere test voegt u een TCP-checker toe op de poort van uw applicatie, of een aangepaste checker: een script dat u zelf schrijft om de applicatie te testen, bijvoorbeeld met een SQL-query of een HTTP-verzoek. Wanneer een checker een storing detecteert, herstart SafeKit de applicatie op dezelfde server of voert het een failover uit naar de andere server.

Dit is een echt verschil met de native oplossingen van SQL Server. Always On availability groups en failover cluster instances beschermen alleen SQL Server: de applicatieservers, hun services en hun bestanden hebben een andere oplossing voor hoge beschikbaarheid nodig.

## Wat er gebeurt tijdens een SQL Server-failover {#sqlserver-failover-sequence}

  1. **Normale werking:** SQL Server draait op de primaire server. SafeKit repliceert elke schrijfbewerking in de gerepliceerde mappen in realtime naar de secundaire server.
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als een SQL Server-proces uitvalt, start SafeKit SQL Server eerst opnieuw op dezelfde server.
  3. **Failover:** de secundaire server neemt het virtuele IP-adres over en start de SQL Server-services.
  4. **Herstel:** SQL Server start en voert het normale crashherstel uit op basis van de transactielogs. Omdat de logs synchroon zijn gerepliceerd, is elke gecommitte transactie aanwezig.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. SQL Server blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstart- en hersteltijd van SQL Server.

Zie voor details over replicatie, heartbeats en bescherming tegen split-brain de [architectuur van het mirror-cluster](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native hoge beschikbaarheid voor SQL Server en SafeKit {#native-sqlserver-high-availability-vs-safekit}

SQL Server biedt native opties voor hoge beschikbaarheid. Ze zijn in sommige gevallen de juiste keuze, bijvoorbeeld voor leesbare replica's, meer dan twee nodes of een zeer korte databasefailover. **SafeKit** is eenvoudiger als u één oplossing met 2 nodes wilt die de database of de applicatie samen met haar bestanden beschermt, met elke editie en zonder gedeelde opslag.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
SQL Server Always On availability groups | Ja | 2 servers + quorumwitness | Enterprise Edition (basisbeschikbaarheidsgroepen in Standard Edition: één database per groep)  
SQL Server Always On failover cluster instances | Ja | 2 servers + quorumwitness | Gedeelde opslag  
SafeKit | Ja | 2 servers | Schakelt de hele applicatie om: de database, andere applicatieservices en hun gegevensmappen; alle edities  

Meer informatie: [SafeKit, een alternatief voor Always On voor SQL Server Express en Standard](</nl/best-practises/alternative-always-on-sql-server-express-standard-editions/>).

## Wanneer SafeKit niet de juiste keuze is voor SQL Server {#sqlserver-safekit-limits}

  * **U hebt een leesbare secundaire replica nodig** voor rapporten of back-ups: gebruik Always On availability groups (Enterprise Edition).
  * **U hebt meer dan twee nodes nodig:** gebruik Always On availability groups of een failover cluster instance.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie.
  * **De database is zeer groot:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s.

Controleer de licentievoorwaarden van Microsoft voor de secundaire server. Een alternatief is hoge beschikbaarheid op VM-niveau met de module [hyperv.safe](/nl/solutions/hyper-v-replication-automatic-failover-load-balancing/): SQL Server wordt maar één keer geïnstalleerd, in een virtuele machine, en SafeKit repliceert de hele virtuele machine en voert er een failover van uit. De failover duurt langer, omdat de hele virtuele machine opnieuw opstart.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor SQL Server](/nl/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor SQL Server {#sqlserver-ha-faq}

### Werkt SafeKit met SQL Server Express en Standard? {#sqlserver-express-standard}

Ja. SafeKit repliceert de bestanden van de databases, dus het werkt met elke editie van SQL Server, ook Express. Always On availability groups met meerdere databases en leesbare secundaire replica's vereisen de Enterprise Edition. Zie ook [SafeKit, een alternatief voor Always On voor SQL Server Express en Standard](/nl/best-practises/alternative-always-on-sql-server-express-standard-editions/).

### Kan ik een benoemde instantie of meerdere instanties beschermen? {#sqlserver-named-instances}

Ja. Voer de service van elke instantie (`MSSQL$<instance>`) in de lijst SERVICES in en voeg de mappen van elke instantie toe aan de gerepliceerde mappen.

### Gaan SQL Server Agent-jobs en logins mee bij een failover? {#sqlserver-agent-logins}

Ja, als de systeemdatabases in de gerepliceerde mappen staan. Voeg de SQL Server Agent-service toe aan de lijst SERVICES, zodat de jobs op de nieuwe primaire server draaien.

### Heb ik Active Directory of een Windows-failovercluster nodig? {#sqlserver-no-ad}

Nee. SafeKit gebruikt geen Windows Server Failover Clustering en heeft geen domein, quorumwitness of gedeelde opslag nodig.

### Kan SafeKit SQL Server op Linux beschermen? {#sqlserver-linux}

Ja. De module sqlserver.safe is bedoeld voor Windows. Begin op Linux met de generieke module **mirror.safe**: voer de service `mssql-server` in de lijst SERVICES in, voeg een checker toe op het proces `sqlservr` en repliceer de map `/var/opt/mssql`, die de databases en hun logs bevat.

### Kan SafeKit ook de applicatie beschermen die SQL Server gebruikt? {#sqlserver-application-protection}

Ja. Zie [Een applicatie op basis van SQL Server beschermen](#sqlserver-based-application).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: SQL Server (sqlserver.safe)](/nl/quick-install/safekit-quick-installation-guide-with-microsoft-sql-server/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid voor PostgreSQL](/nl/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MySQL](/nl/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MariaDB](/nl/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Hoge beschikbaarheid voor Firebird](/nl/solutions/firebird-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor Oracle](/nl/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

Microsoft en SQL Server zijn handelsmerken van de Microsoft-groep.

{{%  insert-safekit-4-buttons-nl  %}}