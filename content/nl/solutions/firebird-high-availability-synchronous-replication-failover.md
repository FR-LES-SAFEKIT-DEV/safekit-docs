---
title: "Firebird: hoge beschikbaarheid zonder dataverlies"
canonical: "https://safekit.eviden.com/nl/solutions/firebird-high-availability-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor Firebird met SafeKit: synchrone replicatie en automatische failover op 2 nodes van server en databases op Windows of Linux, zonder SAN."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt in een Firebird-omgeving, Hoe de module firebird.safe werkt, Wat er gebeurt tijdens een Firebird-failover, Native hoge beschikbaarheid voor Firebird en SafeKit, Wanneer SafeKit niet de juiste keuze is voor Firebird, Veelgestelde vragen over hoge beschikbaarheid voor Firebird, Gerelateerde pagina's"
hashpart: "what-safekit-protects-firebird, firebird-safe-module, firebird-failover-sequence, native-firebird-high-availability-vs-safekit, firebird-safekit-limits, firebird-ha-faq, related-pages"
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
schemaMentions: [{"name": "Firebird", "maker": "Firebird Project"}, {"name": "Firebird replication", "maker": "Firebird Project"}]
schemaApplications: ["Firebird"]
---

# Firebird: hoge beschikbaarheid zonder dataverlies {#firebird-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit beschermt Firebird met een mirror-cluster van twee servers met synchrone replicatie en automatische failover, zonder gedeelde opslag.

Als een server uitvalt, verplaatst SafeKit het virtuele IP-adres en start Firebird opnieuw op de andere server. De oplossing werkt op Windows en Linux.

</div>

![Hoge beschikbaarheid van databases met SafeKit: twee databaseservers met synchrone replicatie en automatische failover, met verbonden applicaties eronder](/images/en/safekit-high-availability-solutions-db.webp)

</div>

![SafeKit mirror-cluster voor Firebird: virtueel IP-adres, automatische failover, automatische failback en realtime replicatie](/images/nl/safekit-firebird-1024.svg "w:512")

## Wat SafeKit beschermt in een Firebird-omgeving {#what-safekit-protects-firebird}

Firebird wordt op beide servers op dezelfde manier geïnstalleerd. SafeKit repliceert de Firebird-software niet. Het repliceert de mappen die het volgende bevatten:

  * uw **databasebestanden** (`.fdb`),
  * de configuratiebestanden die u wijzigt, bijvoorbeeld `databases.conf`, als u hun map toevoegt.

Een Firebird-database is één bestand dat bij elke schrijfbewerking wijzigt. SafeKit repliceert elke schrijfbewerking synchroon, op byteniveau.

De replicatie is synchroon en op byteniveau. Een schrijfbewerking wordt pas bevestigd als ze op beide servers staat, zodat een gecommitte transactie nooit verloren gaat (RPO = 0).

Clients maken verbinding met Firebird via een **virtueel IP-adres**. Na een failover maken ze opnieuw verbinding met hetzelfde adres, zonder wijziging aan de clientzijde.

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-firebird/">⚡ Snelle installatiehandleiding: Firebird (firebird.safe) ></a>

## Hoe de module firebird.safe werkt {#firebird-safe-module}

De module **firebird.safe** is een kant-en-klare SafeKit-configuratie voor Firebird. Ze bestaat voor Windows en Linux. U stelt enkele waarden in via de SafeKit-webconsole:

| Instelling | Windows | Linux |
|---|---|---|
| Firebird-services die SafeKit start (macro SERVICES) | Standaard `Firebird Server - DefaultInstance`. | Standaard `firebird`. Voer de naam van uw systemd-service in als die anders is. |
| Automatisch starten bij opstarten | SafeKit zet deze services op **Handmatig**. | SafeKit **schakelt** het automatisch starten van deze services bij het opstarten **uit**. |
| Proceschecker | Bewaakt `firebird.exe`. | Bewaakt `firebird`. |
| Virtueel IP-adres | Clients en applicaties maken er verbinding mee, standaard op poort 3050. | Zelfde als Windows. |
| Gerepliceerde mappen | Standaard de map van de voorbeelddatabase van Firebird 3.0 (`C:\Program Files\Firebird\Firebird_3_0\examples\empbuild`). Vervang deze door de mappen van uw databases. | Standaard `/opt/firebird/examples/empbuild`. Vervang deze door de mappen van uw databases. |

Om andere services samen met Firebird opnieuw te starten, voegt u ze toe aan de lijst SERVICES.

De scripts `start_prim` en `stop_prim` van de module zijn generiek: ze starten de services in de volgorde van de lijst SERVICES en stoppen ze in omgekeerde volgorde. Als een service niet start, stopt SafeKit de module en registreert de fout in het logboek. U hoeft geen scripts te schrijven. Als u een specifieke opstart- of afsluitvolgorde nodig hebt, kunt u `start_prim` en `stop_prim` aanpassen via de webconsole.

### Een applicatie op basis van Firebird beschermen {#firebird-based-application}

Als uw applicatie Firebird gebruikt, kan SafeKit de hele applicatie beschermen, niet alleen de database:

  * **Applicatieservices:** voeg de services van uw applicatie toe aan de lijst SERVICES, na de Firebird-services. SafeKit start ze na Firebird, stopt ze vóór Firebird en voert samen met de database een failover van deze services uit.
  * **Applicatiemappen:** voeg de mappen van uw applicatie (bestanden, configuratie, documenten) toe aan de gerepliceerde mappen, naast de mappen van de Firebird-database. SafeKit repliceert ze synchroon, net als de database.
  * **Applicatiecheckers:** voeg een proceschecker toe voor elk proces van uw applicatie, zoals de checker `firebird` van de module. Voor een grondigere test voegt u een TCP-checker toe op de poort van uw applicatie, of een aangepaste checker: een script dat u zelf schrijft om de applicatie te testen, bijvoorbeeld met een SQL-query of een HTTP-verzoek. Wanneer een checker een storing detecteert, herstart SafeKit de applicatie op dezelfde server of voert het een failover uit naar de andere server.

Dit is een echt verschil met de native oplossingen van Firebird. Firebird-replicatie beschermt alleen de database en biedt geen automatische failover: de applicatieservers, hun services en hun bestanden hebben een andere oplossing voor hoge beschikbaarheid nodig.

## Wat er gebeurt tijdens een Firebird-failover {#firebird-failover-sequence}

  1. **Normale werking:** Firebird draait op de primaire server. SafeKit repliceert elke schrijfbewerking in de gerepliceerde mappen in realtime naar de secundaire server.
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als een Firebird-proces uitvalt, start SafeKit Firebird eerst opnieuw op dezelfde server.
  3. **Failover:** de secundaire server neemt het virtuele IP-adres over en start de Firebird-services.
  4. **Herstel:** Firebird start en opent de databases. Omdat elke schrijfbewerking synchroon is gerepliceerd, is elke gecommitte transactie aanwezig.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. Firebird blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstart- en hersteltijd van Firebird.

Zie voor details over replicatie, heartbeats en bescherming tegen split-brain de [architectuur van het mirror-cluster](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native hoge beschikbaarheid voor Firebird en SafeKit {#native-firebird-high-availability-vs-safekit}

Firebird biedt native opties voor hoge beschikbaarheid. Ze zijn in sommige gevallen de juiste keuze, bijvoorbeeld voor leesbare replica's, meer dan twee nodes of een zeer korte databasefailover. **SafeKit** is eenvoudiger als u één oplossing met 2 nodes wilt die de database of de applicatie samen met haar bestanden beschermt, met elke editie en zonder gedeelde opslag.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
Firebird replication | Nee: handmatig of met een externe tool | 2 servers | Alleen de database; synchroon of asynchroon (Firebird 4 en later)  
SafeKit | Ja | 2 servers | Schakelt de hele applicatie om: de database, andere applicatieservices en hun gegevensmappen; alle edities  

## Wanneer SafeKit niet de juiste keuze is voor Firebird {#firebird-safekit-limits}

  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie.
  * **De database is zeer groot:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s.

Een alternatief is hoge beschikbaarheid op VM-niveau met de module [hyperv.safe](/nl/solutions/hyper-v-replication-automatic-failover-load-balancing/) (Windows) of [kvm.safe](/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) (Linux): Firebird wordt maar één keer geïnstalleerd, in een virtuele machine, en SafeKit repliceert de hele virtuele machine en voert er een failover van uit. U configureert de services, checkers en mappen van Firebird niet: de hele server wordt beschermd zoals hij is. De failover duurt langer, omdat de hele virtuele machine opnieuw opstart.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor Firebird](/nl/quick-install/safekit-quick-installation-guide-with-firebird/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor Firebird {#firebird-ha-faq}

### Welke Firebird-versies ondersteunt SafeKit? {#firebird-versions}

SafeKit is niet afhankelijk van de Firebird-versie. Het start de Firebird-service en repliceert de databasebestanden. De standaardwaarden van de module gelden voor Firebird 3.0: pas de servicenaam en de mappen aan voor uw versie.

### Biedt Firebird-replicatie automatische failover? {#firebird-native-failover}

Nee. Firebird 4 en later repliceren de database, maar de overschakeling naar de replica gebeurt handmatig of vereist een externe tool. SafeKit voegt automatische failover, het virtuele IP-adres en de replicatie van de applicatie toe.

### Kan SafeKit ook de applicatie beschermen die Firebird gebruikt? {#firebird-application-protection}

Ja. Zie [Een applicatie op basis van Firebird beschermen](#firebird-based-application).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: Firebird (firebird.safe)](/nl/quick-install/safekit-quick-installation-guide-with-firebird/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid voor SQL Server](/nl/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor PostgreSQL](/nl/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MySQL](/nl/solutions/mysql-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor MariaDB](/nl/solutions/mariadb-simplest-high-availability-cluster-synchronous-replication-failover-redundant-servers/)
  * [Hoge beschikbaarheid voor Oracle](/nl/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

{{%  insert-safekit-4-buttons-nl  %}}