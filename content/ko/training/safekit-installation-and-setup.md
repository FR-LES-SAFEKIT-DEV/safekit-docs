---
title: "SafeKit 설치 및 설정"
canonical: "https://safekit.eviden.com/ko/training/safekit-installation-and-setup/"
description: "SafeKit 설치: 패키지 설치, 클러스터 노드 구성, 업그레이드 절차."
category: "training"
lang: "ko"
topics: "동영상 시청, 개요, 학습 내용, 동영상 챕터, 자료 다운로드, 관련 페이지"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "SafeKit 설치 및 설정"
schemaType: "TechArticle"
trainingui:
  duration: "재생 시간"
  language: "언어"
  subtitles: "자막"
  video_language: "영어"
  part_of: "이 동영상은 SafeKit 무료 온라인 교육 및 인증 과정에 포함되어 있습니다"
  part_of_link: "SafeKit 무료 온라인 교육 및 인증"
videos:
  - id: "iP8sd28GBnM"
    name: "SafeKit 설치"
    description: "SafeKit 설치: 패키지 설치, 클러스터 노드 구성, 업그레이드 절차."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "개요"
        start: 0
      - name: "사전 요구 사항"
        start: 47
      - name: "SafeKit 패키지 설치"
        start: 223
      - name: "SafeKit 노드 구성"
        start: 363
      - name: "업그레이드"
        start: 647
---

# SafeKit 설치 및 설정 {#safekit-installation-and-setup}

SafeKit 설치: 패키지 설치, 클러스터 노드 구성, 업그레이드 절차.

## 동영상 시청 {#watch-the-video}

{{< safekit-video >}}

## 개요 {#overview}

SafeKit은 가상 머신 또는 Windows나 Linux가 실행되는 물리 서버일 수 있는 두 개의 노드에 설치됩니다. 이 동영상은 사전 요구 사항부터 기존 클러스터의 업그레이드까지 전체 절차를 다룹니다.

**Windows에서는** 설치 프로그램을 실행하고 **Set console credentials and firewall rules now**를 선택한 다음, SafeKit 콘솔의 **admin** 사용자 암호를 설정합니다. 모든 노드에 동일한 암호를 설정하십시오. 기본 설치 디렉터리는 `C:/safekit/`이며, 복제되는 모든 폴더와 함께 바이러스 백신 검사에서 제외하십시오.

**Linux에서는** `safekit_xx.bin` 패키지를 다운로드하고 실행하여 rpm과 `safekitinstall` 스크립트를 추출한 다음 `safekitinstall`을 실행합니다. 자동 방화벽 구성에는 **yes**로 응답하고 웹 콘솔 및 기본 사용자 **admin**의 암호를 설정하며, 이 역시 모든 노드에서 동일해야 합니다.

설치 패키지는 Windows Intel 64비트(EXE 및 MSI), Linux Intel 64비트, Linux ARM 64비트용으로 제공됩니다. 무료 버전에는 SafeKit의 모든 기능이 포함되어 있으며, 평가 기간이 끝나면 패키지를 제거하지 않고도 영구 라이선스 키를 활성화할 수 있습니다.

- 지원되는 운영 체제 버전: [추후 작성 예정]
- 노드 간에 열어야 하는 네트워크 포트: [추후 작성 예정]
- 설치에 필요한 관리자 권한: [추후 작성 예정]

동영상이 끝나면 노드가 SafeKit 클러스터에 구성되고 SafeKit을 업그레이드하는 방법을 알게 됩니다. 특정 애플리케이션의 설치는 [빠른 설치 가이드](/ko/quick-install/)를 참고하십시오.

## 학습 내용 {#what-you-will-learn}

- 설치 전에 확인해야 할 사전 요구 사항
- SafeKit 패키지를 설치하는 방법
- SafeKit 노드를 구성하는 방법
- SafeKit을 업그레이드하는 방법

## 동영상 챕터 {#chapters}

챕터를 클릭하면 YouTube에서 해당 시점부터 동영상이 열립니다.

{{< safekit-video-chapters >}}

## 자료 다운로드 {#download}

- [PowerPoint 슬라이드 (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [퀴즈와 무료 인증을 제공하는 SafeKit 교육 플랫폼](<https://training.my.evidian.com/>)

## 관련 페이지 {#related}

- [SafeKit 빠른 설치 가이드](/ko/quick-install/)
- [SafeKit 설치: Windows 고가용성 (mirror.safe)](/ko/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [SafeKit 설치: Linux 고가용성 (mirror.safe)](/ko/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [SafeKit 8.2 사용자 가이드](/ko/resources/safekit-user-guide-82/)
- [SafeKit 무료 체험](/ko/resources/safekit-free-trial/)
- [SafeKit 교육 동영상 전체 보기](/ko/training/)

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}
