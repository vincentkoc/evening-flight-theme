[![낮에는 들판 위를, 밤에는 서호 위를 나는 붉은 연과 두 모니터의 테두리를 본뜬 검은 선](../../panorama/preview.jpg)](../../panorama/)

# Evening Flight

붉은 연 하나, 두 하늘. 한 폭의 그림을 배경화면으로 삼고 터미널과 편집기에도 그에 어울리는 색을 입혀 보세요.

[![4K 배경화면](https://img.shields.io/badge/4K-wallpapers-324C68)](#배경화면) [![Omarchy: 낮과 밤](https://img.shields.io/badge/Omarchy-Day_%2B_Night-795640)](#두-테마-함께-설치하기) [![vincentkoc 후원하기](https://img.shields.io/badge/Sponsor-vincentkoc-b03b70)](https://github.com/sponsors/vincentkoc)

[English](../../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md)

## 배경화면

[낮 · 4K PNG](../../backgrounds/1-evening-flight.png) · [밤 · 4K JPEG](../../night/backgrounds/1-west-lake.jpg) · [MacBook · 16:10 HEIC](../../macos/wallpapers/Evening-Flight-MacBook.heic) · [iPhone 및 iPhone Duo](#iphone-및-iphone-duo)

정지 이미지를 배경화면으로 쓰려면 파일을 열고 **Download raw file**을 선택하세요. 따로 설치할 필요는 없습니다. 위 파노라마의 검은 선은 두 모니터가 맞닿는 곳을 표시한 것으로, 실제 배경화면에는 없습니다.

| 사용 환경 | 제공 항목 |
| --- | --- |
| [macOS](../../macos/) | HEIC 파일 하나로 라이트 모드와 다크 모드에 따라 두 그림이 자동으로 바뀝니다. 화면 비율에 맞춰 [16:9](../../macos/wallpapers/Evening-Flight-4K.heic) 또는 [16:10](../../macos/wallpapers/Evening-Flight-MacBook.heic)을 선택하세요. |
| [Linux](../../linux/) | GNOME과 KDE Plasma용 낮·밤 배경화면 세트, Plasma 색상 구성표, Waybar, Rofi, Mako, Hyprlock에 각각 적용할 수 있는 스타일을 제공합니다. |
| [Omarchy](#두-테마-함께-설치하기) | Day와 Night를 함께 설치하면 움직이는 4K 배경화면과 그에 어울리는 셸 색상을 사용할 수 있습니다. |
| [듀얼 모니터 또는 울트라와이드 모니터](../../panorama/) | 7680 × 2160 파노라마 한 장이나 나란히 놓으면 이어지는 3840 × 2160 이미지 두 장을 선택하세요. |
| [편집기](../../editors/) | Zed, VS Code, Cursor, Neovim, Base24와 함께 [Xcode](../../macos/xcode/)와 [Raycast](../../macos/raycast/)도 지원합니다. |
| [터미널](../../ports/) | iTerm2, Windows Terminal, Kitty, Ghostty, Alacritty를 지원합니다. |

## 낮 · Evening Flight II

저녁 햇살이 구름을 물들이고 칼새들이 들판을 가로지릅니다. 터미널은 짙은 남색 바탕에 크림색 글자를 쓰고 선택 영역은 살구색으로 표시합니다. [Updraft](../../backgrounds/2-updraft.webp)와 [Blue Hour](../../backgrounds/3-blue-hour.webp)는 정지 이미지로만 제공됩니다.

![들판 위로 빨간 연이 떠 있는 Day 배경화면과 그 앞에 열린 Neovim과 Foot](../../preview.png)

## 밤 · West Lake, Hangzhou

연은 낮과 반대 방향으로 날아갑니다. 호수에 비친 탑 위로 버드나무 가지가 흔들립니다. Night 팔레트는 짙은 먹색 바탕에 서늘한 푸른빛의 글자를 쓰고 포커스와 선택 영역은 금색으로 강조합니다. 한층 차분한 분위기를 원한다면 정지 이미지인 [Ink](../../night/backgrounds/2-ink.webp)를 선택하세요.

![금색과 파란색을 조합한 셸이 보이는 Night 데스크톱 시안](../../night/preview.png)

두 팔레트 모두 어두운 색조입니다. Day는 Omarchy 테마를 설치한 뒤 헤드리스 Sway 세션에서 캡처한 화면입니다. Night는 시안입니다.

## 두 테마 함께 설치하기

**Omarchy 전용입니다.** 설치 프로그램은 현재 선택한 테마를 바꾸지 않고 두 테마를 모두 `~/.config/omarchy/themes/`에 복사합니다. 두 테마 중 하나라도 이미 있으면 덮어쓰지 않고 설치를 중단합니다. 루트 권한이나 훅, 추가 서비스는 필요하지 않습니다.

```sh
git clone https://github.com/vincentkoc/evening-flight-theme.git
cd evening-flight-theme
bash install.sh
```

또는 **Code → Download ZIP**을 선택하고 압축을 푼 뒤 해당 폴더에서 `bash install.sh`를 실행하세요. Omarchy에서 URL로 직접 설치하면 Day만 설치됩니다.

**Super + Ctrl + T**로 테마를 선택하거나 다음 명령 중 하나를 실행하세요.

```sh
omarchy theme set evening-flight-day
```

```sh
omarchy theme set evening-flight-night
```

두 테마를 삭제하려면 먼저 다른 테마로 전환한 다음 `evening-flight-day`와 `evening-flight-night`를 테마 디렉터리 밖으로 옮기세요. 업데이트하려면 같은 절차를 거친 뒤 새 설치 프로그램을 실행하세요.

### 움직이는 배경화면

각 테마에서 첫 번째 배경화면을 선택하세요(**Super + Ctrl + W**). OWE를 지원하는 Quattro 빌드에서 애니메이션과 배경화면 인트로를 켜고 AC 전원을 연결하세요. 각 테마의 첫 번째 정지 이미지에는 그림에 맞춘 **5초 인트로**와 **16초 반복 영상**이 있습니다. 두 영상 모두 무음 4K H.264 형식이며 초당 24프레임으로 재생됩니다. 인트로는 데스크톱 전환 효과이며 부트로더를 대체하지 않습니다. 애니메이션을 꺼도 원본 이미지는 그대로 사용할 수 있습니다.

[낮 인트로](../../backgrounds/intros/1-evening-flight.mp4) · [낮 반복 영상](../../backgrounds/loops/1-evening-flight.mp4) · [밤 인트로](../../night/backgrounds/intros/1-west-lake.mp4) · [밤 반복 영상](../../night/backgrounds/loops/1-west-lake.mp4)

## iPhone 및 iPhone Duo

![낮과 밤 배경화면. 왼쪽부터 iPhone, 커버 화면, 펼친 세로 화면, 펼친 가로 화면 순서](../../ios/preview.jpg)

[PNG 이미지 16장 둘러보기](../../ios/). `day` 또는 `night`를 선택한 다음 화면에 맞는 폴더를 여세요. `lock` 이미지는 그림의 선명함을 그대로 살렸습니다. 짝을 이루는 `home` 이미지는 아이콘이 잘 보이도록 그림을 살짝 흐리게 처리했습니다. **설정 → 배경화면**에서 잠금 화면용 사진을 추가한 뒤 홈 화면을 사용자화할 때 짝이 되는 이미지를 선택하세요. 이미 흐리게 처리한 이미지를 쓸 때는 추가 흐림 효과를 끄세요.

- `iphone` — 1320 × 2868, 세로로 긴 iPhone 화면(Pro Max 기준)
- `duo-outer` — 1398 × 2034, 커버 화면
- `duo-inner-portrait` — 1878 × 2670, 펼친 상태의 세로 화면
- `duo-inner` — 2670 × 1878, 펼친 상태의 가로 화면

세로 버전에서는 시계가 들어갈 공간을 확보하기 위해 하늘을 넓히고 전경의 구도를 조정했습니다. 각 파일은 개별 정지 이미지로, 구성 프로파일이 아니며 낮과 밤이 자동으로 전환되지 않습니다. 저장하기 전에 iOS 미리보기에서 사진이 어떻게 잘리는지 확인하세요.

## 터미널과 셸 색상

두 테마 모두 `colors.toml`, 간결한 `shell.toml`, Fastfetch용으로 연을 그린 픽셀 아트 이미지를 포함합니다. Quattro는 앱별 색상을 로컬에서 생성합니다. 두 Omarchy 테마를 모두 설치한 뒤 Kitty 그래픽을 지원하는 터미널에서 다음 명령을 실행하면 Night 테마의 연을 표시할 수 있습니다.

```sh
fastfetch --logo-type kitty --logo "$HOME/.config/omarchy/themes/evening-flight-night/kite.png" --logo-width 28
```

[개별 설정 파일](../../ports/)은 Day와 Night가 한 쌍으로 제공됩니다. iTerm2에서는 `.itermcolors` 파일을 가져오세요. Windows Terminal에서는 각 `.json` 객체를 `schemes` 배열에 추가하세요. 그 밖의 터미널에서는 해당 설정에 `.kitty.conf`, `.ghostty.conf` 또는 `.alacritty.toml` 파일을 포함하세요. CSS 파일에서는 `--ef-*` 사용자 지정 속성을 사용할 수 있습니다.

## 검증 및 출처

[Omarchy Quattro](https://github.com/omacom/omarchy/tree/9cf54d3968224fa84cb3e8e8c326b62a0f6f4a6c)의 헤드리스 환경에서 설치와 Day → Night → Day 전환을 테스트했습니다. 테마 선택, 연관 파일 경로, 셸 색상, 템플릿 생성을 확인했으며 실제 하드웨어에서의 영상 재생은 검증하지 않았습니다.

데스크톱에 사용한 그림은 Handkite 시리즈의 작품입니다. 셸 레이아웃은 Oath Awake와 Omarchy를 바탕으로 재구성했습니다. [LICENSE-Omarchy.txt](../../LICENSE-Omarchy.txt)에 명시된 이용 조건은 원본 소프트웨어에 관한 것이며, 그림의 사용을 허가하는 라이선스가 아닙니다.
