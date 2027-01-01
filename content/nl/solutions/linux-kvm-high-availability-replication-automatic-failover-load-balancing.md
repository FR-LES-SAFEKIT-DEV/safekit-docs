---
title: "Linux KVM-failovercluster zonder gedeelde opslag"
canonical: "https://safekit.eviden.com/nl/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "Hoge beschikbaarheid voor KVM met SafeKit: synchrone replicatie en automatische failover van virtuele Linux KVM-machines op 2 servers, zonder SAN, Ceph of DRBD."
category: "solutions"
lang: "nl"
topics: "Wat SafeKit beschermt in een KVM-omgeving, Hoe de module kvm.safe werkt, Wat er gebeurt tijdens een KVM-failover, Native hoge beschikbaarheid voor KVM en SafeKit, VM-HA-oplossingen op de markt vergeleken, Wanneer SafeKit niet de juiste keuze is voor KVM, Veelgestelde vragen over hoge beschikbaarheid voor KVM, Gerelateerde pagina's"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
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
schemaApplications: ["KVM"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Proxmox VE HA", "maker": "Proxmox Server Solutions"}, {"name": "Ceph", "maker": "Ceph Foundation"}]
---

# Linux KVM-failovercluster zonder gedeelde opslag {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Hoge beschikbaarheid voor KVM zonder SAN: SafeKit repliceert virtuele Linux-machines in realtime tussen twee servers en herstart ze automatisch bij een storing.

</div>

![Hoge beschikbaarheid van virtuele machines met SafeKit: virtuele machines worden tussen twee hypervisorhosts gerepliceerd en na een storing op de tweede host herstart](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![SafeKit HA-cluster voor KVM: realtime replicatie van VM's en automatische failover](/images/nl/safekit-kvm-repli-720-720.svg "w:512")

## Wat SafeKit beschermt in een KVM-omgeving {#safekit-kvm-ha-cluster}

KVM en libvirt zijn op beide Linux-servers geïnstalleerd. SafeKit repliceert de map van elke virtuele machine (VM). Deze map bevat:

  * de **virtuele schijven** van de VM (imagebestanden van het type `.qcow2` of raw),
  * optioneel de libvirt-**snapshotmetadata** van de VM (`/var/lib/libvirt/qemu/snapshot/<VM>`).

De VM-definitie (het XML-bestand van libvirt) wordt niet gerepliceerd. U definieert de VM op beide servers met `virsh define`, vanuit hetzelfde XML-bestand. Wanneer u de VM-configuratie op één server wijzigt, past u die opnieuw toe op de andere server.

De replicatie is synchroon en op byteniveau. Een schrijfbewerking in de virtuele schijf wordt pas bevestigd als ze op beide servers staat, zodat geen door de VM geschreven gegevens verloren gaan (RPO = 0).

De VM behoudt haar eigen IP-adres. Na een failover start ze opnieuw op de andere server met hetzelfde IP-adres: u configureert geen virtueel IP-adres. Beide servers moeten zich in hetzelfde LAN of VLAN bevinden.

Elke VM draait in haar eigen SafeKit-module (tot 32 VM's). U kiest de primaire server van elke VM, zodat beide servers VM's kunnen draaien (actief-actief).

<a class="btn-quick-install" href="/nl/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ Snelle installatiehandleiding: KVM (kvm.safe) ></a>

## Hoe de module kvm.safe werkt {#kvm-safe-module}

De module **kvm.safe** is een kant-en-klare SafeKit-configuratie voor KVM op Linux. U stelt twee waarden in via de SafeKit-webconsole, `VM_PATH` en `VM_NAME`:

| Instelling | Waarde in kvm.safe |
|---|---|
| `VM_PATH` | Standaard `/var/lib/libvirt/images`: de hoofdmap van de gerepliceerde mappen. |
| `VM_NAME` | Standaard `vm1`: de libvirt-naam van de VM. SafeKit repliceert de map `VM_PATH/VM_NAME`. |
| Starten | `start_prim` voert `virsh start` uit en controleert of de VM de status `running` bereikt. Zo niet, dan registreert SafeKit de fout in het logboek en stopt het de module. |
| Stoppen | `stop_prim` voert `virsh shutdown` uit: het gastbesturingssysteem wordt netjes afgesloten. Een geforceerde stop voert `virsh destroy --graceful` uit. |
| VM-checker | Een aangepaste checker (`vmcheck`) leest elke 5 seconden de status van de VM met `virsh domstate`. Als de VM niet draait, herstart SafeKit haar op dezelfde server. Na 3 herstarts binnen 24 uur voert SafeKit een failover van de VM uit naar de andere server. Met de actie `stopstart` gebeurt de failover onmiddellijk. |
| Automatisch starten bij opstarten | Schakel de libvirt-autostart van de VM op beide servers uit (`virsh autostart <VM> --disable`): SafeKit start de VM. |
| Snapshots | Om de libvirt-snapshots van de VM te repliceren, schakelt u de tweede gerepliceerde map van de module in (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

Plaats elke VM in een eigen map voordat u de module configureert: verplaats bijvoorbeeld `vm1.qcow2` naar `/var/lib/libvirt/images/vm1/` en wijzig het schijfpad met `virsh edit`. Stel de schijfcache in op `none` (`cache='none'`) voor de gegevensintegriteit na een crash.

De scripts `start_prim` en `stop_prim` zijn generiek voor elke KVM-VM. U hoeft geen scripts te schrijven. Als u een specifieke volgorde nodig hebt, kunt u ze aanpassen via de webconsole.

### De applicaties in de VM beschermen {#kvm-applications-in-the-vm}

Met hoge beschikbaarheid op VM-niveau herstart SafeKit de hele VM: het besturingssysteem, de applicaties en hun gegevens. U hoeft de applicaties niet te kennen.

De VM-checker detecteert dat de VM gestopt of gecrasht is. Hij ziet geen applicatie die uitvalt in een draaiende VM. Om dat te detecteren:

  * **TCP-checker:** voeg een TCP-checker toe op het IP-adres van de VM en de poort van de applicatie.
  * **Aangepaste checker:** voeg een script toe dat de applicatie test, bijvoorbeeld met een SQL-query of een HTTP-verzoek.

Wanneer een checker een storing detecteert, herstart SafeKit de VM op dezelfde server of voert het een failover van de VM uit naar de andere server.

## Wat er gebeurt tijdens een KVM-failover {#safekit-kvm-ha-how-it-works}

  1. **Normale werking:** de VM draait op de primaire server. SafeKit repliceert elke schrijfbewerking in haar virtuele schijven in realtime naar de secundaire server.
  2. **Storing:** als de primaire server stopt, detecteert de secundaire server dit (standaard na 30 seconden). Als de VM stopt of crasht, herstart SafeKit haar eerst op dezelfde server.
  3. **Failover:** de secundaire server start de VM met `virsh start`, vanaf zijn actuele kopie van de virtuele schijven.
  4. **Herstel:** het gastbesturingssysteem start op zoals na een stroomstoring. De bestandssystemen en de databases in de VM voeren hun normale crashherstel uit. Omdat elke schrijfbewerking synchroon is gerepliceerd, gaan er geen gecommitte gegevens verloren.
  5. **Failback:** wanneer de eerste server terug is, hersynchroniseert SafeKit op de achtergrond alleen de gewijzigde gegevens. De VM blijft in die tijd draaien.

De failovertijd is de detectietijd plus de opstarttijd van de VM.

Via de webconsole kunt u een VM ook naar de andere server verplaatsen voor gepland onderhoud. SafeKit sluit de VM netjes af en start haar op de andere server. Dit is geen livemigratie: de VM start opnieuw op.

## Native hoge beschikbaarheid voor KVM en SafeKit {#safekit-kvm-ha-comparison}

Linux heeft verschillende stacks voor hoge beschikbaarheid van KVM. Ze zijn de juiste keuze voor grote clusters, met veel hosts en livemigratie. **SafeKit** is eenvoudiger als u een KVM-cluster met 2 servers wilt zonder gedeelde opslag, zonder gedistribueerde opslag en zonder quorumapparaat.

Oplossing | Automatische failover | Minimale infrastructuur | Opmerkingen  
---|---|---|---  
Pacemaker + DRBD | Ja | 2 servers + fencing (STONITH), vaak een quorumapparaat | Meerdere componenten om te configureren: Corosync, Pacemaker, DRBD, libvirt-resource  
Proxmox VE HA + Ceph | Ja | 3 servers | Gedistribueerde opslag (Ceph)  
Proxmox VE HA + ZFS-replicatie | Ja | 3 servers (of 2 + een externe QDevice) | Asynchrone replicatie, met een interval van minstens één minuut: gegevens die na de laatste replicatie zijn geschreven, kunnen verloren gaan  
SafeKit | Ja | 2 servers | Synchrone bestandsreplicatie en VM-failover in één product; geen quorumapparaat

{{%  insert-safekit-comparison-vm-ha-nl  %}}

## Wanneer SafeKit niet de juiste keuze is voor KVM {#safekit-ha-limitations}

  * **U hebt meer dan twee hosts of livemigratie tussen veel hosts nodig:** gebruik een KVM-cluster met gedeelde of gedistribueerde opslag, zoals Proxmox VE met Ceph.
  * **De applicatie kan geen herstart van de VM verdragen:** een SafeKit-failover herstart de VM. Voor een kortere failover beschermt u de applicatie zelf met een module op applicatieniveau, bijvoorbeeld de module [PostgreSQL](/nl/solutions/postgresql-high-availability-synchronous-replication-failover/) of [MySQL](/nl/solutions/mysql-high-availability-synchronous-replication-failover/).
  * **De virtuele schijven zijn geen bestanden:** SafeKit repliceert mappen met bestanden. VM-schijven op logische LVM-volumes, Ceph RBD of iSCSI-LUN's moeten eerst naar imagebestanden worden geconverteerd.
  * **De twee locaties liggen ver uit elkaar:** synchrone replicatie vereist een lage latentie, doorgaans een round-trip time van minder dan 5 ms. Gebruik bij een hoge latentie asynchrone replicatie.
  * **De VM's zijn zeer groot:** na een storing duurt de hersynchronisatie ongeveer 3 uur per TB op een netwerk van 1 Gb/s en ongeveer 1 uur per TB op 10 Gb/s.

Bekijk alle beperkingen in de [snelle installatiehandleiding voor KVM](/nl/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## Veelgestelde vragen over hoge beschikbaarheid voor KVM {#kvm-ha-faq}

### Heb ik gedeelde opslag, Ceph of DRBD nodig? {#kvm-no-shared-storage}

Nee. SafeKit repliceert de VM-bestanden tussen de lokale schijven van de twee servers. Er is geen SAN, geen gedistribueerde opslag en geen aparte replicatielaag om te beheren.

### Kunnen beide servers tegelijk VM's draaien? {#kvm-active-active}

Ja. Implementeer één module kvm.safe per VM en kies de primaire server ervan. Bijvoorbeeld: VM 1 draait op server 1 en VM 2 op server 2. Elke VM wordt naar de andere server gerepliceerd en schakelt onafhankelijk over.

### Behoudt de VM haar IP-adres na een failover? {#kvm-ip-address}

Ja. De VM start opnieuw op de andere server met hetzelfde IP-adres. Beide servers moeten zich in hetzelfde LAN of VLAN bevinden.

### Welke gastbesturingssystemen worden ondersteund? {#kvm-guest-os}

SafeKit is niet afhankelijk van het gastbesturingssysteem. Het repliceert de virtuele schijven en start de VM met libvirt, zodat Linux- en Windows-VM's op dezelfde manier worden beschermd.

### Kan ik de applicatie in de VM beschermen? {#kvm-application-protection}

Ja. Zie [De applicaties in de VM beschermen](#kvm-applications-in-the-vm).

## Gerelateerde pagina's {#related-pages}

  * [Snelle installatiehandleiding: KVM (kvm.safe)](/nl/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Hoge beschikbaarheid voor Hyper-V](/nl/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [Architectuur van het mirror-cluster: realtime replicatie en failover](/nl/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Hoge beschikbaarheid op VM-niveau of op applicatieniveau: welke kiezen?](/nl/best-practises/vm-ha-vs-application-ha/)
  * [Hoge beschikbaarheid voor SQL Server](/nl/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor Oracle](/nl/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Hoge beschikbaarheid voor PostgreSQL](/nl/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Alle SafeKit-oplossingen voor hoge beschikbaarheid](/nl/solutions/)

{{%  insert-safekit-4-buttons-nl  %}}