---
title: "Cluster de failover Linux KVM sem disco partilhado"
canonical: "https://safekit.eviden.com/pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "Alta disponibilidade de KVM com SafeKit: replicação síncrona e failover automático de máquinas virtuais Linux KVM em 2 servidores, sem SAN, Ceph ou DRBD."
category: "solutions"
lang: "pt-pt"
topics: "O que o SafeKit protege numa implementação do KVM, Como funciona o módulo kvm.safe, O que acontece durante um failover do KVM, Alta disponibilidade nativa do KVM e SafeKit, Comparação das soluções de HA de VM do mercado, Quando o SafeKit não é a escolha certa para o KVM, Perguntas frequentes sobre alta disponibilidade do KVM, Páginas relacionadas"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois anfitriões de hipervisor e reiniciadas no segundo após uma falha"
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

# Cluster de failover Linux KVM sem disco partilhado {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade de KVM sem SAN: o SafeKit replica máquinas virtuais Linux em tempo real entre dois servidores e reinicia-as automaticamente em caso de falha.

</div>

![Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois anfitriões de hipervisor e reiniciadas no segundo após uma falha](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Cluster de alta disponibilidade KVM do SafeKit: replicação de VM em tempo real e failover automático](/images/pt-pt/safekit-kvm-repli-720-720.svg "w:512")

## O que o SafeKit protege numa implementação do KVM {#safekit-kvm-ha-cluster}

O KVM e o libvirt são instalados nos dois servidores Linux. O SafeKit replica a pasta de cada máquina virtual (VM), que contém:

  * os **discos virtuais** da VM (ficheiros de imagem `.qcow2` ou raw),
  * opcionalmente, os **metadados dos snapshots** libvirt da VM (`/var/lib/libvirt/qemu/snapshot/<VM>`).

A definição da VM (o ficheiro XML do libvirt) não é replicada. Define a VM nos dois servidores com `virsh define`, a partir do mesmo ficheiro XML. Quando alterar a configuração da VM num servidor, aplique-a novamente no outro servidor.

A replicação é síncrona e ao nível do byte. Uma escrita no disco virtual só é confirmada quando está nos dois servidores, pelo que nenhum dado escrito pela VM é perdido (RPO = 0).

A VM mantém o seu próprio endereço IP. Após um failover, reinicia no outro servidor com o mesmo endereço IP: não configura nenhum endereço IP virtual. Os dois servidores têm de estar na mesma LAN ou VLAN.

Cada VM é executada no seu próprio módulo SafeKit (até 32 VMs). Escolhe o servidor primário de cada VM, pelo que os dois servidores podem executar VMs (ativo-ativo).

<a class="btn-quick-install" href="/pt-pt/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ Guia de instalação rápida: KVM (kvm.safe) ></a>

## Como funciona o módulo kvm.safe {#kvm-safe-module}

O módulo **kvm.safe** é uma configuração do SafeKit pronta a utilizar com o KVM em Linux. Basta definir dois valores na consola web do SafeKit, `VM_PATH` e `VM_NAME`:

| Definição | Valor no kvm.safe |
|---|---|
| `VM_PATH` | `/var/lib/libvirt/images` por predefinição: a raiz das pastas replicadas. |
| `VM_NAME` | `vm1` por predefinição: o nome libvirt da VM. O SafeKit replica a pasta `VM_PATH/VM_NAME`. |
| Arranque | `start_prim` executa `virsh start` e verifica se a VM atinge o estado `running`. Caso contrário, o SafeKit regista o erro e para o módulo. |
| Paragem | `stop_prim` executa `virsh shutdown`: o sistema operativo convidado encerra corretamente. Uma paragem forçada executa `virsh destroy --graceful`. |
| Checker da VM | Um checker personalizado (`vmcheck`) lê o estado da VM com `virsh domstate` a cada 5 segundos. Se a VM não estiver em execução, o SafeKit reinicia-a no mesmo servidor. Após 3 reinícios em 24 horas, a VM faz failover para o outro servidor. Com a ação `stopstart`, faz failover de imediato. |
| Início no arranque | Desative o início automático libvirt da VM nos dois servidores (`virsh autostart <VM> --disable`): é o SafeKit que inicia a VM. |
| Snapshots | Para replicar os snapshots libvirt da VM, ative a segunda pasta replicada do módulo (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

Antes de configurar o módulo, coloque cada VM na sua própria pasta: por exemplo, mova `vm1.qcow2` para `/var/lib/libvirt/images/vm1/` e altere o caminho do disco com `virsh edit`. Defina a cache do disco como `none` (`cache='none'`) para garantir a integridade dos dados após uma falha.

Os scripts `start_prim` e `stop_prim` são genéricos para qualquer VM KVM. Não precisa de escrever scripts. Se precisar de uma sequência específica, pode personalizá-los a partir da consola web.

### Proteger as aplicações executadas na VM {#kvm-applications-in-the-vm}

Com a alta disponibilidade ao nível da VM, o SafeKit reinicia toda a VM: o sistema operativo, as aplicações e os respetivos dados. Não precisa de conhecer as aplicações.

O checker da VM deteta que a VM está parada ou sofreu uma falha. Não vê uma aplicação que falhe dentro de uma VM em execução. Para a detetar:

  * **Checker TCP:** adicione um checker TCP no endereço IP da VM e na porta da aplicação.
  * **Checker personalizado:** adicione um script que teste a aplicação, por exemplo com uma consulta SQL ou um pedido HTTP.

Quando um checker deteta uma falha, o SafeKit reinicia a VM no mesmo servidor ou faz o failover da mesma para o outro servidor.

## O que acontece durante um failover do KVM {#safekit-kvm-ha-how-it-works}

  1. **Funcionamento normal:** a VM é executada no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada escrita nos respetivos discos virtuais.
  2. **Falha:** se o servidor primário parar, o servidor secundário deteta a falha (30 segundos por predefinição). Se a VM parar ou falhar, o SafeKit começa por reiniciá-la no mesmo servidor.
  3. **Failover:** o servidor secundário inicia a VM com `virsh start`, a partir da sua cópia atualizada dos discos virtuais.
  4. **Recuperação:** o sistema operativo convidado arranca como após uma falha de energia. Os sistemas de ficheiros e as bases de dados da VM efetuam a sua recuperação normal após falha (crash recovery). Como cada escrita foi replicada de forma síncrona, nenhum dado confirmado é perdido.
  5. **Failback:** quando o primeiro servidor regressa, o SafeKit ressincroniza em segundo plano apenas os dados modificados. A VM continua em execução durante esse período.

O tempo de failover é o tempo de deteção mais o tempo de arranque da VM.

Com a consola web, também pode mover uma VM para o outro servidor para uma manutenção planeada. O SafeKit encerra a VM corretamente e inicia-a no outro servidor. Não se trata de uma migração em direto (live migration): a VM é reiniciada.

## Alta disponibilidade nativa do KVM e SafeKit {#safekit-kvm-ha-comparison}

O Linux dispõe de várias pilhas de alta disponibilidade para o KVM. São a escolha certa para clusters grandes, com muitos anfitriões e migração em direto. O **SafeKit** é mais simples quando pretende um cluster KVM de 2 servidores sem armazenamento partilhado, sem armazenamento distribuído e sem dispositivo de quórum.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Pacemaker + DRBD | Sim | 2 servidores + fencing (STONITH), muitas vezes um dispositivo de quórum | Vários componentes a configurar: Corosync, Pacemaker, DRBD, recurso libvirt  
Proxmox VE HA + Ceph | Sim | 3 servidores | Armazenamento distribuído (Ceph)  
Proxmox VE HA + replicação ZFS | Sim | 3 servidores (ou 2 + um QDevice externo) | Replicação assíncrona, a cada minuto ou mais: os dados escritos desde a última replicação podem perder-se  
SafeKit | Sim | 2 servidores | Replicação síncrona de ficheiros e failover de VM num único produto; sem dispositivo de quórum

{{%  insert-safekit-comparison-vm-ha-pt-pt  %}}

## Quando o SafeKit não é a escolha certa para o KVM {#safekit-ha-limitations}

  * **Precisa de mais de dois anfitriões ou de migração em direto entre muitos anfitriões:** utilize um cluster KVM com armazenamento partilhado ou distribuído, como o Proxmox VE com Ceph.
  * **A aplicação não pode aceitar um reinício da VM:** um failover do SafeKit reinicia a VM. Para um failover mais curto, proteja a própria aplicação com um módulo ao nível da aplicação, por exemplo o módulo [PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/) ou [MySQL](/pt-pt/solutions/mysql-high-availability-synchronous-replication-failover/).
  * **Os discos virtuais não são ficheiros:** o SafeKit replica pastas de ficheiros. Os discos de VM armazenados em volumes lógicos LVM, Ceph RBD ou LUNs iSCSI têm de ser primeiro convertidos em ficheiros de imagem.
  * **Os dois sites estão muito afastados:** a replicação síncrona exige uma latência baixa, normalmente um tempo de ida e volta inferior a 5 ms. Com uma latência elevada, utilize uma replicação assíncrona.
  * **As VMs são muito grandes:** após uma falha, a ressincronização demora cerca de 3 horas por TB numa rede de 1 Gb/s e cerca de 1 hora por TB a 10 Gb/s.

Consulte todos os limites no [guia de instalação rápida do KVM](/pt-pt/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do KVM {#kvm-ha-faq}

### Preciso de armazenamento partilhado, Ceph ou DRBD? {#kvm-no-shared-storage}

Não. O SafeKit replica os ficheiros da VM entre os discos locais dos dois servidores. Não há SAN, armazenamento distribuído nem camada de replicação separada para gerir.

### Os dois servidores podem executar VMs ao mesmo tempo? {#kvm-active-active}

Sim. Implemente um módulo kvm.safe para cada VM e escolha o respetivo servidor primário. Por exemplo, a VM 1 é executada no servidor 1 e a VM 2 no servidor 2. Cada VM é replicada para o outro servidor e faz failover de forma independente.

### A VM mantém o seu endereço IP após um failover? {#kvm-ip-address}

Sim. A VM reinicia no outro servidor com o mesmo endereço IP. Os dois servidores têm de estar na mesma LAN ou VLAN.

### Que sistemas operativos convidados são suportados? {#kvm-guest-os}

O SafeKit não depende do sistema operativo convidado. Replica os discos virtuais e inicia a VM com o libvirt, pelo que as VMs Linux e Windows são protegidas da mesma forma.

### Posso proteger a aplicação dentro da VM? {#kvm-application-protection}

Sim. Consulte [Proteger as aplicações executadas na VM](#kvm-applications-in-the-vm).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: KVM (kvm.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Alta disponibilidade do Hyper-V](/pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade ao nível da VM ou ao nível da aplicação: qual escolher?](/pt-pt/best-practises/vm-ha-vs-application-ha/)
  * [Alta disponibilidade do SQL Server](/pt-pt/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-pt/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-pt/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-pt/solutions/)

{{%  insert-safekit-4-buttons-pt-pt  %}}