# RG351V 철권 태그 토너먼트 · ROCKNIX

**[완성본 다운로드](https://github.com/YeNa-929/rg351v-tekken-tag/raw/refs/heads/main/tekken-tag-native-no-rom.tar.gz)**

실행 엔진, EGL 라이브러리, RG351V 키 설정과 올 캐릭터 세이브가 포함되어 있습니다. 게임 ROM은 별도로 준비하세요.

## 설치

기존 설정과 세이브가 덮어써지므로 재설치 전에는 백업하세요.

1. 다운로드한 파일을 SFTP로 기기의 `/storage/`에 복사합니다.
2. 기기에 SSH로 접속해 아래 명령으로 압축을 풉니다.

   ```sh
   tar -xzf /storage/tekken-tag-native-no-rom.tar.gz -C /storage
   ```

3. 호환되는 `tektagtuc1.zip`을 압축을 풀지 않고 기기의 `/storage/ttt/ns12-native/`에 넣습니다.

## 실행과 종료

- **실행** — 게임 목록을 갱신한 뒤 **Ports → Tekken Tag Tournament (Native)** 를 선택합니다.
- **종료** — **Select + Start**를 함께 누르고 둘 다 뗀 뒤, 첫 입력부터 2초 안에 다시 함께 누릅니다.
