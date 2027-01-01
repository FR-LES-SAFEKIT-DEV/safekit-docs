---
title: "Cluster de failover Hyper-V sem disco compartilhado"
canonical: "https://safekit.eviden.com/pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/"
description: "Alta disponibilidade do Hyper-V com SafeKit: replicação síncrona e failover automático de máquinas virtuais em 2 servidores, sem SAN, testemunha ou Active Directory."
category: "solutions"
lang: "pt-br"
topics: "O que o SafeKit protege em uma implantação do Hyper-V, Como funciona o módulo hyperv.safe, O que acontece durante um failover do Hyper-V, Alta disponibilidade nativa do Hyper-V e SafeKit, Comparação das soluções de HA de VM do mercado, Quando o SafeKit não é a escolha certa para o Hyper-V, Perguntas frequentes sobre alta disponibilidade do Hyper-V, Páginas relacionadas"
hashpart: "safekit-hyperv-ha-cluster, hyperv-safe-module, safekit-hyperv-ha-how-it-works, safekit-hyperv-ha-comparison, vm-ha-solutions-without-a-san, safekit-ha-limitations, hyperv-ha-faq, related-pages"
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
schemaApplications: ["Hyper-V"]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}, {"name": "Hyper-V Replica", "maker": "Microsoft"}]
---

# Cluster de failover Hyper-V sem disco compartilhado {#hyper-v-failover-cluster-without-shared-storage}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade do Hyper-V sem SAN: o SafeKit replica máquinas virtuais em tempo real entre dois servidores e as reinicia automaticamente em caso de falha.

</div>

![Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois hosts de hipervisor e reiniciadas no segundo host após uma falha](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Cluster HA SafeKit para Hyper-V: replicação de VMs em tempo real e failover automático](/images/pt-br/safekit-vm-repli-720-720.svg "w:512")

## O que o SafeKit protege em uma implantação do Hyper-V {#safekit-hyperv-ha-cluster}

A função Hyper-V está instalada nos dois servidores Windows. O SafeKit replica a pasta de cada máquina virtual (VM). Essa pasta deve conter **todos os arquivos da VM**:

  * a **configuração da VM** (`.vmcx`, `.vmrs`),
  * os **discos rígidos virtuais** (`.vhdx`),
  * os **pontos de verificação de produção** da VM.

A VM é criada em apenas um servidor. No outro servidor, você cria apenas a pasta vazia dela. No failover, o SafeKit registra a VM no Hyper-V do outro servidor a partir da configuração replicada e, em seguida, a inicia.

A replicação é síncrona e em nível de byte, com as permissões NTFS dos arquivos. Uma gravação no disco virtual só é confirmada quando está nos dois servidores, portanto nenhum dado gravado pela VM é perdido (RPO = 0).

A VM mantém seu próprio endereço IP. Após um failover, ela reinicia no outro servidor com o mesmo endereço IP: você não configura um endereço IP virtual. Os dois servidores devem estar na mesma LAN ou VLAN, com os mesmos nomes de switches virtuais.

Cada VM é executada em seu próprio módulo SafeKit (até 32 VMs). Você escolhe o servidor primário de cada VM, assim os dois servidores podem executar VMs (ativo-ativo).

<a class="btn-quick-install" href="/pt-br/quick-install/safekit-quick-installation-guide-with-hyper-v/">⚡ Guia de instalação rápida: Hyper-V (hyperv.safe) ></a>

## Como funciona o módulo hyperv.safe {#hyperv-safe-module}

O módulo **hyperv.safe** é uma configuração do SafeKit pronta para uso com o Hyper-V no Windows. Você define alguns valores no console web do SafeKit:

| Configuração | Valor no hyperv.safe |
|---|---|
| `VM_PATH` | A raiz das pastas replicadas, por exemplo `D:\Repli-Hyper-V`. |
| `VM_NAME` | O nome da VM no Hyper-V, por exemplo `VM1`. O SafeKit replica a pasta `VM_PATH\VM_NAME`. |
| `NORMAL_STOP` e `FORCE_STOP` | `stop` por padrão: o sistema operacional convidado é desligado. `save` salva o estado da VM e `off` a desliga. |
| Inicialização | `start_prim` inicia o serviço de gerenciamento do Hyper-V, registra a VM se ela ainda não for conhecida neste servidor e a inicia. Se uma inicialização normal falhar, o script exclui o estado salvo e inicia a VM novamente. |
| Inicialização automática no boot | O SafeKit define a **Automatic Start Action** da VM como **Nothing**: é o SafeKit que inicia a VM, não o host Hyper-V. |
| Checker da VM | Um checker personalizado (`vmcheck.ps1`) usa o **Hyper-V Heartbeat Service** da VM. Se a VM parar de responder (travada, em pane ou parada), o SafeKit a reinicia no mesmo servidor. Após 3 reinicializações em 24 horas, o SafeKit faz o failover da VM para o outro servidor. Com a ação `stopstart`, o failover é imediato. O checker aguarda 50 segundos pela inicialização da VM (`-InitialGrace 10`, em etapas de 5 segundos). |
| VM existente | Se os arquivos de uma VM estiverem em várias pastas, exporte a VM para uma única pasta e importe-a novamente. O script `preparevm.ps1` do módulo faz isso para você. |

A pasta replicada deve estar em um volume **NTFS**: o ReFS não é suportado. Use apenas **pontos de verificação de produção**: os pontos de verificação padrão não são suportados.

Os scripts do módulo são genéricos para qualquer VM Hyper-V. Você não precisa escrever scripts. Se precisar de uma sequência específica, você pode personalizá-los pelo console web.

### Proteger as aplicações executadas na VM {#hyperv-applications-in-the-vm}

Com a alta disponibilidade no nível da VM, o SafeKit reinicia a VM inteira: o sistema operacional, as aplicações e seus dados. Você não precisa conhecer as aplicações.

O checker da VM detecta que a VM está parada, sofreu uma pane ou está travada. Ele não vê uma aplicação que falha dentro de uma VM em execução. Para detectá-la:

  * **Checker TCP:** adicione um checker TCP no endereço IP da VM e na porta da aplicação.
  * **Checker personalizado:** adicione um script que testa a aplicação, por exemplo com uma consulta SQL ou uma requisição HTTP.

Quando um checker detecta uma falha, o SafeKit reinicia a VM no mesmo servidor ou faz o failover dela para o outro servidor.

## O que acontece durante um failover do Hyper-V {#safekit-hyperv-ha-how-it-works}

  1. **Operação normal:** a VM é executada no servidor primário. O SafeKit replica em tempo real para o servidor secundário cada gravação nos arquivos da VM.
  2. **Falha:** se o servidor primário parar, o servidor secundário detecta a falha (30 segundos por padrão). Se a VM parar de responder ao heartbeat do Hyper-V, o SafeKit primeiro a reinicia no mesmo servidor.
  3. **Failover:** o servidor secundário registra a VM no Hyper-V, se necessário, e a inicia a partir da sua cópia atualizada dos arquivos da VM.
  4. **Recuperação:** o sistema operacional convidado inicializa como após uma queda de energia. Os sistemas de arquivos e os bancos de dados na VM executam sua recuperação normal após falha (crash recovery). Como todas as gravações foram replicadas de forma síncrona, nenhum dado com commit é perdido.
  5. **Failback:** quando o primeiro servidor volta, o SafeKit ressincroniza em segundo plano apenas os dados modificados. A VM continua em execução durante esse tempo.

O tempo de failover é o tempo de detecção mais o tempo de inicialização da VM.

Pelo console web, você também pode mover uma VM para o outro servidor para uma manutenção planejada. O SafeKit desliga a VM de forma limpa e a inicia no outro servidor. Não é uma migração ao vivo: a VM é reiniciada.

## Alta disponibilidade nativa do Hyper-V e SafeKit {#safekit-hyperv-ha-comparison}

O Windows Server oferece opções nativas de alta disponibilidade para o Hyper-V. Elas são a escolha certa para clusters grandes, com muitos hosts e migração ao vivo. O **SafeKit** é mais simples quando você quer um cluster Hyper-V de 2 servidores sem armazenamento compartilhado, sem testemunha de quórum e sem Active Directory.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Hyper-V + Windows Server Failover Clustering em uma SAN | Sim | 2 servidores + armazenamento compartilhado + testemunha de quórum | Active Directory geralmente necessário (clusters de grupo de trabalho suportados para Hyper-V desde o Windows Server 2025)  
Hyper-V + Storage Spaces Direct | Sim | 2 servidores + testemunha de quórum | Edição Windows Server Datacenter  
Hyper-V Replica | Não: failover manual | 2 servidores | Replicação assíncrona, a cada 30 segundos, 5 ou 15 minutos: dados recentes podem ser perdidos  
SafeKit | Sim | 2 servidores | Replicação síncrona de arquivos e failover de VMs em um único produto; sem testemunha, sem Active Directory; Hyper-V no Windows Server ou no Windows 11

{{%  insert-safekit-comparison-vm-ha-pt-br  %}}

## Quando o SafeKit não é a escolha certa para o Hyper-V {#safekit-ha-limitations}

  * **Você precisa de mais de dois hosts ou de migração ao vivo entre muitos hosts:** use o Windows Server Failover Clustering com armazenamento compartilhado ou Storage Spaces Direct.
  * **A aplicação não tolera uma reinicialização da VM:** um failover do SafeKit reinicia a VM. Para um failover mais curto, proteja a própria aplicação com um módulo no nível da aplicação, por exemplo o módulo [SQL Server](/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/).
  * **Os arquivos da VM estão em ReFS ou usam pontos de verificação padrão:** mova-os para um volume NTFS e use pontos de verificação de produção.
  * **Os dois sites estão distantes:** a replicação síncrona exige baixa latência, normalmente um tempo de ida e volta inferior a 5 ms. Com latência alta, use replicação assíncrona, como o Hyper-V Replica.
  * **As VMs são muito grandes:** após uma falha, a ressincronização leva cerca de 3 horas por TB em uma rede de 1 Gb/s e cerca de 1 hora por TB em 10 Gb/s.

Veja todos os limites no [guia de instalação rápida do Hyper-V](/pt-br/quick-install/safekit-quick-installation-guide-with-hyper-v/#safekit-ha-limitations).

## Perguntas frequentes sobre alta disponibilidade do Hyper-V {#hyperv-ha-faq}

### Preciso do Active Directory, de uma SAN ou de uma testemunha de quórum? {#hyperv-no-ad-san-witness}

Não. O SafeKit não usa o Windows Server Failover Clustering. Os dois servidores podem estar em um grupo de trabalho, apenas com discos locais. Um checker split-brain substitui a testemunha de quórum.

### Os dois servidores podem executar VMs ao mesmo tempo? {#hyperv-active-active}

Sim. Implante um módulo hyperv.safe para cada VM e escolha o servidor primário dela. Por exemplo, a VM 1 é executada no servidor 1 e a VM 2 no servidor 2. Cada VM é replicada para o outro servidor e faz failover de forma independente.

### A VM mantém seu endereço IP após um failover? {#hyperv-ip-address}

Sim. A VM reinicia no outro servidor com o mesmo endereço IP. Os dois servidores devem estar na mesma LAN ou VLAN, e os switches virtuais usados pela VM devem ter os mesmos nomes nos dois servidores.

### O que o checker da VM monitora? {#hyperv-heartbeat-checker}

Ele usa o Hyper-V Heartbeat Service, um serviço de integração executado na VM. Se a VM não responder ao heartbeat, o SafeKit a reinicia. Para manutenção, suspenda o checker antes de parar a VM ou de restaurar um ponto de verificação.

### Quais sistemas operacionais convidados são suportados? {#hyperv-guest-os}

O SafeKit não depende do sistema operacional convidado. Ele replica os arquivos da VM e inicia a VM com o Hyper-V, portanto as VMs Windows e Linux são protegidas da mesma forma. O checker da VM usa o Hyper-V Heartbeat Service: mantenha os serviços de integração do Hyper-V ativados na VM. Eles estão integrados ao Windows e aos kernels Linux recentes.

### Posso proteger a aplicação dentro da VM? {#hyperv-application-protection}

Sim. Veja [Proteger as aplicações executadas na VM](#hyperv-applications-in-the-vm).

## Páginas relacionadas {#related-pages}

  * [Guia de instalação rápida: Hyper-V (hyperv.safe)](/pt-br/quick-install/safekit-quick-installation-guide-with-hyper-v/)
  * [Alta disponibilidade do KVM](/pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/)
  * [Arquitetura de cluster mirror: replicação em tempo real e failover](/pt-br/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
  * [Alta disponibilidade no nível da VM ou no nível da aplicação: qual escolher?](/pt-br/best-practises/vm-ha-vs-application-ha/)
  * [Alta disponibilidade do SQL Server](/pt-br/solutions/sql-server-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do Oracle](/pt-br/solutions/oracle-high-availability-synchronous-replication-failover/)
  * [Alta disponibilidade do PostgreSQL](/pt-br/solutions/postgresql-high-availability-synchronous-replication-failover/)
  * [Todas as soluções de alta disponibilidade do SafeKit](/pt-br/solutions/)

Microsoft, Windows Server e Hyper-V são marcas do grupo de empresas Microsoft.

{{%  insert-safekit-4-buttons-pt-br  %}}