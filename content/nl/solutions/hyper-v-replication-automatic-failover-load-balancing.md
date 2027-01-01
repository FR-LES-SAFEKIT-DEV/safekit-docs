---
title: "Hyper-V-failovercluster zonder gedeelde opslag"
canonical: "https://safekit.eviden.com/nl/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "Hoge beschikbaarheid voor Hyper-V met SafeKit: synchrone replicatie en automatische failover van VM's op 2 servers, zonder SAN, witness of Active Directory."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt in een Hyper-V-omgeving, Hoe de module hyperv.safe werkt, Wat er gebeurt tijdens een Hyper-V-failover, Native hoge beschikbaarheid voor Hyper-V en SafeKit, VM-HA-oplossingen op de markt vergeleken, Wanneer SafeKit niet de juiste keuze is voor Hyper-V, Veelgestelde vragen over hoge beschikbaarheid voor Hyper-V, Gerelateerde pagina's"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 33 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Hoge beschikbaarheid van virtuele machines met SafeKit: virtuele machines worden tussen twee hypervisorhosts gerepliceerd en na een storing op de tweede host herstart"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# Hyper-V-failovercluster zonder gedeelde opslag {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Hoge beschikbaarheid voor Hyper-V zonder SAN: SafeKit repliceert virtuele machines in realtime tussen twee servers en herstart ze automatisch bij een storing.

</div>

![Hoge beschikbaarheid van virtuele machines met SafeKit: virtuele machines worden tussen twee hypervisorhosts gerepliceerd en na een storing op de tweede host herstart](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit HA-cluster voor Hyper-V: realtime replicatie van VM's en automatische failover](/images/nl/safekit-vm-repli-720-720.svg "w:512")

## Wat SafeKit beschermt in een Hyper-V-omgeving {#safekit-hyperv-ha-cluster}

De Hyper-V-rol is op beide Windows-servers geïnstalleerd. SafeKit repliceert de map van elke virtuele machine (VM). Deze map moet **alle bestanden van de VM** bevatten:

  * de **VM-configuratie** (`.vmcx`, `.vmrs`),
  * de **virtuele harde schijven** (`.vhdx`),
  * de **productiecontrolepunten** van de VM.

De VM wordt op slechts één server gemaakt. Op de andere server maakt u alleen de lege map ervan. Bij een failover registreert SafeKit de VM in Hyper-V op de andere server vanuit de gerepliceerde configuratie en start haar vervolgens.

De replicatie is synchroon en op byteniveau, met de NTFS-machtigingen van de bestanden. Een schrijfbewerking in de virtuele schijf wordt pas bevestigd als ze op beide servers staat, zodat geen door de VM geschreven gegevens verloren gaan (RPO = 0).

De VM behoudt haar eigen IP-adres. Na een failover start ze opnieuw op de andere server met hetzelfde IP-adres: u configureert geen virtueel IP-adres. Beide servers moeten zich in hetzelfde LAN of VLAN bevinden, met dezelfde namen voor de virtuele switches.

Elke VM draait in haar eigen SafeKit-module (tot 32 VM's). U kiest de primaire server van elke VM, zodat beide servers VM's kunnen draaien (actief-actief).

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ Snelle installatiehandleiding: Hyper-V (hyperv.safe) ></a>

## Hoe de module hyperv.safe werkt {#hyperv-safe-module}

De module **hyperv.safe** is een kant-en-klare SafeKit-configuratie voor Hyper-V op Windows. U stelt enkele waarden in via de SafeKit-webconsole:

| Instelling | Waarde in hyperv.safe |
|---|---|
| `VM_PATH` | De hoofdmap van de gerepliceerde mappen, bijvoorbeeld `D:\Repli-Hyper-V`. |
| `VM_NAME` | De Hyper-V-naam van de VM, bijvoorbeeld `VM1`. SafeKit repliceert de map `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` en `FORCE_STOP` | Standaard `stop`: het gastbesturingssysteem wordt afgesloten. `save` slaat de status van de VM op en `off` schakelt haar uit. |
| Starten | `start_prim` start de Hyper-V-beheerservice, registreert de VM als die nog niet bekend is op deze server en start haar. Als een normale start mislukt, verwijdert het script de opgeslagen status en start het de VM opnieuw. |
| Automatisch starten bij opstarten | SafeKit stelt de **Automatic Start Action** van de VM in op **Nothing**: SafeKit start de VM, niet de Hyper-V-host. |
| VM-checker | Een aangepaste checker (`vmcheck.ps1`) gebruikt de **Hyper-V Heartbeat Service** van de VM. Als de VM niet meer reageert (vastgelopen, gecrasht of gestopt), herstart SafeKit haar op dezelfde server. Na 3 herstarts binnen 24 uur voert SafeKit een failover van de VM uit naar de andere server. Met de actie `stopstart` gebeurt de failover onmiddellijk. De checker wacht 50 seconden tot de VM is opgestart (`-InitialGrace 10`, in stappen van 5 seconden). |
| Bestaande VM | Als de bestanden van een VM in meerdere mappen staan, exporteert u de VM naar één map en importeert u haar opnieuw. Het script `preparevm.ps1` van de module doet dit voor u. |

De gerepliceerde map moet op een **NTFS**-volume staan: ReFS wordt niet ondersteund. Gebruik alleen **productiecontrolepunten**: standaardcontrolepunten worden niet ondersteund.

De scripts van de module zijn generiek voor elke Hyper-V-VM. U hoeft geen scripts te schrijven. Als u een specifieke volgorde nodig hebt, kunt u ze aanpassen via de webconsole.

### De applicaties in de VM beschermen {#hyperv-applications-in-the-vm}

Met hoge beschikbaarheid op VM-niveau herstart SafeKit de hele VM: het besturingssysteem, de applicaties en hun gegevens. U hoeft de applicaties niet te kennen.

De VM-checker detecteert dat de VM gestopt, gecrasht of vastgelopen is. Hij ziet geen applicatie die uitvalt in een draaiende VM. Om dat te detecteren:

  * **TCP-checker:** voeg een TCP-checker toe op het IP-adres van de VM en de poort van de applicatie.
  * **Aangepaste checker:** voeg een script toe dat de applicatie test, bijvoorbeeld met een SQL-query of een HTTP-verzoek.

Wanneer een checker een storing detecteert, herstart SafeKit de VM op dezelfde server of voert het een failover van de VM uit naar de andere server.

## Wat er gebeurt tijdens een Hyper-V-failover {#safekit-hyperv-ha-how-it-works}

  1. **Normale werking:** de VM draait op de primaire server. SafeKit repliceert elke schrijfbewerking in de VM-bestanden in realtime naar de secundaire server.
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als de VM niet meer reageert op de Hyper-V-heartbeat, herstart SafeKit haar eerst op dezelfde server.
  3. **Failover:** de secundaire server registreert de VM zo nodig in Hyper-V en start haar vanaf zijn actuele kopie van de VM-bestanden.
  4. **Herstel:** het gastbesturingssysteem start op zoals na een stroomstoring. De bestandssystemen en de databases in de VM voeren hun normale crashherstel uit. Omdat elke schrijfbewerking synchroon is gerepliceerd, gaan er geen gecommitte gegevens verloren.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. De VM blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstarttijd van de VM.

Via de webconsole kunt u een VM ook naar de andere server verplaatsen voor gepland onderhoud. SafeKit sluit de VM netjes af en start haar op de andere server. Dit is geen livemigratie: de VM start opnieuw op.

## Native hoge beschikbaarheid voor Hyper-V en SafeKit {#safekit-hyperv-ha-comparison}

Windows Server biedt native opties voor hoge beschikbaarheid van Hyper-V. Ze zijn de juiste keuze voor grote clusters, met veel hosts en livemigratie. **SafeKit** is eenvoudiger als u een Hyper-V-cluster met 2 servers wilt zonder gedeelde opslag, zonder quorumwitness en zonder Active Directory.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering op een SAN | Ja | 2 servers + gedeelde opslag + quorumwitness | Active Directory meestal vereist (werkgroepclusters ondersteund voor Hyper-V sinds Windows Server 2025)  
Hyper-V + Storage Spaces Direct | Ja | 2 servers + quorumwitness | Windows Server Datacenter-editie  
Hyper-V Replica | Nee: handmatige failover | 2 servers | Asynchrone replicatie, elke 30 seconden, 5 of 15 minuten: recente gegevens kunnen verloren gaan  
SafeKit | Ja | 2 servers | Synchrone bestandsreplicatie en VM-failover in één product; geen witness, geen Active Directory; Hyper-V op Windows Server of Windows 11

{{%  insert-safekit-comparison-vm-ha-nl  %}}

## Wanneer SafeKit niet de juiste keuze is voor Hyper-V {#safekit-ha-limitations}

  * **U hebt meer dan twee hosts of livemigratie tussen veel hosts nodig:** gebruik Windows Server Failover Clustering met gedeelde opslag of Storage Spaces Direct.
  * **De applicatie kan geen herstart van de VM verdragen:** een SafeKit-failover herstart de VM. Voor een kortere failover beschermt u de applicatie zelf met een module op applicatieniveau, bijvoorbeeld de module [SQL Server](/nl/solutions/sql-server-high-availability-synchronous-replication-failover/).
  * **De VM-bestanden staan op ReFS of gebruiken standaardcontrolepunten:** verplaats ze naar een NTFS-volume en gebruik productiecontrolepunten.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie, zoals Hyper-V Replica.
  * **De VM's zijn zeer groot:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor Hyper-V](/nl/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor Hyper-V {#hyperv-ha-faq}

### Heb ik Active Directory, een SAN of een quorumwitness nodig? {#hyperv-no-ad-san-witness}

Nee. SafeKit gebruikt geen Windows Server Failover Clustering. De twee servers kunnen in een werkgroep staan, met alleen lokale schijven. Een split-brain-checker vervangt de quorumwitness.

### Kunnen beide servers tegelijk VM's draaien? {#hyperv-active-active}

Ja. Implementeer één module hyperv.safe per VM en kies de primaire server ervan. Bijvoorbeeld: VM 1 draait op server 1 en VM 2 op server 2. Elke VM wordt naar de andere server gerepliceerd en schakelt onafhankelijk over.

### Behoudt de VM haar IP-adres na een failover? {#hyperv-ip-address}

Ja. De VM start opnieuw op de andere server met hetzelfde IP-adres. Beide servers moeten zich in hetzelfde LAN of VLAN bevinden en de virtuele switches die de VM gebruikt, moeten op beide servers dezelfde namen hebben.

### Wat bewaakt de VM-checker? {#hyperv-heartbeat-checker}

Hij gebruikt de Hyper-V Heartbeat Service, een integratieservice die in de VM draait. Als de VM niet op de heartbeat antwoordt, herstart SafeKit haar. Schort de checker voor onderhoud op voordat u de VM stopt of een controlepunt terugzet.

### Welke gastbesturingssystemen worden ondersteund? {#hyperv-guest-os}

SafeKit is niet afhankelijk van het gastbesturingssysteem. Het repliceert de VM-bestanden en start de VM met Hyper-V, zodat Windows- en Linux-VM's op dezelfde manier worden beschermd. De VM-checker gebruikt de Hyper-V Heartbeat Service: houd de Hyper-V-integratieservices in de VM ingeschakeld. Ze zijn ingebouwd in Windows en in recente Linux-kernels.

### Kan ik de applicatie in de VM beschermen? {#hyperv-application-protection}

Ja. Zie [De applicaties in de VM beschermen](#hyperv-applications-in-the-vm).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: Hyper-V (hyperv.safe)](/nl/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [Hoge beschikbaarheid voor KVM](/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid op VM-niveau of op applicatieniveau: welke kiezen?](/nl/best-practises/vm-ha-vs-application-ha/)
  * [Hoge beschikbaarheid voor SQL Server](/nl/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor Oracle](/nl/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor PostgreSQL](/nl/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

Microsoft, Windows Server en Hyper-V zijn handelsmerken van de Microsoft-groep.

{{%  insert-safekit-4-buttons-nl  %}}