# RG351V 철권 태그 토너먼트 · ROCKNIX

**[실기 작동 확인 버전 설치 및 조작법](native/)**

RG351V(RK3326)에서 사용자가 실행을 확인한 NS12-E2M용 Ports 구성입니다. [올 캐릭터 세이브](native/ttt/ns12-native/rg351v-native/saves/tektagtuc1.eeprom)도 포함했습니다. 게임 종료는 **Select + Start를 두 번** 누르세요. 게임 ROM과 외부 엔진, EGL 라이브러리는 별도로 준비해야 합니다.

## 이전 MAME 빌드 실험

> RG351V 실기에서 빌드하고 비교한 MAME 2010 코어는 [RK3326 실기 결과와 빌드 파일](rk3326/)을 참고하세요. 첫 경기 처리 속도는 기존 14.16 FPS, 전용 13.69 FPS였습니다.

RG351V의 ROCKNIX RK3326 AArch64 환경을 대상으로 합니다. `tektagt.zip`을 검사하고, ROCKNIX의 기존 MAME 패키지에서 Namco System 12 드라이버를 선택해 RetroArch 코어를 빌드합니다. ROM은 사용자가 보유한 파일을 읽기 전용으로 검사합니다.

MAME 전체 빌드와 비교해 포함하는 기판을 줄입니다. 실기 풀스피드 여부는 별도 측정이 필요합니다. CPU 타이밍과 오디오는 상류 MAME 값을 사용합니다.

## ROM 검사

Python 3.11 이상에서 실행합니다. ZIP 내부의 개별 ROM을 크기, CRC32, SHA-1로 검사합니다. 대상은 이 빌드에서 사용하는 MAME 리비전의 World TEG2/VER.C1 set 1 부모 세트입니다.

```sh
python3 ttt.py check /path/to/tektagt.zip
```

## 코어 빌드

ROCKNIX 빌드에 필요한 Linux 호스트 의존성을 먼저 준비합니다. 사용 중인 ROCKNIX와 동일한 릴리스의 툴체인을 쓰는 것이 ABI 호환성에 중요합니다. 이 스크립트는 아래 ROCKNIX 소스와 패키지 리비전을 기준으로 작성했습니다.

```sh
git clone https://github.com/ROCKNIX/distribution.git rocknix
git -C rocknix checkout 19d2594377f2a5bc529918278f33d40edf2c2c62
python3 ttt.py build ./rocknix --output ./dist
```

빌드 중 생성하는 패키지 레시피는 작업이 끝나면 제거합니다. 빌드 캐시는 ROCKNIX 체크아웃에 남습니다.

## RG351V에서 실행

산출물 `namcos12_libretro.so`와 검사한 `tektagt.zip`을 기기의 쓰기 가능한 저장소에 복사합니다. 기존 시스템 코어는 그대로 두고, SSH에서 EmulationStation과 별도로 다음과 같이 실행해 확인합니다. 경로는 복사한 위치에 맞춥니다.

```sh
retroarch -v -L /storage/ttt/namcos12_libretro.so /storage/ttt/tektagt.zip
```

빌드와 RG351V 실기 실행은 미검증 상태입니다. 기존 MAME 코어와 비교하려면 같은 ROM으로 첫 경기까지 진행해 RetroArch FPS 표시와 오디오 끊김을 비교합니다.

- [ROCKNIX RG351V 문서](https://rocknix.org/devices/anbernic/rg351pmv/)
- [ROCKNIX MAME 패키지](https://github.com/ROCKNIX/distribution/tree/19d2594377f2a5bc529918278f33d40edf2c2c62/projects/ROCKNIX/packages/emulators/libretro/mame-lr)
- [빌드에 사용하는 libretro MAME 드라이버와 ROM 정의](https://github.com/libretro/mame/blob/5f5a07748ce5c239c4118463ce8e6473743d4859/src/mame/namco/namcos12.cpp)


