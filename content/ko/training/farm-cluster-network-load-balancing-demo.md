---
title: "SafeKit farm 클러스터: 네트워크 로드 밸런싱 데모"
canonical: "https://safekit.eviden.com/ko/training/farm-cluster-network-load-balancing-demo/"
description: "SafeKit이 네트워크 로드 밸런싱과 자동 failover를 갖춘 farm 클러스터를 구현하는 방법을 소개합니다."
category: "training"
lang: "ko"
topics: "동영상 시청, 개요, 학습 내용, 동영상 챕터, 자료 다운로드, 관련 페이지"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/XSMV_eM-jgk/maxresdefault.jpg"
image_alt: "SafeKit farm 클러스터: 네트워크 로드 밸런싱 데모"
schemaType: "TechArticle"
trainingui:
  duration: "재생 시간"
  language: "언어"
  subtitles: "자막"
  video_language: "영어"
  part_of: "이 동영상은 SafeKit 무료 온라인 교육 및 인증 과정에 포함되어 있습니다"
  part_of_link: "SafeKit 무료 온라인 교육 및 인증"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: 고가용성 farm 클러스터 구축"
    description: "SafeKit이 네트워크 로드 밸런싱과 자동 failover를 갖춘 farm 클러스터를 구현하는 방법을 소개합니다."
    uploadDate: "2026-02-26T00:00:00+01:00"
    duration: 304
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Apache가 있는 2개 노드"
        start: 0
      - name: "클러스터 및 farm.safe 모듈 구성"
        start: 12
      - name: "네트워크 로드 밸런싱 시작 및 테스트, 장애 시 failover"
        start: 153
---

# SafeKit farm 클러스터: 네트워크 로드 밸런싱 데모 {#farm-cluster-network-load-balancing-demo}

SafeKit이 네트워크 로드 밸런싱과 자동 failover를 갖춘 farm 클러스터를 구현하는 방법을 소개합니다.

## 동영상 시청 {#watch-the-video}

{{< safekit-video >}}

## 개요 {#overview}

SafeKit이 네트워크 로드 밸런싱과 자동 failover를 갖춘 farm 클러스터를 구현하는 방법을 소개합니다.

이 시나리오에서는 Apache 웹 서버가 실행되는 두 개의 노드를 사용합니다. 클러스터와 farm.safe 모듈을 구성한 다음 모듈을 시작하고 노드 간에 네트워크 트래픽이 어떻게 분산되는지 확인합니다. 마지막 챕터에서는 노드 장애 시 failover를 테스트하며, 남아 있는 노드가 계속해서 요청을 처리합니다.

동영상은 3개의 챕터로 구성되어 있습니다: Apache가 있는 2개 노드, 클러스터 및 farm.safe 모듈 구성, 네트워크 로드 밸런싱 시작 및 테스트, 장애 시 failover.

동영상 길이는 5:04이며 영어로 제공됩니다. 동영상에 사용된 시연 동영상은 아래에서 다운로드할 수 있습니다. 더 알아보려면 이 페이지 하단의 관련 페이지를 참고하거나 SafeKit 교육 플랫폼에서 무료 퀴즈를 풀어 보십시오.

## 학습 내용 {#what-you-will-learn}

- 클러스터와 farm.safe 모듈을 구성하는 방법
- 네트워크 로드 밸런싱이 트래픽을 분산하는 방법
- 장애 발생 시 failover를 테스트하는 방법

## 동영상 챕터 {#chapters}

챕터를 클릭하면 YouTube에서 해당 시점부터 동영상이 열립니다.

{{< safekit-video-chapters >}}

## 자료 다운로드 {#download}

- [시연 동영상 (mp4)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/safekit-farm-demo.mp4>)
- [퀴즈와 무료 인증을 제공하는 SafeKit 교육 플랫폼](<https://training.my.evidian.com/>)

## 관련 페이지 {#related}

- [SafeKit farm 클러스터: 네트워크 부하 분산 및 장애 조치](/ko/architectures/network-load-balancing-cluster/)
- [Apache용 내장 부하 분산 및 장애 조치](/ko/solutions/apache-load-balancing-failover-2/)
- [SafeKit farm 클러스터의 가상 IP 주소 테스트](/ko/best-practises/test-load-balancing-vip-farm/)
- [SafeKit 교육 동영상 전체 보기](/ko/training/)

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}
