---
title: "Cluster de failover Linux KVM sem disco compartilhado"
canonical: "https://safekit.eviden.com/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/"
description: "Alta disponibilidade do KVM com SafeKit: replicação síncrona e failover automático de máquinas virtuais Linux KVM em 2 servidores, sem SAN, Ceph ou DRBD."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege em uma implantação do KVM, Como funciona o módulo kvm.safe, O que acontece durante um failover do KVM, Alta disponibilidade nativa do KVM e SafeKit, Comparação das soluções de HA de VM do mercado, Quando o SafeKit não é a escolha certa para o KVM, Perguntas frequentes sobre alta disponibilidade do KVM, Páginas relacionadas"
hashpart: "safekit-kvm-ha-cluster, kvm-safe-module, safekit-kvm-ha-how-it-works, safekit-kvm-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, kvm-ha-faq, related-pages"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois hosts de hipervisor e reiniciadas no segundo host após uma falha"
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

# Cluster de failover Linux KVM sem disco compartilhado {#linux-kvm-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade do KVM sem SAN: o SafeKit replica máquinas virtuais Linux em tempo real entre dois servidores e as reinicia automaticamente em caso de falha.

</div>

![Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois hosts de hipervisor e reiniciadas no segundo host após uma falha](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Cluster HA SafeKit para KVM: replicação de VMs em tempo real e failover automático](/images/pt-br/safekit-kvm-repli-720-720.svg "w:512")

## O que o SafeKit protege em uma implantação do KVM {#safekit-kvm-ha-cluster}

O KVM e o libvirt estão instalados nos dois servidores Linux. O SafeKit replica a pasta de cada máquina virtual (VM), que contém:

  * os **discos virtuais** da VM (arquivos de imagem `.qcow2` ou raw),
  * opcionalmente, os **metadados de snapshots** do libvirt da VM (`/var/lib/libvirt/qemu/snapshot/<VM>`).

A definição da VM (o arquivo XML do libvirt) não é replicada. Você define a VM nos dois servidores com `virsh define`, a partir do mesmo arquivo XML. Quando alterar a configuração da VM em um servidor, aplique-a novamente no outro servidor.

A replicação é síncrona e em nível de byte. Uma gravação no disco virtual só é confirmada quando está nos dois servidores, portanto nenhum dado gravado pela VM é perdido (RPO = 0).

A VM mantém seu próprio endereço IP. Após um failover, ela reinicia no outro servidor com o mesmo endereço IP: você não configura um endereço IP virtual. Os dois servidores devem estar na mesma LAN ou VLAN.

Cada VM é executada em seu próprio módulo SafeKit (até 32 VMs). Você escolhe o servidor primário de cada VM, assim os dois servidores podem executar VMs (ativo-ativo).

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-kvm/">⚡ Guia de instalação rápida: KVM (kvm.safe) ></a>

## Como funciona o módulo kvm.safe {#kvm-safe-module}

O módulo **kvm.safe** é uma configuração do SafeKit pronta para uso com o KVM no Linux. Você define dois valores no console web do SafeKit, `VM_PATH` e `VM_NAME`:

| Configuração | Valor no kvm.safe |
|---|---|
| `VM_PATH` | `/var/lib/libvirt/images` por padrão: a raiz das pastas replicadas. |
| `VM_NAME` | `vm1` por padrão: o nome da VM no libvirt. O SafeKit replica a pasta `VM_PATH/VM_NAME`. |
| Inicialização | `start_prim` executa `virsh start` e verifica se a VM atinge o estado `running`. Caso contrário, o SafeKit registra o erro no log e para o módulo. |
| Parada | `stop_prim` executa `virsh shutdown`: o sistema operacional convidado é desligado de forma limpa. Uma parada forçada executa `virsh destroy --graceful`. |
| Checker da VM | Um checker personalizado (`vmcheck`) lê o estado da VM com `virsh domstate` a cada 5 segundos. Se a VM não estiver em execução, o SafeKit a reinicia no mesmo servidor. Após 3 reinicializações em 24 horas, o SafeKit faz o failover da VM para o outro servidor. Com a ação `stopstart`, o failover é imediato. |
| Inicialização automática no boot | Desative a inicialização automática da VM pelo libvirt nos dois servidores (`virsh autostart <VM> --disable`): é o SafeKit que inicia a VM. |
| Snapshots | Para replicar os snapshots do libvirt da VM, ative a segunda pasta replicada do módulo (`/var/lib/libvirt/qemu/snapshot/VM_NAME`). |

Antes de configurar o módulo, coloque cada VM em sua própria pasta: por exemplo, mova `vm1.qcow2` para `/var/lib/libvirt/images/vm1/` e altere o caminho do disco com `virsh edit`. Defina o cache do disco como `none` (`cache='none'`) para garantir a integridade dos dados após uma pane.

Os scripts `start_prim` e `stop_prim` são genéricos para qualquer VM KVM. Você não precisa escrever scripts. Se precisar de uma sequência específica, você pode personalizá-los pelo console web.

### Proteger as aplicações executadas na VM {#kvm-applications-in-the-vm}

Com a alta disponibilidade no nível da VM, o SafeKit reinicia a VM inteira: o sistema operacional, as aplicações e seus dados. Você não precisa conhecer as aplicações.

O checker da VM detecta que a VM parou ou sofreu uma pane. Ele não vê uma aplicação que falha dentro de uma VM em execução. Para detectá-la:

  * **Checker TCP:** adicione um checker TCP no endereço IP da VM e na porta da aplicação.
  * **Checker personalizado:** adicione um script que testa a aplicação, por exemplo com uma consulta SQL ou uma requisição HTTP.

Quando um checker detecta uma falha, o SafeKit reinicia a VM no mesmo servidor ou faz o failover dela para o outro servidor.

## O que acontece durante um failover do KVM {#safekit-kvm-ha-how-it-works}

  1. **Operação normal:** a VM é executada no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada gravação nos discos virtuais da VM.
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se a VM parar ou sofrer uma pane, o SafeKit primeiro a reinicia no mesmo servidor.
  3. **Failover:** o servidor secundário inicia a VM com `virsh start`, a partir da sua cópia atualizada dos discos virtuais.
  4. **Recuperação:** o sistema operacional convidado inicializa como após uma queda de energia. Os sistemas de arquivos e os bancos de dados na VM executam sua recuperação normal após falha (crash recovery). Como todas as gravações foram replicadas de forma síncrona, nenhum dado com commit é perdido.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. A VM continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização da VM.

Pelo console web, você também pode mover uma VM para o outro servidor para uma manutenção planejada. O SafeKit desliga a VM de forma limpa e a inicia no outro servidor. Não é uma migração ao vivo: a VM é reiniciada.

## Alta disponibilidade nativa do KVM e SafeKit {#safekit-kvm-ha-comparison}

O Linux oferece várias pilhas de alta disponibilidade para o KVM. Elas são a escolha certa para clusters grandes, com muitos hosts e migração ao vivo. O **SafeKit** é mais simples quando você quer um cluster KVM de 2 servidores sem armazenamento compartilhado, sem armazenamento distribuído e sem dispositivo de quórum.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Pacemaker + DRBD | Sim | 2 servidores + fencing (STONITH), muitas vezes um dispositivo de quórum | Vários componentes a configurar: Corosync, Pacemaker, DRBD, recurso libvirt  
Proxmox VE HA + Ceph | Sim | 3 servidores | Armazenamento distribuído (Ceph)  
Proxmox VE HA + replicação ZFS | Sim | 3 servidores (ou 2 + um QDevice externo) | Replicação assíncrona, com intervalo de um minuto ou mais: os dados gravados desde a última replicação podem ser perdidos  
SafeKit | Sim | 2 servidores | Replicação síncrona de arquivos e failover de VMs em um único produto; sem dispositivo de quórum

{{%  insert-safekit-comparison-vm-ha-pt-br  %}}

## Quando o SafeKit não é a escolha certa para o KVM {#safekit-ha-limitations}

  * **Você precisa de mais de dois hosts ou de migração ao vivo entre muitos hosts:** use um cluster KVM com armazenamento compartilhado ou distribuído, como o Proxmox VE com Ceph.
  * **A aplicação não tolera uma reinicialização da VM:** um failover do SafeKit reinicia a VM. Para um failover mais curto, proteja a própria aplicação com um módulo no nível da aplicação, por exemplo o módulo [PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/) ou [MySQL](/pt-br/solutions/mysql-high-availability-synchronous-replication-failover/).
  * **Os discos virtuais não são arquivos:** o SafeKit replica pastas de arquivos. Os discos de VM armazenados em volumes lógicos LVM, Ceph RBD ou LUNs iSCSI precisam primeiro ser convertidos em arquivos de imagem.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona.
  * **As VMs são muito grandes:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s.

Veja todos os limites no [guia de instalação rápida do KVM](/pt-br/quick-install/safekit-quick-installation-guide-with-kvm/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do KVM {#kvm-ha-faq}

### Preciso de armazenamento compartilhado, Ceph ou DRBD? {#kvm-no-shared-storage}

Não. O SafeKit replica os arquivos da VM entre os discos locais dos dois servidores. Não há SAN, armazenamento distribuído nem camada de replicação separada para gerenciar.

### Os dois servidores podem executar VMs ao mesmo tempo? {#kvm-active-active}

Sim. Implante um módulo kvm.safe para cada VM e escolha o servidor primário dela. Por exemplo, a VM 1 é executada no servidor 1 e a VM 2 no servidor 2. Cada VM é replicada para o outro servidor e faz failover de forma independente.

### A VM mantém seu endereço IP após um failover? {#kvm-ip-address}

Sim. A VM reinicia no outro servidor com o mesmo endereço IP. Os dois servidores devem estar na mesma LAN ou VLAN.

### Quais sistemas operacionais convidados são suportados? {#kvm-guest-os}

O SafeKit não depende do sistema operacional convidado. Ele replica os discos virtuais e inicia a VM com o libvirt, portanto as VMs Linux e Windows são protegidas da mesma forma.

### Posso proteger a aplicação dentro da VM? {#kvm-application-protection}

Sim. Veja [Proteger as aplicações executadas na VM](#kvm-applications-in-the-vm).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: KVM (kvm.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-kvm/)
  * [Alta disponibilidade do Hyper-V](/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade no nível da VM ou no nível da aplicação: qual escolher?](/pt-br/best-practises/vm-ha-vs-application-ha/)
  * [Alta disponibilidade do SQL Server](/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

{{%  insert-safekit-4-buttons-pt-br  %}}