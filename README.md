# RG351V 철권 태그 토너먼트 · ROCKNIX

**[자동 변환 버전 다운로드](https://github.com/YeNa-929/rg351v-tekken-tag/raw/refs/heads/main/tekken-tag-native-no-rom.tar.gz)**

`tektagt.zip`을 이름 변경이나 압축 해제 없이 넣으세요. 실행 엔진, EGL 라이브러리, RG351V 키 설정, 기존 개조판용 올 캐릭터 세이브가 포함됩니다. ROM은 별도로 준비하세요.

## 설치

기존 설정과 세이브가 덮어써지므로 재설치 전에는 백업하세요.

1. 다운로드한 파일을 SFTP로 기기의 `/storage/`에 복사합니다.
2. 기기에 SSH로 접속해 아래 명령을 실행합니다.

   ```sh
   tar -xzf /storage/tekken-tag-native-no-rom.tar.gz -C /storage
   ```

3. 게임 파일을 **`/storage/ttt/ns12-native/tektagt.zip`** 에 넣습니다. 변환용 여유 공간은 100MB 이상을 권장합니다.
4. 게임 목록을 갱신하고 **Ports → Tekken Tag Tournament (Native)** 를 실행합니다.

**종료** — Select + Start를 함께 누르고 둘 다 뗀 뒤, 첫 입력부터 2초 안에 다시 함께 누릅니다.

## 자동 변환

첫 실행 시 ZIP 내부 파일의 크기와 CRC를 확인합니다. 실기 백업과 같은 개조판은 원본을 보존하고 `rg351v-native/converted/tektagtuc1.zip`을 만든 뒤 실행합니다. 다음 실행부터는 검증된 변환본을 재사용합니다.

- 기존 `tektagtuc1.zip`만 있어도 실행됩니다. 두 파일이 모두 있으면 `tektagt.zip`이 우선입니다.
- 표준 TEG2 C1 월드판 두 세트와 TEG3 C1 미국판도 인식하도록 구성했습니다. 다른 개조판이나 일부 파일이 빠진 ZIP은 인식되지 않을 수 있습니다.
- 변환 실패 시 `/storage/ttt/ns12-native/rg351v-native/convert.log`를 확인하세요.

PC에서 개조판 변환 결과 15개 파일이 실기 백업과 일치하는 것을 확인했습니다. 자동 실행과 표준판 구동은 실기에서 추가 확인이 필요합니다.
