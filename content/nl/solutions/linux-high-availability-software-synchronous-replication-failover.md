---
title: "Linux-software voor hoge beschikbaarheid: failovercluster zonder SAN"
canonical: "https://safekit.eviden.com/nl/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "Hoge beschikbaarheid voor elke Linux-applicatie: cluster met 2 nodes, synchrone replicatie, virtueel IP en automatische failover, zonder SAN of Pacemaker."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt op Linux, Hoe de module mirror.safe werkt op Linux, Hoe werkt het SafeKit mirror-cluster voor Linux?, Native hoge beschikbaarheid voor Linux en SafeKit, Wanneer SafeKit niet de juiste keuze is voor Linux, Veelgestelde vragen over hoge beschikbaarheid voor Linux, Gerelateerde pagina's"
hashpart: "what-safekit-protects-linux, linux-mirror-safe-module, safekit-mirror-cluster, native-linux-high-availability-vs-safekit, safekit-ha-limitations, linux-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Linux-hoge beschikbaarheid met SafeKit: twee servers met opdrachtregelapplicaties en realtime replicatie, gebruikers verbonden via een virtueel IP-adres"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Linux-software voor hoge beschikbaarheid: failovercluster zonder SAN {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit is software voor hoge beschikbaarheid voor Linux. Het beschermt elke applicatie met een mirror-cluster van twee servers: synchrone replicatie, een virtueel IP-adres en automatische failover, zonder gedeelde opslag.

Als een server of de applicatie uitvalt, verplaatst SafeKit het virtuele IP-adres en start de applicatie opnieuw op de andere server, met haar actuele gegevens.

</div>

![Linux-hoge beschikbaarheid met SafeKit: twee servers met opdrachtregelapplicaties en realtime replicatie, gebruikers verbonden via een virtueel IP-adres](/images/en/safekit-high-availability-solutions-linux.webp)

</div>

![SafeKit mirror-cluster voor Linux: virtueel IP-adres, automatische failover, automatische failback en realtime replicatie](/images/nl/safekit-linux-app-1024.svg "w:512")

## Wat SafeKit beschermt op Linux {#what-safekit-protects-linux}

Uw applicatie wordt op beide servers op dezelfde manier geïnstalleerd. SafeKit repliceert de applicatiesoftware en het besturingssysteem niet. Het repliceert alleen de mappen die wijzigen terwijl de applicatie draait, bijvoorbeeld `/var/lib/<app>`, `/etc/<app>` of `/opt/<app>/data`:

  * de **gegevens** van de applicatie, inclusief haar databases,
  * haar **configuratiebestanden**,
  * haar **logs** of elke andere map die een failover moet overleven.

De replicatie is synchroon en op byteniveau, binnen de bestanden. Een schrijfbewerking wordt pas bevestigd als ze op beide servers staat, zodat er bij een failover geen gegevens verloren gaan (RPO = 0). De mappen blijven waar de applicatie ze verwacht: u verplaatst ze niet naar een gedeelde schijf.

Clients maken verbinding met de applicatie via een **virtueel IP-adres**. Na een failover maken ze opnieuw verbinding met hetzelfde adres, zonder wijziging aan de clientzijde.

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/">⚡ Snelle installatiehandleiding: Linux (mirror.safe) ></a>

## Hoe de module mirror.safe werkt op Linux {#linux-mirror-safe-module}

De module **mirror.safe** is de generieke SafeKit-module voor elke Linux-applicatie. Ze wordt met SafeKit geleverd. Het is een lege module die u aanpast in de SafeKit-webconsole: ze heeft geen vooraf ingestelde service en geen vooraf ingestelde gerepliceerde map. U voert de waarden van uw applicatie in, zonder een script te schrijven:

| Instelling | Waarde |
|---|---|
| Services die SafeKit start (macro SERVICES) | Standaard leeg. Voer de namen van de systemd-services van uw applicatie in, in hun opstartvolgorde, gescheiden door komma's. |
| Automatisch starten bij opstarten | SafeKit **schakelt** het automatisch starten van deze services bij het opstarten **uit**: alleen SafeKit start ze, op de primaire server. |
| Virtueel IP-adres | Een adres in hetzelfde subnet als de twee servers. Clients gebruiken dit adres, of een DNS-naam die ernaar verwijst. In de cloud vervangt een cloud-load balancer het. |
| Gerepliceerde mappen | Standaard leeg. Voer de mappen van de gegevens, de configuratie en de logs van de applicatie in. Ze moeten op beide servers bestaan. |
| Procescheckers | Standaard geen. Voeg de processen van de applicatie toe. Als een bewaakt proces stopt, herstart SafeKit de applicatie. |
| Scripts `start_prim` en `stop_prim` | Dezelfde als in de andere applicatiemodules: ze starten de services in de volgorde van de lijst SERVICES en stoppen ze in omgekeerde volgorde. Als een service niet start, stopt SafeKit de module en registreert de fout in het logboek. U kunt ze aanpassen via de webconsole, bijvoorbeeld om uw eigen start- en stopopdrachten uit te voeren. |

### De hele applicatie beschermen {#linux-application-protection}

  * **Meerdere services:** vermeld alle services van de applicatie in de macro SERVICES, bijvoorbeeld een databaseservice, dan de applicatieserver, dan een webfrontend. SafeKit start ze in deze volgorde en voert er samen een failover van uit.
  * **Applicaties die geen systemd-services zijn:** zet hun start- en stopopdrachten in de scripts `start_prim` en `stop_prim`.
  * **Applicatiecheckers:** voeg naast de procescheckers een TCP-checker toe op de poort van de applicatie, of een aangepaste checker: een script dat u zelf schrijft om de applicatie te testen, bijvoorbeeld met een HTTP-verzoek of een SQL-query. Wanneer een checker een storing detecteert, herstart SafeKit de applicatie op dezelfde server of voert het een failover uit naar de andere server.

## Hoe werkt het SafeKit mirror-cluster voor Linux? {#safekit-mirror-cluster}

  1. **Normale werking:** de applicatie draait op de primaire server. SafeKit repliceert elke schrijfbewerking naar de gerepliceerde mappen in realtime en synchroon naar de secundaire server (RPO = 0).
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als een checker een applicatiestoring detecteert, herstart SafeKit de applicatie eerst op dezelfde server.
  3. **Failover:** de secundaire server neemt het virtuele IP-adres over en voert `start_prim` uit, dat de services van de applicatie start.
  4. **Herstel:** de applicatie start zoals na een stroomstoring, met haar actuele gegevens. Een database voert haar normale crashherstel uit.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. De applicatie blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstarttijd van de applicatie.

Zie voor details over replicatie, heartbeats en bescherming tegen split-brain de [architectuur van het mirror-cluster](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/).

## Native hoge beschikbaarheid voor Linux en SafeKit {#native-linux-high-availability-vs-safekit}

Linux biedt native tools voor hoge beschikbaarheid. Ze zijn in sommige gevallen de juiste keuze, bijvoorbeeld om meer dan twee nodes te gebruiken of om een eigen clusterstack te bouwen. **SafeKit** is eenvoudiger als u één product met 2 nodes wilt dat de applicatie samen met haar bestanden beschermt, zonder gedeelde opslag.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
Pacemaker + Corosync + DRBD | Ja | 2 servers (quorumapparaat aanbevolen) | Meerdere tools te configureren; fencing vereist  
SafeKit | Ja | 2 servers | Schakelt de hele applicatie om: de applicatieservices en hun gegevensmappen; één product voor replicatie, virtueel IP-adres en failover  

DRBD is een geregistreerd handelsmerk van LINBIT.

## Wanneer SafeKit niet de juiste keuze is voor Linux {#safekit-ha-limitations}

  * **U hebt meer dan twee nodes of scale-out van dezelfde applicatie nodig:** gebruik een clusterstack of de native clustering van de applicatie. Een SafeKit mirror-module draait op twee servers.
  * **De applicatie bewaart geen gegevens:** meerdere instanties achter een load balancer kunnen volstaan. SafeKit biedt ook [farm-clusters](/nl/architectures/network-load-balancing-cluster/) met load balancing voor stateless applicaties.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie.
  * **De datavolumes zijn zeer groot of bevatten miljoenen bestanden:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s. Ze duurt ook langer bij meer dan ongeveer 1.000.000 bestanden.
  * **U hebt meer dan 32 onafhankelijke modules nodig:** een SafeKit-cluster voert maximaal 32 mirror-modules uit.

Als u de applicatie niet goed kent, is hoge beschikbaarheid op VM-niveau met de module [kvm.safe](/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/) een alternatief: SafeKit repliceert de hele virtuele machine en voert er een failover van uit. De failover duurt langer, omdat de hele virtuele machine opnieuw opstart.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor Linux](/nl/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor Linux {#linux-ha-faq}

### Moet ik mijn applicatie aanpassen? {#linux-application-changes}

Nee. De applicatie blijft in de gebruikelijke mappen staan. Clients maken verbinding met het virtuele IP-adres in plaats van met het adres van een server.

### Kan ik een applicatie beschermen die geen systemd-service is? {#linux-non-service-application}

Ja. Zet de start- en stopopdrachten ervan in de scripts `start_prim` en `stop_prim` van de module, via de webconsole.

### Wat als een gerepliceerde map een mountpoint is? {#linux-mount-point}

In dat geval kan de configuratie mislukken. Zie SK-0030 in de [SafeKit-kennisbank](https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/SafeKit_8.2_Knowledge_Base.pdf) om dit op te lossen.

### Kan ik meerdere applicaties op dezelfde twee servers beschermen? {#linux-several-applications}

Ja. Maak één mirror-module per applicatie, elk met een eigen virtueel IP-adres en eigen mappen. Elke module kan op een andere primaire server draaien, wat een [actief-actief-cluster](/nl/architectures/active-active-cluster-real-time-replication/) oplevert.

### Werkt het in de cloud? {#linux-cloud}

Ja. In AWS, Azure of Google Cloud vervangt een cloud-load balancer het virtuele IP-adres. Zie [hoge beschikbaarheid in de cloud met een mirror-cluster](/nl/solutions/cloud-high-availability-cluster-synchronous-replication-failover/).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: Linux (mirror.safe)](/nl/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
  * [Hoge beschikbaarheid voor Windows](/nl/solutions/windows-high-availability-software-synchronous-replication-failover/)
  * [Load balancing en failover voor Linux](/nl/solutions/linux-load-balancing-failover/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Heartbeat, failover en quorum in een cluster met 2 nodes](/nl/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

{{%  insert-safekit-4-buttons-nl  %}}