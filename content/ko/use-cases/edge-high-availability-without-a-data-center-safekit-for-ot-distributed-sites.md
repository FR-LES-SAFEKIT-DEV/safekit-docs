---
title: "데이터 센터 없는 엣지 고가용성"
canonical: "https://safekit.eviden.com/ko/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/"
description: "데이터 센터 없는 엣지 고가용성: SafeKit은 SAN 없이 표준 서버 2대를 OT 및 분산 사이트용 플러그 앤 플레이 클러스터로 바꿉니다."
category: "use-cases"
lang: "ko"
topics: "엣지에서의 고가용성 과제, SafeKit이 엣지 컴퓨팅에 자연스럽게 적합한 이유, 엣지 및 분산 배포 적합성, 엣지 OT 환경이 다른 이유, 엣지에서의 이상적인 사용 사례, 엣지 vs. 데이터센터 고가용성: 주요 차이점, 지원되는 운영 체제 및 플랫폼"
hashpart: "the-edge-ha-challenge, what-makes-safekit-the-natural-fit-for-edge, edge--distributed-deployment-suitability, why-edge-ot-environments-are-different, ideal-edge-use-cases, edge-vs-data-center-ha-key-differences, supported-operating-systems-platforms"
translation: "translate_md 2026-11-17.1 | glossaire 2026-11-17.4 | Translation LLM | 50 expressions"
image: "/images/en/safekit-edge.jpg"
display_image: "/images/en/safekit-edge.webp"
image_alt: "중앙 데이터 센터 없이 각 사이트에 고가용성 SafeKit 서버 두 대를 갖춘 분산 엣지 사이트"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "Article"
---

# 데이터 센터 없는 엣지 고가용성 {#edge-high-availability-without-a-data-center}

<div class="hero">

<div class="hero-copy">

데이터 센터 없는 엣지 고가용성: SafeKit은 SAN 없이 표준 서버 2대를 OT 및 분산 사이트용 플러그 앤 플레이 클러스터로 바꿉니다.

</div>

![중앙 데이터 센터 없이 각 사이트에 고가용성 SafeKit 서버 두 대를 갖춘 분산 엣지 사이트](/images/en/safekit-edge.webp)

</div>

## 엣지에서의 고가용성 과제 {#the-edge-ha-challenge}

엣지 컴퓨팅 사이트는 데이터 센터가 없거나 고가용성 전문 지식이 없는 경우가 많습니다. 하지만 이들에게 비즈니스 연속성은 매우 중요합니다. 공장, 해상 석유 플랫폼, 병원 진료소, 소매점 또는 5G 안테나 사이트는 가동 중단을 감당할 수 없습니다. 그러나 이러한 사이트들은 기존 데이터 센터 클러스터의 비용과 복잡성을 정당화할 수 없습니다.

Microsoft 장애 조치 클러스터(WSFC), Corosync를 사용한 Pacemaker 또는 VMware HA와 같은 기존의 고가용성 솔루션은 데이터 센터용으로 설계되었습니다. 이러한 솔루션에는 공유 스토리지(SAN 또는 NAS), 전용 클러스터 하드웨어, 상주 IT 직원 및 복잡한 운영 체제 전문 지식이 필요합니다. 이러한 것들은 엣지 환경에는 존재하지 않습니다.

SafeKit은 바로 이러한 간극을 메우기 위해 개발되었습니다. 이 솔루션은 공장, 석유 플랫폼, 선박, 건물 보안, 항공 교통 관제, 5G 네트워크, 의료, 소매 등 다양한 분야에서 엣지 애플리케이션을 계속 실행할 수 있도록 지원합니다. LAN으로 연결된 두 대의 표준 서버만 있으면 됩니다.


## SafeKit이 엣지 컴퓨팅에 자연스럽게 적합한 이유 {#what-makes-safekit-the-natural-fit-for-edge}

SafeKit은 두 개의 표준 엣지 서버를 플러그 앤 플레이 고가용성 클러스터로 전환합니다. 서버는 모든 브랜드의 물리적 또는 가상 서버일 수 있습니다. 공유 스토리지, SAN 또는 특수 하드웨어가 필요하지 않습니다. 하나의 경량 소프트웨어 패키지가 다음 기능을 제공합니다:

  * **실시간 동기 파일 복제.** 데이터는 쓰기 시점에 바이트 단위로 대기 서버에 미러링됩니다.
  * **자동 장애 조치.** 기본 서버 장애가 발생하면 수동 개입 없이 몇 초 내에 대기 서버가 인계합니다.
  * **선택 사항: 네트워크 부하 분산 .** 활성-활성 배포에서는 두 서버가 모두 워크로드를 공유합니다.
  * **웹 콘솔.** 관리는 브라우저 기반이며 HTTPS를 통해 원격으로 액세스할 수 있습니다. 현장 전문 지식이 필요하지 않습니다.
  * **무인 스크립트 설치가 가능합니다.** 수백 개의 분산된 사이트에 대규모로 배포하거나 OEM 제품에 내장하는 데 적합합니다.


SAN을 구매할 필요가 없습니다. Windows Server Datacenter 라이선스도 필요하지 않습니다. Linux 클러스터 전문 지식이나 전용 클러스터 하드웨어도 필요하지 않습니다. 전체 고가용성 스택은 단일 소프트웨어 패키지입니다.

## 엣지 및 분산 배포 적합성 {#edge--distributed-deployment-suitability}

SafeKit은 엣지 컴퓨팅, 지사 및 분산형 기업을 위해 특별히 설계되었습니다:

엣지 컴퓨팅 요구사항 | SafeKit 솔루션  
---|---  
현장에 상주하는 IT 직원이 없습니다 | 수동 개입 없는 자동 장애 조치  
SAN 또는 NAS 인프라 없음 | 로컬 디스크만 사용하고 SAN을 사용하지 않는 아키텍처  
원격 관리 | 모든 브라우저에서 HTTPS를 통해 웹 콘솔에 액세스할 수 있습니다  
낮은 하드웨어 점유율 | 특수 하드웨어 없이 표준 서버 또는 VM 2개  
방화벽 및 NAT 뒤에서 작동 | 구성 가능한 포트 및 HTTPS 기반 콘솔  
다중 사이트 재해 복구 | 확장 VLAN을 통해 두 지리적 사이트 간에 mirror 모듈로 실시간 복제  
격리되거나 오프라인 상태인 네트워크 | 인터넷에 의존하지 않고 완전히 독립적으로 작동합니다  
OEM 또는 임베디드 배포 | 소프트웨어 공급업체가 내장할 수 있는 자동 및 스크립트 기반 설치  
수백 개의 분산 클러스터 | 지점이 많은 분산형 기업을 위해 설계되었습니다  
  
## 엣지 OT 환경이 다른 이유 {#why-edge-ot-environments-are-different}

운영 기술(OT) 환경에는 SCADA, 빌딩 관리 시스템(BMS), 물리적 보안 및 산업 제어가 포함됩니다. 이러한 환경의 요구 사항은 IT 데이터 센터와 근본적으로 다릅니다:

  * **현장에 IT 직원이 없습니다.** 변전소, 원격 펌프장 또는 선박에는 시스템 관리자가 없습니다. 고가용성은 자체적으로 관리되어야 합니다.
  * **고립되거나 제약된 네트워크.** 많은 OT 사이트는 인터넷에 접속할 수 없으며 WAN 대역폭이 제한적입니다. 고가용성 소프트웨어는 완전히 오프라인으로 작동해야 합니다.
  * **연중무휴 24시간 가동 및 복잡성에 대한 무관용 원칙.** 생산 라인 중단, 영상 감시 손실 또는 접근 제어 중단은 고가용성 소프트웨어 자체보다 훨씬 더 많은 비용을 초래합니다.
  * **긴 장비 수명 주기.** OT 서버는 10~15년 동안 실행될 수 있습니다. 고가용성 솔루션은 안정적이고 유지보수가 적어야 하며, 지속적인 업데이트가 필요하지 않아야 합니다.
  * **표준 x86 하드웨어만 해당됩니다.** 원격 산업 현장에는 SAN 또는 전용 클러스터 노드에 대한 예산이나 정당성이 없습니다.
  * **운영 체제 복잡성에 대한 무관용 원칙.** 기존 클러스터 소프트웨어는 클러스터 전문 지식을 필요로 합니다. OT 운영자는 이러한 전문 지식을 가지고 있지 않으며 필요해서도 안 됩니다.


SafeKit 모델은 SAN 불필요, 서버 2대, 자동 장애 조치 등 이러한 제약 사항을 모두 직접적으로 해결합니다.

## 엣지에서의 이상적인 사용 사례 {#ideal-edge-use-cases}

SafeKit은 데이터 센터가 없는 모든 사이트에 적합하며, 이러한 사이트에서도 고가용성은 여전히 중요합니다:

산업 | 일반적인 엣지 사이트 | 중요 애플리케이션  
---|---|---  
물리적 보안 및 감시 | 건물, 캠퍼스, 공항 | VMS: Milestone, Genetec, Hanwha, Siemens Siveillance  
건물 관리 시스템(BMS) | 사무실 건물, 병원, 공장 | Siemens Desigo CC, Bosch BIS/BVMS  
전자 출입 통제 시스템(EACS) | 보안 시설, 캠퍼스 | Siemens SiPass, Nedap, Bosch AMS, Hirsch 마이크로세사미  
SCADA 및 산업 제어 | 공장, 변전소, 정수장 | Windows 또는 Linux 기반의 모든 SCADA, DCS 또는 HMI 소프트웨어  
항공 교통 관제(ATC) | 공항, 관제탑 | 항공 교통 관리 및 레이더 시스템  
운영 통제 센터(OCC) | 지하철, 철도, 대중교통 허브 | 철도 신호 및 역무 관리  
해양 | 선박, 해군 함정 | 항법, 화물 및 선상 관리 시스템  
석유 및 가스 | 해상 플랫폼, 원격 시추 장비 | 공정 제어 및 안전 시스템  
통신 | 5G 안테나 사이트, MEC 노드 | 다중 접속 엣지 컴퓨팅(MEC) 서버  
의료 | 클리닉, 원격 진단 센터 | 의료 영상, 환자 데이터, 원격 진단  
소매 | 매장, 지점, 창고 | 판매 시점 관리 및 재고 관리  
군사 및 방위 | 전방 작전 기지, 현장 부대 | 미션 크리티컬 지휘 통신 시스템  
  
## 엣지 vs. 데이터센터 고가용성: 주요 차이점 {#edge-vs-data-center-ha-key-differences}

기준 | 데이터 센터 고가용성(WSFC, Pacemaker, VMware HA) | 엣지에서의 SafeKit 고가용성  
---|---|---  
스토리지 | 공유 스토리지(SAN 또는 NAS) 필요 | SANless, 로컬 디스크만 사용  
하드웨어 | 전용 클러스터 노드, 호스트 버스 어댑터(HBA) 및 스위치 | 모든 브랜드의 표준 x86 서버 2대  
운영 체제 전문 지식 | Windows Server Datacenter 또는 Linux 클러스터 기술 | 표준 Windows 또는 Linux 관리 기술  
현장 직원 | 설정 및 개입에 필요 | 장애 조치 기능이 완전히 자동화되어 있어 필요하지 않습니다  
인터넷 또는 클라우드 의존성 | 클라우드에서 관리되는 경우가 많음 | 완전히 격리된 네트워크에서 작동합니다  
배포 규모 | 단일 데이터 센터 | 수백 개의 분산 사이트  
라이선스 비용 | 높음(데이터센터 OS 및 SAN 라이선스) | 클러스터당 하나의 저렴한 소프트웨어 라이선스  
  
{{%  insert-supported-os-ko  %}}

전체 기술 사양, 크기 제약 조건 및 조달 기준에 대한 자세한 내용은 📘 [RFI 및 RFP 기술 참조 자료](</ko/resources/high-availability-technical-reference-for-rfi-and-rfp-preparation/>)를 참조하십시오.


{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}