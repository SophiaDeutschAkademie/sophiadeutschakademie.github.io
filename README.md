# sophiadeutschakademie.github.io

소피아 독일어학원(Sophia Deutsch Akademie) GitHub Pages의 맨 위 주소 https://sophiadeutschakademie.github.io/ 입니다.

## 이 저장소가 하는 일

- **첫 화면(`index.html`)**: 맨 위 주소로 들어온 사람에게 SODA Lehrwerk, Goethe 모의고사(SODA-Goethe), telc 모의고사(SODA-TELC)로 가는 길을 보여 줍니다.
- **`robots.txt`**: 검색엔진은 도메인 맨 위의 robots.txt만 읽습니다. `/SODA-Lehrwerk/` 같은 하위 저장소 안의 robots.txt는 읽지 않으므로, 수집을 막을 주소(수강생 전용 학습 포탈, SODA-Lehrwerk로 합친 옛 저장소)와 사이트맵 위치를 여기에 적습니다.
- **`sitemap.xml`**: 첫 화면과 SODA-Lehrwerk의 모든 주소(목차, 앱, 공부법 글)를 한 파일에 모았습니다. 네이버 서치어드바이저에는 이 파일 하나만 제출합니다. SODA-Lehrwerk에 공부법 글이나 앱이 추가되면 `SODA-Lehrwerk/sitemap.xml`의 주소를 이 파일에도 옮겨 적습니다.
- **SODA GRAMMATIK의 여는 화면(`SODA-GRAMMATIK-KURS/`)**: SODA GRAMMATIK의 내용은 비공개 저장소 SODA-GRAMMATIK-KURS에 있고, 서버가 학습 포탈에 로그인한 사람에게만 보냅니다. 이 폴더에는 같은 주소(https://sophiadeutschakademie.github.io/SODA-GRAMMATIK-KURS/)로 들어온 사람을 확인하고 서버에서 페이지를 받아 보여 주는 `zugang.js`와, 주소마다 하나씩 있는 빈 html만 있습니다. **내용은 이 저장소에 넣지 않습니다**(누구나 볼 수 있는 저장소입니다). 빈 html은 SODA-GRAMMATIK-KURS의 `server/shell.mjs`로 만듭니다. 빈 html의 제목은 그 페이지의 이름이고, 카카오톡·Teams의 링크 미리보기에 나옵니다. 자세한 것은 그 저장소 README 「서버」에 있습니다.
- **`404.html`**: 없는 주소에 나오는 화면입니다. SODA GRAMMATIK 주소면 여는 화면에 맡깁니다(빈 html을 아직 만들지 않은 새 페이지, 소문자로 적은 주소).
- **사이트 소유 확인**: 네이버 서치어드바이저는 호스트 단위(`https://sophiadeutschakademie.github.io`)로만 등록하므로, 네이버 확인 파일(`naver….html`)이나 확인 태그를 이 저장소에 둡니다. 확인 태그는 `index.html`의 `<!-- site-verification -->` 자리에 넣습니다. 구글 서치 콘솔에는 `https://sophiadeutschakademie.github.io/`(URL 접두어)로 등록했고, 확인은 같은 자리의 태그와 `google5c6ec74f11baa728.html` 두 가지로 합니다. **둘 다 지우지 않습니다**(지우면 등록이 풀립니다).

## 웹 주소로 열기

Settings → Pages → Build and deployment에서 Source가 `Deploy from a branch`, Branch가 `main` / `/ (root)`인지 확인합니다.

글꼴은 `/SODA-Lehrwerk/assets/pretendard.css`를 함께 씁니다. SODA-Lehrwerk 저장소 이름이 바뀌면 이 주소도 고칩니다.
