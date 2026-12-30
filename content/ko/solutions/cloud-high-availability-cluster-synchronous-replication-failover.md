---
title: "데이터 손실 없는 클라우드 고가용성"
canonical: "https://safekit.eviden.com/ko/solutions/cloud-high-availability-cluster-synchronous-replication-failover/"
description: "SafeKit으로 구현하는 모든 클라우드의 고가용성: 클라우드 공유 디스크 없이 Windows 또는 Linux VM 2대 간 동기 복제 및 자동 장애 조치."
category: "solutions"
lang: "ko"
topics: "클라우드용 비공유(shared-nothing) 고가용성: 공유 디스크 없이 데이터 손실 제로, 클라우드용 SafeKit mirror 클러스터는 어떻게 작동합니까?, SafeKit 고가용성 제한 사항, 비교: SafeKit과 기본 클라우드 HA/DR 솔루션, 비디오 가이드: SafeKit mirror HA 클러스터 구성, FAQ: SafeKit은 클라우드용 비공유(shared-nothing) 고가용성 클러스터를 어떻게 구현합니까?, 클라우드 공급자별 기본 HA 및 DR 옵션"
hashpart: "cloud-ha-limitation, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-ha-dr-options-by-cloud-provider"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-cloud.jpg"
display_image: "/images/en/safekit-high-availability-solutions-cloud.webp"
image_alt: "SafeKit 클라우드 고가용성: 두 클라우드 가용 영역에 있는 두 서버 간 실시간 복제와 장애 조치"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Azure Site Recovery", "maker": "Microsoft"}, {"name": "Azure managed disks", "maker": "Microsoft"}, {"name": "AWS Elastic Disaster Recovery", "maker": "Amazon Web Services"}, {"name": "Amazon EBS", "maker": "Amazon Web Services"}, {"name": "Amazon FSx for NetApp ONTAP", "maker": "Amazon Web Services"}, {"name": "Regional Persistent Disk", "maker": "Google"}, {"name": "Google Cloud Backup and DR", "maker": "Google"}, {"name": "Filestore", "maker": "Google"}]
---

# 데이터 손실 없는 클라우드 고가용성 {#cloud-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

SafeKit으로 구현하는 모든 클라우드의 고가용성: 클라우드 공유 디스크 없이 Windows 또는 Linux VM 2대 간 동기 복제 및 자동 장애 조치.

아래에서 솔루션과 구성 세부 정보를 확인하세요.

</div>

![SafeKit 클라우드 고가용성: 두 클라우드 가용 영역에 있는 두 서버 간 실시간 복제와 장애 조치](/images/en/safekit-high-availability-solutions-cloud.webp)

</div>


{{%  insert-safekit-solution-mirror-cloud-ko app="Cloud" guide="/ko/quick-install/safekit-quick-installation-guide-in-cloud-with-real-time-replication-and-failover/" img="/images/ko/safekit-cloud-app-1024.svg"  %}}

## 클라우드 공급자별 기본 HA 및 DR 옵션 {#native-ha-dr-options-by-cloud-provider}

각 클라우드 공급자는 재해 복구와 가용 영역 간 데이터 이중화를 위한 기본 구성 요소를 제공합니다.

요구 사항 | Azure | AWS | Google Cloud  
---|---|---|---  
비동기 재해 복구 | Azure Site Recovery | AWS Elastic Disaster Recovery | Backup and DR  
영역 간 동기 복제 디스크 | Azure ZRS managed disks | Amazon EBS multi-AZ volumes | Regional Persistent Disk, Hyperdisk Balanced High Availability  
여러 영역에 걸친 파일 스토리지 | Azure Files ZRS, Azure NetApp Files | Amazon FSx for NetApp ONTAP Multi-AZ | Filestore (리전)  
가상 IP | Azure Load Balancer | Network Load Balancer (또는 라우팅 테이블) | Internal passthrough Network Load Balancer  

이러한 구성 요소는 데이터를 복제하거나 IP 주소를 이동하지만 애플리케이션 장애는 감지하지 않습니다. 여전히 디스크를 전환하고 애플리케이션을 다시 시작하며 가상 IP를 리디렉션해야 합니다. **SafeKit**은 모든 클라우드와 온프레미스에서 이 세 단계를 동일한 방식으로 수행합니다. [Azure](</ko/solutions/azure-high-availability-cluster-synchronous-replication-failover/>), [AWS](</ko/solutions/aws-high-availability-cluster-synchronous-replication-failover/>), [Google Cloud](</ko/solutions/gcp-high-availability-cluster-synchronous-replication-failover/>) 전용 페이지를 참조하십시오.

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}