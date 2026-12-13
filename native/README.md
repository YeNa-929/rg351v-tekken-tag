# RG351V에서 철권 태그 토너먼트 실행하기

## [RG351V 완성본 다운로드 · ROM 제외](https://github.com/YeNa-929/rg351v-tekken-tag/raw/refs/heads/main/tekken-tag-native-no-rom.tar.gz)

실기에서 작동을 확인한 원본 백업에서 게임 ROM 한 개만 제외했습니다. NS12-E2M 엔진, EGL 라이브러리, 올 캐릭터 세이브, 키 설정과 원본 로그 및 백업 파일이 포함됩니다. [E2M 프로젝트](https://github.com/AugenKOR/e2m-releases)

1. 게임을 종료하고 기존 설치가 있으면 설정과 세이브를 먼저 백업하세요. 압축을 풀면 같은 경로의 파일이 덮어써집니다.
2. 다운로드한 파일을 SFTP로 기기의 `/storage/`에 복사하고 기기 SSH에서 아래 명령을 실행하세요. 실행 권한과 심볼릭 링크가 유지됩니다.

~~~sh
tar -xzf /storage/tekken-tag-native-no-rom.tar.gz -C /storage
~~~

3. 호환되는 **tektagtuc1.zip**을 압축 그대로 `/storage/ttt/ns12-native/tektagtuc1.zip`에 넣으세요.
4. 게임 목록을 갱신하고 **Ports → Tekken Tag Tournament (Native)** 를 실행하세요. 종료하려면 **Select + Start**를 함께 누르고 둘 다 뗀 뒤 2초 안에 한 번 더 누르세요.

위 압축본을 설치했다면 아래 개별 파일 설치 과정은 건너뛰세요.

ROCKNIX의 Ports 메뉴에서 NS12-E2M을 실행하는 구성입니다. 원본 기기에서 사용자가 작동을 확인한 백업에서 추렸습니다. 백업 로그에서도 두 번째 종료 입력이 확인됐습니다. 첫 경기 FPS는 이 버전에서 따로 측정하지 않았습니다.

## 설치 전 준비

기존 설치가 잘 작동하면 다시 설치할 필요가 없습니다. 설정을 바꾸기 전에는 게임을 종료하고 기기의 `/storage/ttt/ns12-native` 폴더와 Ports 실행 스크립트를 PC에 백업하세요.

1. GitHub의 **Code → Download ZIP**을 눌러 PC에 압축을 풉니다.
2. 본인이 사용할 권한이 있는 아래 세 파일을 준비합니다. 기존 개인 백업이 있다면 아래와 같은 경로에서 꺼낼 수 있습니다. ZIP 안의 게임 파일은 압축을 유지하세요.
3. SSH로 접속한 기기에서 아래 명령으로 폴더를 만듭니다.

~~~sh
mkdir -p /storage/ttt/ns12-native/mali-test-v2 /storage/roms/ports
~~~

| 별도 준비 파일 | 기기에서 파일이 있어야 하는 위치 |
|---|---|
| ARM32 NS12-E2M 엔진 | `/storage/ttt/ns12-native/ns12-e2m` |
| 호환 EGL 라이브러리 | `/storage/ttt/ns12-native/mali-test-v2/libEGL.so.1` |
| 엔진에 맞는 게임 세트 | `/storage/ttt/ns12-native/tektagtuc1.zip` |

일반 MAME ROM의 파일명만 바꾸면 내부 파일 구성이 다를 수 있습니다. 엔진 관련 참고 자료는 [무적풍화륜 가이드](https://cafe.naver.com/moopung/361621)에서 확인하세요.

## 올 캐릭터 세이브

[tektagtuc1.eeprom](ttt/ns12-native/rg351v-native/saves/tektagtuc1.eeprom)은 사용자가 올 캐릭터 세이브로 제공한 실기 백업의 활성 파일입니다. 아래 폴더 복사 과정에 포함됩니다.

- 기존 진행 상황을 유지하려면 복사할 때 같은 이름의 EEPROM 파일을 건너뛰세요.
- 세이브만 적용하려면 게임을 종료하고 기존 파일을 PC에 백업한 후 기기의 `/storage/ttt/ns12-native/rg351v-native/saves/tektagtuc1.eeprom`을 위 파일로 교체하세요. 다시 실행해 캐릭터 선택 화면에서 확인하세요.

## 기기로 복사하고 실행하기

1. SFTP로 기기에 접속합니다. PC에서 압축을 푼 **native 안의 ttt와 roms 폴더**를 기기 **/storage/** 안으로 복사하고 기존 폴더와 병합합니다. 기존 설정을 유지하려면 같은 이름의 cfg 파일은 덮어쓰지 마세요.
2. 기기의 SSH 터미널에서 다음을 실행합니다. Windows에서 빠질 수 있는 심볼릭 링크도 기기에서 만듭니다.

~~~sh
cd /storage/ttt/ns12-native || exit 1
chmod +x ns12-e2m rg351v-native/launch.sh "/storage/roms/ports/Tekken Tag Tournament (Native).sh"
if [ ! -e mali-test-v2/libEGL.so ]; then
  ln -s libEGL.so.1 mali-test-v2/libEGL.so
fi
~~~

3. 게임 목록을 갱신하거나 기기를 재시작합니다. **Ports → Tekken Tag Tournament (Native)** 를 선택합니다. 실행 중에는 화면을 게임이 직접 사용하고 종료하면 메뉴가 복원됩니다.

## 조작과 화면 설정

- **종료**는 Select와 Start를 같이 누른 후 두 버튼을 모두 떼고, 첫 입력부터 **2초 안에** 다시 함께 누릅니다.
- 방향키는 HAT 0을 사용합니다. [기기 버튼 설정](ttt/ns12-native/rg351v-native/1209_3100.cfg)의 입력 번호는 Select 7, Start 6, A 5, B 0, X 2, Y 3, L 4, R 1입니다. 게임 내 버튼 순서는 [게임 설정](ttt/ns12-native/rg351v-native/saves/tektagtuc1.cfg)의 bmap0~5에 저장됩니다.
- 화면 상단을 자르는 값은 `rg351v-native/topcrop-pixels`에 들어 있습니다. 기본 16이고 0으로 저장하면 보정이 꺼집니다. 허용 범위는 0~96이며 게임을 다시 실행해야 반영됩니다.
- 프레임 스킵은 0입니다. 개별 파일 폴더에서는 로그와 .bak 파일을 제외했습니다.

## 실행되지 않을 때

SSH에서 아래 명령으로 실행 기록을 확인하세요. ARM32 로더, Mali 라이브러리, Python 3, sway 및 essway 서비스가 있는 ROCKNIX 환경을 전제로 합니다.

~~~sh
cd /storage/ttt/ns12-native/rg351v-native || exit 1
tail -n 30 run.log game.log
journalctl -u rg351v-tekken-native -n 30
~~~

화면이 복구되지 않으면 SSH에서 다음 명령으로 게임을 종료하고 메뉴를 복원하세요.

~~~sh
systemctl stop rg351v-tekken-native.service
systemctl start sway.service essway.service
~~~

