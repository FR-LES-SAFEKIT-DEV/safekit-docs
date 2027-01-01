---
title: "Oracle: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/oracle-high-availability-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor Oracle met SafeKit: synchrone replicatie en automatische failover op 2 nodes voor elke editie, ook SE2, zonder RAC, Data Guard of SAN."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt in een Oracle-omgeving, Hoe de module oracle.safe werkt, Wat er gebeurt tijdens een Oracle-failover, Native hoge beschikbaarheid voor Oracle en SafeKit, Wanneer SafeKit niet de juiste keuze is voor Oracle, Veelgestelde vragen over hoge beschikbaarheid voor Oracle, Gerelateerde pagina's"
hashpart: "what-safekit-protects-oracle, oracle-safe-module, oracle-failover-sequence, native-oracle-high-availability-vs-safekit, oracle-safekit-limits, oracle-ha-faq, related-pages"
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
schemaMentions: [{"name": "Oracle Data Guard", "maker": "Oracle"}, {"name": "Oracle Real Application Clusters", "maker": "Oracle"}, {"name": "Oracle Standard Edition High Availability", "maker": "Oracle"}, {"name": "Oracle Active Data Guard", "maker": "Oracle"}, {"name": "Oracle Automatic Storage Management", "maker": "Oracle"}]
schemaApplications: ["Oracle"]
---

# Oracle: hoge beschikbaarheid zonder dataverlies {#oracle-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit beschermt Oracle met een mirror-cluster van twee servers met synchrone replicatie en automatische failover, zonder gedeelde opslag.

Als een server uitvalt, verplaatst SafeKit het virtuele IP-adres en start Oracle opnieuw op de andere server. De oplossing werkt op Windows en Linux.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror-cluster voor Oracle: virtueel IP-adres, automatische failover, automatische failback en realtime replicatie](/images/nl/safekit-oracle-1024.svg "w:512")

## Wat SafeKit beschermt in een Oracle-omgeving {#what-safekit-protects-oracle}

Oracle wordt op beide servers op dezelfde manier geïnstalleerd. SafeKit repliceert de Oracle-software niet. Het repliceert alleen de mappen die wijzigen terwijl de database draait:

  * de **datafiles** van uw database,
  * de **control files**,
  * de **online redo logs**, en de gearchiveerde redo logs als u de ARCHIVELOG-modus gebruikt.

De replicatie is synchroon en op byteniveau. Een schrijfbewerking wordt pas bevestigd als ze op beide servers staat, zodat een gecommitte transactie nooit verloren gaat (RPO = 0).

Clients maken verbinding met Oracle via een **virtueel IP-adres**. Na een failover maken ze opnieuw verbinding met hetzelfde adres, zonder wijziging aan de clientzijde.

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-oracle/">⚡ Snelle installatiehandleiding: Oracle (oracle.safe) ></a>

## Hoe de module oracle.safe werkt {#oracle-safe-module}

De module **oracle.safe** is een kant-en-klare SafeKit-configuratie voor Oracle. Ze bestaat voor Windows en Linux. U stelt enkele waarden in via de SafeKit-webconsole:

| Instelling | Windows | Linux |
|---|---|---|
| Oracle-services die SafeKit start (macro SERVICES) | Standaard `OracleService`. Voer de naam van de service van uw instantie in, bijvoorbeeld `OracleServiceORCL`. U kunt de listenerservice aan de lijst toevoegen. | Standaard `oracle`. Voer de naam van uw systemd-service voor Oracle in, meestal `dbora`, die de listener en de databases start met `dbstart` en `dbshut`. Als deze service niet bestaat, maakt u ze aan voordat u de module configureert. |
| Automatisch starten bij opstarten | SafeKit zet deze services op **Handmatig**. | SafeKit **schakelt** het automatisch starten van deze services bij het opstarten **uit**. |
| Proceschecker | Bewaakt `oracle.exe`. Om slechts één instantie te bewaken, voegt u de SID ervan toe aan de checker. | Bewaakt de achtergrondprocessen van Oracle (`ora_*`). Om slechts één instantie te bewaken, voegt u de SID ervan toe aan de checker. |
| Listener-checker | Optioneel (`tnslsnr.exe`), standaard uitgeschakeld. | Optioneel (`tnslsnr`), standaard uitgeschakeld. |
| Virtueel IP-adres | Gebruikt door de listener van Oracle Net (SQL\*Net). Laat `tnsnames.ora` of uw verbindingsreeksen naar dit adres verwijzen. | Zelfde als Windows. |
| Gerepliceerde mappen | Standaard leeg: u voert de mappen van de datafiles, control files en redo logs in. | Zelfde als Windows. |

Om andere services samen met Oracle opnieuw te starten, bijvoorbeeld de listener, voegt u ze toe aan de lijst SERVICES.

De scripts `start_prim` en `stop_prim` van de module zijn generiek: ze starten de services in de volgorde van de lijst SERVICES en stoppen ze in omgekeerde volgorde. Als een service niet start, stopt SafeKit de module en registreert de fout in het logboek. U hoeft geen scripts te schrijven. Als u een specifieke opstart- of afsluitvolgorde nodig hebt, kunt u `start_prim` en `stop_prim` aanpassen via de webconsole.

### Een applicatie op basis van Oracle beschermen {#oracle-based-application}

Als uw applicatie Oracle gebruikt, kan SafeKit de hele applicatie beschermen, niet alleen de database:

  * **Applicatieservices:** voeg de services van uw applicatie toe aan de lijst SERVICES, na de Oracle-services. SafeKit start ze na Oracle, stopt ze vóór Oracle en voert samen met de database een failover van deze services uit.
  * **Applicatiemappen:** voeg de mappen van uw applicatie (bestanden, configuratie, documenten) toe aan de gerepliceerde mappen, naast de mappen van de Oracle-database. SafeKit repliceert ze synchroon, net als de database.
  * **Applicatiecheckers:** voeg een proceschecker toe voor elk proces van uw applicatie, zoals de checker `oracle.exe` (Windows) of `ora_*` (Linux) van de module. Voor een grondigere test voegt u een TCP-checker toe op de poort van uw applicatie, of een aangepaste checker: een script dat u zelf schrijft om de applicatie te testen, bijvoorbeeld met een SQL-query of een HTTP-verzoek. Wanneer een checker een storing detecteert, herstart SafeKit de applicatie op dezelfde server of voert het een failover uit naar de andere server.

Dit is een echt verschil met de native oplossingen van Oracle. Data Guard en RAC beschermen alleen de database: de applicatieservers, hun services en hun bestanden hebben een andere oplossing voor hoge beschikbaarheid nodig.

## Wat er gebeurt tijdens een Oracle-failover {#oracle-failover-sequence}

  1. **Normale werking:** Oracle draait op de primaire server. SafeKit repliceert elke schrijfbewerking naar de datafiles, control files en redo logs in realtime naar de secundaire server.
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als een Oracle-proces uitvalt, start SafeKit Oracle eerst opnieuw op dezelfde server.
  3. **Failover:** de secundaire server neemt het virtuele IP-adres over en start de Oracle-services.
  4. **Herstel:** Oracle opent de database en voert het normale crashherstel uit op basis van de redo logs. Omdat de redo logs synchroon zijn gerepliceerd, is elke gecommitte transactie aanwezig.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. Oracle blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstart- en crashhersteltijd van Oracle.

Zie voor details over replicatie, heartbeats en bescherming tegen split-brain de [architectuur van het mirror-cluster](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native hoge beschikbaarheid voor Oracle en SafeKit {#native-oracle-high-availability-vs-safekit}

Oracle biedt native opties voor hoge beschikbaarheid. Ze zijn in sommige gevallen de juiste keuze, bijvoorbeeld voor leesbare replica's, meer dan twee nodes of een zeer korte databasefailover. **SafeKit** is eenvoudiger als u één oplossing met 2 nodes wilt die de database of de applicatie samen met haar bestanden beschermt, met elke editie en zonder gedeelde opslag.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
Oracle Data Guard | Ja, met een observer (Fast-Start Failover) | 2 servers + observer | Enterprise Edition  
Oracle Real Application Clusters (RAC) | Ja | 2 servers + gedeelde opslag | Gedeelde opslag; optie van Enterprise Edition  
Oracle Standard Edition High Availability | Ja | 2 servers + gedeelde opslag | Gedeelde opslag (Oracle ASM); Standard Edition 2  
SafeKit | Ja | 2 servers | Schakelt de hele applicatie om: de database, andere applicatieservices en hun gegevensmappen; alle edities  

## Wanneer SafeKit niet de juiste keuze is voor Oracle {#oracle-safekit-limits}

  * **U hebt een leesbare standby-database nodig** voor rapporten of back-ups: gebruik Oracle Active Data Guard. Met SafeKit is de secundaire server een standby-kopie die Oracle niet opent.
  * **U hebt meer dan twee nodes of load balancing van de database nodig:** gebruik Oracle RAC.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie, bijvoorbeeld Data Guard.
  * **De database is zeer groot:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s.
  * **De database staat in Oracle ASM:** SafeKit ondersteunt Oracle ASM niet. Het repliceert mappen met bestanden, dus de database moet in een bestandssysteem staan.

Controleer de licentievoorwaarden van Oracle voor de secundaire server. Een alternatief is hoge beschikbaarheid op VM-niveau met de module [hyperv.safe](/nl/solutions/hyper-v-replication-automatic-failover-load-balancing/) of [kvm.safe](/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/): Oracle wordt maar één keer geïnstalleerd, in een virtuele machine, en SafeKit repliceert de hele virtuele machine en voert er een failover van uit. De failover duurt langer, omdat de hele virtuele machine opnieuw opstart.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor Oracle](/nl/quick-install/safekit-quick-installation-guide-with-oracle/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor Oracle {#oracle-ha-faq}

### Werkt SafeKit met Oracle Standard Edition 2? {#oracle-se2}

Ja. SafeKit repliceert de bestanden van de database, dus het werkt met elke editie van Oracle. U hebt geen Enterprise Edition nodig, die voor Data Guard wel vereist is.

### Kan ik meerdere Oracle-instanties op dezelfde servers beschermen? {#oracle-several-instances}

Ja. Vermeld de services van elke instantie in de macro SERVICES, voeg voor elke SID een checker toe en voeg de mappen van elke database toe aan de gerepliceerde mappen.

### Moet ik mijn applicatie aanpassen? {#oracle-application-changes}

Nee. De applicatie maakt verbinding met het virtuele IP-adres in plaats van met het adres van een server. De database blijft in de gebruikelijke mappen staan.

### Kan SafeKit ook de applicatie beschermen die Oracle gebruikt? {#oracle-application-protection}

Ja. Zie [Een applicatie op basis van Oracle beschermen](#oracle-based-application).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: Oracle (oracle.safe)](/nl/quick-install/safekit-quick-installation-guide-with-oracle/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid voor SQL Server](/nl/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor PostgreSQL](/nl/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MySQL](/nl/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

Oracle en MySQL zijn geregistreerde handelsmerken van Oracle en/of haar dochterondernemingen.

{{%  insert-safekit-4-buttons-nl  %}}