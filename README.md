# RG351V 철권 태그 토너먼트 · ROCKNIX

**[자동 변환 버전 다운로드](https://github.com/YeNa-929/rg351v-tekken-tag/raw/refs/heads/main/tekken-tag-native-no-rom.tar.gz)**

**RG351V 실기 테스트 완료 · 개조판 기준**

설치 후 `tektagt.zip`을 **파일명 변경이나 압축 해제 없이** 기기의 아래 경로에 넣으세요.

```text
/storage/ttt/ns12-native/tektagt.zip
```

Ports에서 게임을 처음 실행하면 **RG351V가 기기 안에서 ROM을 자동 변환하고 게임을 시작합니다.** PC에서 따로 변환할 필요가 없습니다. 원본 ZIP은 그대로 남고 다음 실행부터는 변환본을 재사용합니다.

배포 파일에는 실행 엔진, EGL 라이브러리, RG351V 키 설정, 기존 개조판용 올 캐릭터 세이브가 포함됩니다. ROM은 별도로 준비하세요.

## 설치

기존 설정과 세이브가 덮어써지므로 재설치 전에는 백업하세요.

1. 다운로드한 파일을 SFTP로 기기의 `/storage/`에 복사합니다.
2. 기기에 SSH로 접속해 아래 명령을 실행합니다.

   ```sh
   tar -xzf /storage/tekken-tag-native-no-rom.tar.gz -C /storage
   ```

3. `tektagt.zip`을 기기의 `/storage/ttt/ns12-native/` 폴더에 그대로 복사합니다. 변환용 여유 공간은 100MB 이상을 권장합니다.
4. 게임 목록을 갱신하고 **Ports → Tekken Tag Tournament (Native)** 를 실행합니다.

**종료** — Select + Start를 함께 누르고 둘 다 뗀 뒤, 첫 입력부터 2초 안에 다시 함께 누릅니다.

## 실기 테스트 결과

RG351V(RK3326)에서 배포 파일을 새로 설치하고 개조판 `tektagt.zip`만 넣어 확인했습니다.

- 첫 실행 시 기기에서 자동 변환한 뒤 게임이 시작되고 화면이 출력됐습니다.
- 원본 ZIP은 변경되지 않았고, 변환본의 내부 파일 15개가 기존 작동본과 모두 일치했습니다.
- 두 번째 실행에서는 다시 변환하지 않고 기존 변환본을 사용했습니다.

## ROM 호환성

- 표준 TEG2 C1 월드판 두 세트와 TEG3 C1 미국판도 인식하도록 구성했지만 실기 구동은 아직 확인하지 않았습니다. 다른 개조판이나 일부 파일이 빠진 ZIP은 인식되지 않을 수 있습니다.
- 기존 `tektagtuc1.zip`만 있어도 실행됩니다. 두 파일이 모두 있으면 `tektagt.zip`이 우선입니다.
- 변환 실패 시 `/storage/ttt/ns12-native/rg351v-native/convert.log`를 확인하세요.
