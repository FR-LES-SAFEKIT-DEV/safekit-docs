---
title: "Microsoft NLB 부하 분산과 SafeKit 대안"
canonical: "https://safekit.eviden.com/ko/best-practises/microsoft-nlb-vmware-multicast-unicast-alternative/"
description: "Microsoft NLB 부하 분산에는 스위치나 라우터의 특수 설정이 필요할 수 있습니다. SafeKit은 동일한 계층 2 네트워크와 IP 서브넷에서 이러한 설정이 필요하지 않습니다."
category: "best-practises"
lang: "ko"
topics: "Microsoft NLB 멀티캐스트 모드, IGMP를 사용하는 Microsoft NLB 멀티캐스트, Microsoft NLB 유니캐스트 모드, SafeKit 대안, Windows용 SafeKit farm 클러스터는 어떻게 작동합니까?"
hashpart: "microsoft-nlb-multicast-mode, microsoft-nlb-igmp-multicast-mode, microsoft-nlb-unicast-mode, alternative-with-safekit, safekit-farm-cluster"
image: "/images/en/safekit-microsoft-nlb-alternative.jpg"
display_image: "/images/en/safekit-microsoft-nlb-alternative.webp"
image_alt: "Microsoft NLB는 네트워크 관리자가 라우터를 구성해야 하지만 SafeKit 팜 클러스터는 네트워크 설정 없이 세 서버에 트래픽을 분산"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Microsoft NLB 부하 분산과 SafeKit 대안 {#microsoft-nlb-alternative-for-vmware}

<div class="hero">

<div class="hero-copy">

Microsoft NLB 부하 분산에는 스위치나 라우터의 특수 설정이 필요할 수 있습니다. SafeKit은 동일한 계층 2 네트워크와 IP 서브넷에서 이러한 설정이 필요하지 않습니다.

</div>

![Microsoft NLB는 네트워크 관리자가 라우터를 구성해야 하지만 SafeKit 팜 클러스터는 네트워크 설정 없이 세 서버에 트래픽을 분산](/images/en/safekit-microsoft-nlb-alternative.webp)

</div>

![Microsoft NLB의 네트워크 설정 요구 사항과 동일한 계층 2 네트워크에서 작동하는 SafeKit 부하 분산 비교](/images/ko/microsoft-nlb-load-balancing-safekit-alternative.svg "w:512")

Microsoft Network Load Balancing(NLB)은 공유 가상 IP 주소를 통해 들어오는 트래픽을 Windows 서버 간에 분산합니다. **유니캐스트**, **멀티캐스트**, **IGMP 멀티캐스트**의 세 가지 작동 모드를 지원합니다. 물리 서버와 가상 서버 모두 모드에 따라 네트워크 요구 사항이 다릅니다. 모드와 네트워크 인프라에 따라 NLB에는 스위치나 라우터의 특수 설정이 필요합니다. 반면 SafeKit은 모든 클러스터 서버가 동일한 계층 2 네트워크와 IP 서브넷을 공유하면 스위치나 라우터의 특수 설정이 필요하지 않습니다.

## Microsoft NLB 멀티캐스트 모드 {#microsoft-nlb-multicast-mode}

멀티캐스트 모드에서 NLB는 클러스터의 가상 IP 주소를 멀티캐스트 MAC 주소에 연결합니다. 각 서버는 자체 네트워크 어댑터의 MAC 주소를 유지합니다.

모든 클러스터 노드로 트래픽을 전달하도록 네트워크 인프라를 설정해야 합니다.

  * **정적 ARP 항목:** 가상 IP 주소로 트래픽을 라우팅하는 라우터 또는 계층 3 스위치에서 해당 IP 주소를 NLB 멀티캐스트 MAC 주소에 연결합니다.
  * **정적 MAC 전달 항목:** 스위치에서 멀티캐스트 MAC 주소를 클러스터 노드로 연결되는 포트에 매핑합니다. 가상 서버의 경우 관련 하이퍼바이저 업링크도 포함합니다.

ARP 항목은 IP 주소를 MAC 주소에 연결하고, MAC 전달 항목은 MAC 주소를 스위치 포트에 연결합니다. 서로 다른 설정입니다. 적절하게 설정하지 않으면 스위치가 불필요한 포트로 트래픽을 플러딩하거나 패킷을 삭제할 수 있습니다.

## IGMP를 사용하는 Microsoft NLB 멀티캐스트 {#microsoft-nlb-igmp-multicast-mode}

IGMP 멀티캐스트 모드에서 NLB 노드는 멀티캐스트 그룹에 속해 있음을 알립니다. **IGMP 스누핑**을 지원하는 스위치는 수동으로 설정한 정적 MAC 전달 항목에 의존하는 대신 이러한 알림을 사용하여 클러스터 트래픽이 필요한 포트를 식별할 수 있습니다.

이 모드에는 호환되는 네트워크 장비와 올바르게 설정된 IGMP 환경이 필요합니다. 모든 ARP 또는 라우팅 요구 사항이 자동으로 없어지는 것은 아닙니다. 스위치 및 라우터 제조업체의 지침을 확인하십시오.

## Microsoft NLB 유니캐스트 모드 {#microsoft-nlb-unicast-mode}

유니캐스트 모드에서 NLB는 클러스터 측 각 네트워크 어댑터의 MAC 주소를 공통 클러스터 MAC 주소로 바꿉니다.

이 모드는 설정이 간단하지만 스위치는 일반적인 방식으로 클러스터 트래픽의 단일 대상 포트를 학습할 수 없습니다. 따라서 해당 트래픽을 여러 포트로 전달할 수 있습니다. 이러한 **유니캐스트 플러딩**은 클러스터 외부의 대역폭을 소모할 수 있습니다. 전용 VLAN으로 영향을 제한할 수 있습니다.

가상 환경에서는 가상 스위치도 NLB에 필요한 MAC 주소 동작을 지원해야 합니다. 추가 설정은 하이퍼바이저에 따라 다릅니다. 예를 들어 Hyper-V는 이 구성에 MAC 주소 스푸핑이 필요합니다.

세 가지 모드의 요구 사항은 Microsoft 문서 [NLB 작동 모드를 지원하도록 네트워크 인프라 구성](<https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-network-to-support-nlb-operation-mode>)을 참조하십시오.

## SafeKit 대안 {#alternative-with-safekit}

SafeKit은 [가상 IP 주소](</ko/best-practises/how-a-virtual-ip-address-works/>)를 통해 소프트웨어 기반 네트워크 부하 분산과 자동 장애 조치를 제공합니다. 애플리케이션은 여러 서버에서 실행되며 해당 서버의 네트워크 필터가 들어오는 연결을 분산합니다.

Microsoft NLB 멀티캐스트 모드와 달리 SafeKit은 클러스터용 멀티캐스트 설정이나 정적 ARP 항목이 필요하지 않습니다. 따라서 지원되는 물리 및 가상 인프라에 더 쉽게 배포할 수 있습니다.

SafeKit을 사용하려면 모든 클러스터 서버가 동일한 계층 2 네트워크와 IP 서브넷에 있어야 합니다. LAN 또는 원격 사이트 간에 확장된 VLAN을 사용할 수 있습니다. 스위치나 라우터의 특수 설정은 필요하지 않습니다.

연결 분산과 디스패칭 서버 변경 시 가상 IP 경로 재지정을 확인하려면 [SafeKit farm 클러스터의 가상 IP 주소 테스트](</ko/best-practises/test-load-balancing-vip-farm/>)를 참조하십시오.

{{%  insert-safekit-farm-ko app="Windows"  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}