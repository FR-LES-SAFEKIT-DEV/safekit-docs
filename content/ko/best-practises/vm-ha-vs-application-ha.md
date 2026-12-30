---
title: "VM HA vs. 애플리케이션 HA"
canonical: "https://safekit.eviden.com/ko/best-practises/vm-ha-vs-application-ha/"
description: "VM HA vs. 애플리케이션 HA: SafeKit을 vSphere HA, Hyper-V 클러스터, StarWind VSAN, Proxmox VE HA와 비교합니다. 공유 디스크가 필요 없습니다."
category: "best-practises"
lang: "ko"
topics: "고가용성 전략 선택: VM HA와 애플리케이션 HA 중 어떤 것을 선택해야 할까요?, VM HA 솔루션 비교, FAQ: VM HA"
hashpart: "safekit-ha-redundancy-choices, vm-ha-solutions-without-a-san, faq-vm-ha"
translation: "translate_md 2026-11-20.8 | glossaire 2026-11-20.19 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-vm-ha-vs-application-ha.jpg"
display_image: "/images/en/safekit-vm-ha-vs-application-ha.webp"
image_alt: "전체 가상 머신을 복제하는 VM 수준 고가용성과 애플리케이션 데이터를 복제하는 애플리케이션 수준 고가용성 비교"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit이 VM HA에서 vSphere HA, Hyper-V 클러스터 또는 StarWind Virtual SAN을 대체할 수 있습니까?", "answer": "**Hyper-V와 KVM에서는 두 대의 서버로 공유 스토리지 없이 대체할 수 있습니다**. SafeKit의 Hyper-V 및 KVM 모듈은 두 서버의 로컬 디스크 간에 가상 머신 파일을 동기식으로 복제하고, 장애 발생 후 다른 서버에서 가상 머신을 다시 시작합니다. 복제, 장애 조치, 스플릿 브레인 처리는 하나의 제품에 통합되어 있습니다. SafeKit의 VM HA는 VMware vSphere와 호환되지 않습니다. SAN, vSAN 또는 Storage Spaces Direct를 사용하는 하이퍼바이저 클러스터가 이미 있는 경우에는 그 기본 제공 HA가 여전히 자연스러운 선택입니다."}]
schemaMentions: [{"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "VMware vSAN", "maker": "Broadcom"}, {"name": "Microsoft Hyper-V", "maker": "Microsoft"}, {"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "StarWind Virtual SAN", "maker": "DataCore"}, {"name": "Proxmox VE", "maker": "Proxmox Server Solutions"}, {"name": "Nutanix AHV", "maker": "Nutanix"}]
---

# VM HA vs. 애플리케이션 HA {#vm-ha-vs-application-ha}

<div class="hero">

<div class="hero-copy">

VM HA와 애플리케이션 HA: SafeKit은 공유 디스크 없이 실시간 복제와 장애 조치로 두 방식을 모두 제공합니다. 비교하여 적합한 방식을 선택하세요.

</div>

![전체 가상 머신을 복제하는 VM 수준 고가용성과 애플리케이션 데이터를 복제하는 애플리케이션 수준 고가용성 비교](/images/en/safekit-vm-ha-vs-application-ha.webp)

</div>

![SafeKit VM 고가용성과 애플리케이션 고가용성 비교: 복제 데이터와 복구 범위](/images/ko/vm-ha-vs-application-ha.svg "w:728")

{{%  insert-vm-vs-app-ha-ko  %}}

## VM HA 솔루션 비교 {#vm-ha-solutions-without-a-san}

장애 발생 후 가상 머신을 다른 호스트에서 다시 시작하는 솔루션은 그 밖에도 있습니다. 대부분은 공유 스토리지 또는 호스트의 로컬 디스크를 공유 스토리지로 바꾸는 소프트웨어 계층을 사용합니다.

솔루션 | 가상 머신 저장 위치 | 호스트 간 복제 | 장애 조치
---|---|---|---
VMware vSphere HA | 공유 데이터스토어(SAN 또는 NFS) 또는 vSAN | vSAN 사용 시 동기식 | vSphere HA에 의한 VM 재시작
Hyper-V + Windows Server Failover Clustering | SAN의 Cluster Shared Volumes 또는 Storage Spaces Direct | 스트레치 클러스터의 Storage Replica(동기식 또는 비동기식) | Windows Server Failover Clustering에 의한 VM 재시작
StarWind Virtual SAN | Hyper-V, vSphere 또는 Proxmox VE에 iSCSI 또는 NVMe-oF 공유 스토리지로 제공되는 로컬 디스크 | 동기식 미러링 | 하이퍼바이저 클러스터에 의한 VM 재시작
Proxmox VE HA | 공유 스토리지, Ceph 또는 로컬 ZFS | Ceph 또는 1분 이상 간격의 ZFS 스토리지 복제 | Proxmox VE HA에 의한 VM 재시작
Nutanix AHV | 노드 로컬 디스크의 분산 스토리지 | 동기식, 데이터 사본 2개 또는 3개(RF2 또는 RF3) | AHV HA에 의한 VM 재시작
SafeKit VM HA (Hyper-V, KVM) | 두 서버의 로컬 디스크 | 동기식, 파일 수준 | SafeKit에 의한 VM 재시작

Windows Server Standard에서 Storage Replica는 최대 2TB의 단일 볼륨만 복제합니다. Proxmox VE 문서에 따르면 HA와 ZFS 스토리지 복제를 함께 사용하면 마지막 복제 이후 기록된 데이터가 손실될 수 있습니다. StarWind Virtual SAN은 2025년부터 DataCore에 속해 있습니다. 표준 Nutanix 클러스터에는 최소 3개의 노드가 필요합니다. 원격 사이트용 2노드 Nutanix 클러스터에는 클러스터 외부의 감시 VM(Witness VM)이 필요하고, 지원되는 하드웨어가 제한되며, 확장할 수 없습니다.

## FAQ: VM HA {#faq-vm-ha}

### SafeKit이 VM HA에서 vSphere HA, Hyper-V 클러스터 또는 StarWind Virtual SAN을 대체할 수 있습니까? {#can-safekit-replace-vsphere-ha-a-hyper-v-cluster-or-starwind}

**Hyper-V와 KVM에서는 두 대의 서버로 공유 스토리지 없이 대체할 수 있습니다**. SafeKit의 Hyper-V 및 KVM 모듈은 두 서버의 로컬 디스크 간에 가상 머신 파일을 동기식으로 복제하고, 장애 발생 후 다른 서버에서 가상 머신을 다시 시작합니다. 복제, 장애 조치, 스플릿 브레인 처리는 하나의 제품에 통합되어 있습니다. SafeKit의 VM HA는 VMware vSphere와 호환되지 않습니다. SAN, vSAN 또는 Storage Spaces Direct를 사용하는 하이퍼바이저 클러스터가 이미 있는 경우에는 그 기본 제공 HA가 여전히 자연스러운 선택입니다.

VMware, vSphere 및 vSAN은 Broadcom Inc.의 상표입니다. Microsoft, Windows Server 및 Hyper-V는 Microsoft Corporation의 상표입니다. StarWind 및 DataCore는 DataCore Software Corporation의 상표입니다. Proxmox는 Proxmox Server Solutions GmbH의 상표입니다. Nutanix 및 AHV는 Nutanix, Inc.의 상표입니다. 기타 이름은 각 소유자의 상표입니다.

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}