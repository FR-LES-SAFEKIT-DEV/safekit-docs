---
title: "자동 장애 조치를 지원하는 Siemens Siveillance Suite 이중화"
canonical: "https://safekit.eviden.com/ko/solutions/siemens-siveillance-redundancy-high-availability-cluster-active-active/"
description: "Siemens Siveillance 제품군 고가용성: SafeKit은 Hyper-V 가상 머신을 액티브 서버 2대 간에 복제하고 자동 장애 조치를 수행합니다."
category: "solutions"
lang: "ko"
topics: "SafeKit: SAN 없는 2노드 Hyper-V 클러스터, SafeKit Hyper-V 클러스터는 어떻게 작동합니까?, SafeKit 고가용성 제한 사항, 비교: SafeKit과 기본 Hyper-V 클러스터링, 비디오 가이드: SafeKit Hyper-V 클러스터 구성, SafeKit은 SAN 없이 Siemens Siveillance용 고가용성 클러스터를 어떻게 구현합니까?, 보안 시장에서 인정받는 솔루션 SafeKit"
hashpart: "safekit-hyperv-tco, safekit-hyperv-ha-how-it-works, safekit-ha-limitations, safekit-hyperv-ha-comparison, videoguide-safekit-hyperv-cluster, safekit-hyperv-ha-cluster, safekit-a-recognized-solution-on-the-security-market"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 37 expressions"
image: "/images/en/safekit-high-availability-solutions-vms.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vms.webp"
image_alt: "SafeKit으로 보호되는 영상 감시 관제실: 비디오 월과 카메라가 실시간 복제를 수행하는 두 대의 이중화 서버에 연결"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaApplications: ["Siemens Siveillance"]
videos:
  - id: "foo6YKg5Dmw"
    name: "SafeKit HA: 5-Minute Hyper-V Cluster Deployment"
    description: "SafeKit demonstration. Deploy and manage a Hyper-V cluster with real-time replication of entire virtual machines and automatic failover.0:00 Deploy and manag..."
    uploadDate: "2026-02-26"
    duration: 315
---

# 자동 장애 조치를 지원하는 Siemens Siveillance Suite 이중화 {#siemens-siveillance-suite-redundancy-with-automatic-failover}

<div class="hero">

<div class="hero-copy">

Siemens Siveillance 제품군 고가용성: SafeKit은 Hyper-V 가상 머신을 액티브 서버 2대 간에 복제하고 자동 장애 조치를 수행합니다.

아래에서 솔루션과 구성 세부 정보를 확인하세요.

</div>

![SafeKit으로 보호되는 영상 감시 관제실: 비디오 월과 카메라가 실시간 복제를 수행하는 두 대의 이중화 서버에 연결](/images/en/safekit-high-availability-solutions-vms.webp)

</div>


{{%  insert-safekit-hyperv-solution-mirror-ko app="Siemens Siveillance"  %}}
 

### 메모 {#notes}

  * Siveillance VMS 및 녹화 서버의 경우 SafeKit 아닌 통합 장애 조치 메커니즘을 사용하십시오. 녹화기는 두 물리적 서버 모두에서 호스트 수준으로 실행하거나 두 물리적 서버 모두에서 2개의 가상 머신으로 실행할 수 있습니다(SafeKit으로 복제되지 않음).
  * **💡 [Siemens Siveillance VMS](</ko/solutions/siemens-siveillance-vms-the-simplest-high-availability-cluster-between-two-redundant-servers/>)**를 위한 또 다른 솔루션은 애플리케이션 수준에서 존재하며, 모든 인프라(물리적 서버, **VMware** 포함한 모든 하이퍼바이저 등)에서 작동할 수 있습니다.



{{%  insert-safekit-siemens-license-ko app="Siemens Desigo CC"  %}}

{{%  insert-safekit-security-case-ko  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}