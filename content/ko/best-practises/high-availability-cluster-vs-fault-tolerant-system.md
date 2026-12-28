---
title: "SafeKit vs. Stratus: HA 클러스터 또는 내결함성 서버?"
canonical: "https://safekit.eviden.com/ko/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "SafeKit vs. Stratus ftServer, everRun, ztC: HA 클러스터 또는 내결함성? RTO, 소프트웨어 장애, 업그레이드, 사이트, 비용을 비교합니다."
category: "best-practises"
lang: "ko"
topics: "빠른 답변: SafeKit vs. Stratus, 목차, 고가용성과 내결함성의 차이점은 무엇인가요?, Stratus 내결함성 제품군, 장단점: SafeKit vs. Stratus vs. VMware FT, Stratus와 SafeKit 중 언제 어떤 것을 선택해야 할까요?, 자주 묻는 질문: SafeKit과 Stratus의 비교 및 내결함성, 출처"
hashpart: "quick-answer-safekit-vs-stratus, table-of-contents, what-is-the-difference-between-high-availability-and-fault-tolerance, stratus-product-line, pros-and-cons-of-high-availability-and-fault-tolerance, when-to-choose-stratus-or-safekit, faq-safekit-vs-stratus, sources"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "High availability cluster with failover between two servers versus a fault tolerant system running in lockstep"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "Is SafeKit an alternative to Stratus everRun?", "answer": "**Yes, for applications that can restart.** Both run on two standard servers. everRun protects whole virtual machines on its own KVM-based host, with an HA level and a fault-tolerant (FT) level. SafeKit runs on your existing Windows or Linux servers, VMs or cloud instances and protects either the application or the VM, with real-time replication and automatic failover in about one minute."}, {"question": "Does fault tolerance protect against software failures?", "answer": "**Not against failures inside the protected system.** A fault-tolerant server or VM runs the operating system and the application as a single image. It masks hardware failures, but a crash or hang of the application or of the guest operating system occurs in that single image. SafeKit detects application failures with checkers and restarts the application, locally or on the other server, in a separate operating system."}, {"question": "What is the recovery time of SafeKit compared with Stratus?", "answer": "On a hardware failure, a fault-tolerant system has a recovery time (RTO) of zero: the application keeps running. SafeKit restarts the application on the other server in about one minute. Both lose no committed data (RPO = 0): SafeKit uses synchronous replication."}, {"question": "Can Stratus or SafeKit run across two sites?", "answer": "**Yes, both, within metro distances.** Stratus documents everRun SplitSite with a mandatory quorum service and a maximum round-trip latency of 10 ms for HA VMs and 2 ms for FT VMs. SafeKit runs its two nodes in two computer rooms or two sites on a low-latency LAN or stretched VLAN. Stratus ftServer and ztC Endurance are single systems located in one place."}, {"question": "Does SafeKit require specific hardware?", "answer": "**No.** SafeKit is software installed on standard physical servers, virtual machines or cloud instances running Windows or Linux, with no shared storage and no dedicated hypervisor."}]
translation: "translate_md 2026-12-28.8 | glossary 2026-12-28.2 | Translation LLM | 52 expressions"
---

# SafeKit vs. Stratus: HA 클러스터 또는 내결함성 서버? {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

SafeKit은 대 Stratus ftServer, everRun 및 ztC: HA 클러스터 또는 내결함성? RTO, 소프트웨어 장애, 업그레이드, 사이트 및 비용을 비교합니다.

</div>

![두 서버 간 장애 조치가 있는 고가용성 클러스터와 동시 실행되는 내결함성 시스템](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

## 빠른 답변: SafeKit vs. Stratus {#quick-answer-safekit-vs-stratus}

**Stratus** 내결함성 플랫폼(ztC Endurance, ftServer, ztC Edge)과 내결함성 소프트웨어(everRun)를 판매합니다. 이 제품들은 하드웨어 장애 발생 시에도 서버 또는 가상 머신을 **재시작 없이 계속 실행합니다(RTO = 0)**.

**SafeKit**은 Windows 및 Linux용 고가용성 소프트웨어입니다. 두 개의 표준 서버 간에 데이터를 동기식으로 복제하고 **약 1분 이내에 다른 서버에서 애플리케이션을 재시작하며** 데이터 손실이 없습니다(RPO = 0).

어떠한 중단도 허용되지 않고 주요 위험이 하드웨어인 경우 내결함성 시스템을 선택하십시오. **애플리케이션 및 운영 체제 오류**, **서버별 업그레이드**, **두 개의 컴퓨터실 또는 사이트**, **표준 하드웨어, VM 또는 클라우드**에 대한 보호도 필요한 경우 SafeKit을 선택하십시오.

{{%  insert-safekit-4-buttons-ko  %}}

## 목차 {#table-of-contents}

  * [고가용성과 내결함성의 차이점은 무엇인가요?](#what-is-the-difference-between-high-availability-and-fault-tolerance)
  * [Stratus 내결함성 제품군](#stratus-product-line)
  * [장단점: SafeKit vs. Stratus vs. VMware FT](#pros-and-cons-of-high-availability-and-fault-tolerance)
  * [Stratus와 SafeKit 중 언제 어떤 것을 선택해야 할까요?](#when-to-choose-stratus-or-safekit)
  * [자주 묻는 질문: SafeKit과 Stratus의 비교 및 내결함성](#faq-safekit-vs-stratus)
  * [출처](#sources)
  * [🔍 SafeKit 살펴보기](#hub)

## 고가용성과 내결함성의 차이점은 무엇인가요? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

![SafeKit 고가용성 클러스터와 내결함성 시스템 비교: 애플리케이션 재시작 대 중단 없는 하드웨어 장애 조치](/images/en/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

### 고가용성이란 무엇인가요? {#what-is-high-availability}

**고가용성(HA) 클러스터**는 두 대의 서버를 사용합니다. 하드웨어 또는 소프트웨어 장애가 발생하면 다른 서버에서 중요 애플리케이션이 **다시 시작됩니다**. 짧은 중단 시간은 장애를 감지하고 애플리케이션을 다시 시작하는 데 필요한 시간입니다.

HA 클러스터에는 두 가지 유형이 있습니다:

  * **하드웨어 클러스터**는 공유 디스크에 의존하며, 이는 서버와 공유 디스크 어레이 간의 종속성을 발생시킵니다.
  * SafeKit과 같은 **소프트웨어 클러스터**는 **실시간 데이터 복제**에 의존하며 하드웨어에 구애받지 않습니다. 즉, 물리적 서버, 가상 머신 또는 클라우드에서 실행됩니다.

### 내결함성이란 무엇인가요? {#what-is-fault-tolerance}

**내결함성(FT) 시스템**은 하드웨어 또는 가상 머신을 복제하고 두 복사본을 동기화 상태로 유지합니다. 구성 요소에 오류가 발생하면 운영 체제나 애플리케이션을 **다시 시작하지 않고도** 중복 복사본이 계속 작동합니다.

내결함성은 세 가지 방식으로 구현됩니다:

  * **내결함성 하드웨어**: 단일 서버로 제공되는 이중화 구성 요소(Stratus ztC Endurance, Stratus ftServer).
  * **두 서버의 내결함성 소프트웨어**: 전용 가상화 계층이 두 물리적 시스템 간에 VM을 동기화합니다(Stratus everRun FT 수준).
  * **하이퍼바이저 기능**: VM의 보조 복사본이 다른 호스트에서 기본 VM을 따릅니다(VMware vSphere Fault Tolerance).

세 가지 경우 모두 운영 체제와 애플리케이션이 **단일 이미지**로 실행됩니다. 내결함성은 하드웨어 오류를 마스킹하지만, 애플리케이션 또는 게스트 운영 체제의 충돌이나 중단은 해당 단일 이미지에서 발생하며 마스킹되지 않습니다.

## Stratus 내결함성 제품군 {#stratus-product-line}

Stratus 제품은 현재 Penguin Solutions에서 판매합니다. 공급업체가 설명하는 현재 제품군은 다음과 같습니다:

제품 | 유형 | 주요 특징 (공급업체 문서)  
---|---|---  
**Stratus ztC Endurance** | 내결함성 하드웨어 | 단일 시스템으로 작동하는 4쌍의 이중화된 핫스왑 가능 모듈(컴퓨팅, 스토리지, I/O, 전원). Windows Server (선택적 Hyper-V 포함), Red Hat Enterprise Linux, Oracle Linux 및 VMware vSphere를 지원합니다. 승인된 부품, 활성 지원 계약 및 권장 업데이트를 조건으로 99.99999%의 가용성을 제공한다고 광고됩니다.  
**Stratus ftServer** | 내결함성 하드웨어 | 단일 장애 지점 없이 하드웨어 기반의 내결함성을 제공하며, 99.999% 이상의 가용성을 보장합니다.  
**Stratus everRun** | 표준 서버 2대에 설치된 소프트웨어 | 두 대의 물리적 머신에 설치된 KVM 기반 호스트의 가상 머신을 보호합니다. VM당 두 가지 수준: **HA** (일부 장애 시 몇 분간의 중단을 허용하는 애플리케이션의 경우 자동 VM 재부팅 필요) 및 **FT** (하드웨어 장애 시 다운타임 없음). 두 사이트를 위한 SplitSite 옵션.  
**Stratus ztC Edge** | 엣지 플랫폼 | OT 사이트를 위한 가상화 및 자동 보호 기능이 내장된 견고한 엣지 컴퓨팅 플랫폼입니다.  
  
SafeKit과 가장 유사한 제품은 **everRun**입니다. 두 제품 모두 두 개의 표준 서버를 사용합니다. 차이점은 보호 수준입니다. everRun 자체 가상화 호스트에서 **가상 머신**을 보호하는 반면, SafeKit은 기존 Windows 또는 Linux 서버, VM 또는 클라우드 인스턴스에서 **애플리케이션 또는 VM**을 보호합니다.

## 장단점: SafeKit vs. Stratus vs. VMware FT {#pros-and-cons-of-high-availability-and-fault-tolerance}

**SafeKit, Stratus 내결함성 제품 및 VMware vSphere 내결함성 비교**

기준 | SafeKit (소프트웨어 HA 클러스터) | Stratus ztC Endurance/ftServer | Stratus everRun | VMware vSphere FT  
---|---|---|---|---  
하드웨어 | 모든 표준 물리 서버, VM 또는 클라우드 인스턴스 | Stratus 내결함성 하드웨어 | everRun 호스트가 설치된 두 대의 표준 x86 서버 | vMotion 호환 CPU와 10Gbit 로깅 네트워크를 갖춘 ESXi 호스트  
운영 체제 | Windows와 Linux | Windows Server, RHEL, Oracle Linux, VMware vSphere | everRun KVM 기반 호스트의 게스트 VM | vSphere의 게스트 VM  
보호 대상 | 애플리케이션(또는 Hyper-V 또는 KVM를 사용한 전체 VM) | 전체 서버 | 전체 VM | 전체 VM  
하드웨어 고장 | 다른 서버에서 애플리케이션이 다시 시작되었습니다 | 중단 없음 | FT 레벨: 중단 없음. HA 레벨: 일부 장애 발생 시 VM 재부팅 필요 | 중단 없음  
애플리케이션 또는 OS 오류 | 검사기가 감지함; 애플리케이션이 로컬 또는 다른 서버의 별도 OS에서 다시 시작됨 | 하드웨어 오류를 포함하며, 단일 시스템 이미지에서 애플리케이션 또는 OS 충돌이 발생하여 재시작이 필요한 경우를 다룹니다 | FT(Fault Tolerance) 수준은 하드웨어 오류를 다룹니다. 애플리케이션 또는 게스트 OS 충돌이 단일 VM 이미지에서 발생하면 다시 시작해야 합니다 | 호스트 장애를 처리합니다. 단일 VM 이미지에서 애플리케이션 또는 게스트 OS 충돌이 발생하면 다시 시작해야 합니다  
복구 시간(RTO) | 약 1분 | 하드웨어 오류 시 0 | 0 (FT) 또는 VM 재부팅(HA) | 호스트 장애 시 0  
데이터 손실(RPO) | 0 (동기 복제) | 0 | 0 | 0  
OS 및 애플리케이션 업그레이드 | 서버별로 버전 N과 N+1이 공존할 수 있습니다 | 단일 이미지: 재시작이 필요한 업데이트로 인해 애플리케이션이 중단됩니다 | 단일 VM 이미지 | 단일 VM 이미지  
객실 2개 또는 사이트 2개 | 예, 저지연 LAN 또는 확장 VLAN에서 가능합니다 | 단일 섀시: 하나의 시스템과 하나의 위치에 중복 구성 요소가 있음 | 예, SplitSite 사용 시: 쿼럼 필요, RTT ≤10ms(HA VM), RTT ≤2ms(FT VM) | vSphere 8의 Metro Cluster 내결함성 옵션(공급업체 설명서 참조)  
크기 제한 | mirror 모듈당 몇 TB의 데이터와 100만 개 미만의 복제 파일, 클러스터당 최대 32개의 mirror 모듈 | 플랫폼별 모델 | everRun 시스템당 | FT VM당 최대 2개의 vCPU(vSphere Standard/Enterprise), 최대 8개(Enterprise Plus, VVF)  
비용 모델 | 기존 서버에 대한 서버당 영구 소프트웨어 라이선스 | 전용 하드웨어 및 지원 계약 | 소프트웨어 라이선스 및 두 대의 서버에 대한 지원 | vSphere 에디션에 포함되며 vSphere 라이선스가 필요합니다  
  
**요약하자면**, 내결함성 시스템은 **하드웨어 장애 발생 시 중단 없이** 작동합니다. SafeKit은 **1분 이내에 재시작이** 가능하며, **공유 스토리지 없이** **표준 서버**에서 **소프트웨어 장애**, **롤링 업그레이드** 및 **두 사이트** 까지 지원합니다.

## Stratus와 SafeKit 중 언제 어떤 것을 선택해야 할까요? {#when-to-choose-stratus-or-safekit}

### 내결함성 시스템이 더 나은 선택인 경우 {#when-to-choose-fault-tolerance}

  * 단 1분도 **허용되지 않습니다**. 예를 들어, 재시작 시 상태나 연결이 끊어지는 프로세스와 같은 경우입니다.
  * 애플리케이션을 **정상적으로 다시 시작할 수 없거나** 자동 다시 시작을 위한 스크립트를 작성할 수 없습니다.
  * 외딴곳이나 산업 현장에 현지 직원이 핫스왑 방식으로 부품을 교체할 수 있는 **상자 하나**를 원할 것입니다.
  * **하드웨어 고장이** 주된 위험이며 소프트웨어는 안정적입니다.

### SafeKit 더 나은 선택인 경우 {#when-to-choose-safekit}

  * 애플리케이션은 **몇 초 또는 몇 분 내에 다시 시작되며**, 약 1분 정도의 RTO 허용 가능합니다.
  * 가장 일반적인 다운타임 원인인 **애플리케이션 및 운영 체제 오류** 로부터 보호해야 합니다.
  * 전체 시스템의 계획된 다운타임 없이 **서버별로 패치 및 업그레이드**를 수행해야 합니다.
  * 두 노드는 서로 **다른 두 개의 컴퓨터실 또는 두 개의 사이트**에 있어야 합니다.
  * 전용 하드웨어 또는 전용 하이퍼바이저 없이 **표준 서버, VM 또는 클라우드 인스턴스**, Windows 또는 Linux를 사용하려는 경우.
  * 귀하는 [애플리케이션에 간단한 고가용성 옵션](</ko/use-cases/application-clustering-software/>)을 추가하려는 **소프트웨어 공급업체**입니다.

복구 목표에 대한 자세한 내용은 [RPO 및 RTO](</ko/best-practises/what-is-rpo-and-rto-with-examples/>), [VM HA 대 애플리케이션 HA](</ko/best-practises/vm-ha-vs-application-ha/>) 및 [Edge 고가용성](</ko/use-cases/edge-high-availability-without-a-data-center-safekit-for-ot-distributed-sites/>)을 참조하십시오.

## 자주 묻는 질문: SafeKit과 Stratus의 비교 및 내결함성 {#faq-safekit-vs-stratus}

### SafeKit은 Stratus everRun의 대안이 될 수 있나요? {#is-safekit-an-alternative-to-stratus-everrun}

**네, 재시작이 가능한 애플리케이션의 경우 가능합니다.** 두 제품 모두 두 개의 표준 서버에서 실행됩니다. everRun 자체 KVM 기반 호스트에서 전체 가상 머신을 HA 수준 및 내결함성(FT) 수준으로 보호합니다. SafeKit은 기존 Windows 또는 Linux 서버, VM 또는 클라우드 인스턴스에서 실행되며 약 1분 이내의 실시간 복제 및 자동 장애 조치를 통해 애플리케이션 또는 VM을 보호합니다.

### 내결함성은 소프트웨어 오류로부터 보호해 주나요? {#does-fault-tolerance-protect-against-software-failures}

**보호된 시스템 내의 장애에 대한 것은 아닙니다.** 내결함성 서버 또는 VM은 운영 체제와 애플리케이션을 단일 이미지로 실행합니다. 하드웨어 장애를 숨기지만, 애플리케이션 또는 게스트 운영 체제의 충돌이나 중단은 해당 단일 이미지에서 발생합니다. SafeKit은 검사기를 통해 애플리케이션 장애를 감지하고, 별도의 운영 체제에서 로컬로 또는 다른 서버에서 애플리케이션을 다시 시작합니다.

### SafeKit의 복구 시간은 Stratus와 비교했을 때 어느 정도인가요? {#recovery-time-safekit-vs-stratus}

하드웨어 장애 발생 시, 내결함성 시스템은 복구 시간(RTO)이 0입니다. 즉, 애플리케이션이 계속 실행됩니다. SafeKit은 약 1분 내에 다른 서버에서 애플리케이션을 다시 시작합니다. 두 시스템 모두 커밋된 데이터를 잃지 않습니다(RPO = 0). SafeKit은 동기 복제를 사용합니다.

### Stratus 또는 SafeKit 두 사이트에서 실행할 수 있나요? {#two-sites-stratus-safekit}

**네, 둘 다 가능하며, 메트로 거리 내에 있습니다.** Stratus HA VM의 경우 최대 왕복 지연 시간 10ms, FT VM의 경우 2ms의 필수 쿼럼 서비스로 everRun SplitSite 문서화합니다. SafeKit은 두 개의 컴퓨터실 또는 두 개의 사이트에서 저지연 LAN 또는 확장 VLAN을 통해 두 노드를 실행합니다. Stratus ftServer 및 ztC Endurance 한 곳에 위치한 단일 시스템입니다.

### SafeKit은 특정 하드웨어를 필요로 하나요? {#does-safekit-require-specific-hardware}

**아니요.** SafeKit은 공유 스토리지나 전용 하이퍼바이저 없이 Windows 또는 Linux를 실행하는 표준 물리적 서버, 가상 머신 또는 클라우드 인스턴스에 설치되는 소프트웨어입니다.

## 출처 {#sources}

타사 제품 정보는 해당 공급업체의 공개 문서에서 가져왔으며, 2026년 12월 28일에 확인되었습니다:

  * Penguin Solutions: [내결함성 컴퓨팅 플랫폼(Stratus)](https://www.penguinsolutions.com/en-us/solutions/fault-tolerant-computing-platforms)
  * Penguin Solutions: [Stratus ztC Endurance](https://www.penguinsolutions.com/en-us/products/stratus-ztc-endurance)
  * Stratus everRun 설명서: [작동 모드](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/N_ModesOfOp.htm), [고가용성 작동](https://everrundoc.stratus.com/7.4.1.0/en-us/Content/Help/P01_Users/C01_EES/S02_ModesOfOp/O_HA_Ops.htm), [SplitSite 구성 생성](https://everrundoc.stratus.com/7.9.4.1/en-us/Content/Help/P02_Support/C03_SysRef/S05_ALSRConfig/N_ALSR.htm)
  * Broadcom: [vSphere 내결함성 요구 사항, 제한 사항 및 라이선싱](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-availability/providing-fault-tolerance-for-virtual-machines/fault-tolerance-requirements-limits-and-licensing.html)

Stratus, ftServer, everRun, SplitSite 및 ztC는 Penguin Solutions의 상표입니다. VMware 및 vSphere는 Broadcom의 상표입니다. 기타 모든 상표는 해당 소유자의 자산입니다.


{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}
