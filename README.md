# sophiadeutschakademie.github.io

소피아 독일어학원(Sophia Deutsch Akademie) GitHub Pages의 맨 위 주소 https://sophiadeutschakademie.github.io/ 입니다.

## 이 저장소가 하는 일

- **첫 화면(`index.html`)**: 맨 위 주소로 들어온 사람에게 SODA Lehrwerk, 독일어 찾아보기, 독일어 시험 안내와 레벨 테스트, Goethe 모의고사(SODA-Goethe), telc 모의고사(SODA-TELC), TestDaF · DTZ 모의고사로 가는 길을 보여 줍니다. 구글이 검색 결과에 보여 줄 사이트 이름(소피아 독일어학원)도 이 파일의 `WebSite` 데이터에서 읽습니다. 맨 아래 「매일 독일어 한 편」에는 학원 인스타그램과 스레드 링크가, 「독일어 공부 블로그」에는 네이버 블로그 링크(2026.12.28)가 있고, 세 주소를 구조화 데이터의 `sameAs`에 적어 검색엔진이 학원과 계정을 이어서 알아보게 했습니다(2026.12.27). 계정 주소가 바뀌면 두 곳을 함께 고칩니다.
- **`robots.txt`**: 검색엔진은 도메인 맨 위의 robots.txt만 읽습니다. `/SODA-Lehrwerk/` 같은 하위 저장소 안의 robots.txt는 읽지 않으므로, 수집을 막을 주소(수강생 전용 학습 포탈, 옛 화면이 아직 열리는 SODA-SPRECHTRAINING)와 사이트맵 위치를 여기에 적습니다. 지워진 옛 저장소의 주소는 막지 않습니다(아래 「옛 주소 넘기기」).
- **`sitemap.xml`**: 첫 화면과 SODA-Lehrwerk, SODA-Goethe, SODA-TELC의 모든 주소, 독일어 레벨 테스트(`/test/`)를 한 파일에 모았습니다. 네이버 서치어드바이저와 구글 서치 콘솔에는 이 파일 하나만 제출하면 됩니다. **손으로 고치지 않습니다**(아래 「사이트맵과 검색엔진 알림」).
- **SODA GRAMMATIK의 여는 화면(`SODA-GRAMMATIK-KURS/`)**: SODA GRAMMATIK의 내용은 비공개 저장소 SODA-GRAMMATIK-KURS에 있고, 서버가 학습 포탈에 로그인한 사람에게만 보냅니다. 이 폴더에는 같은 주소(https://sophiadeutschakademie.github.io/SODA-GRAMMATIK-KURS/)로 들어온 사람을 확인하고 서버에서 페이지를 받아 보여 주는 `zugang.js`와, 주소마다 하나씩 있는 빈 html만 있습니다. **내용은 이 저장소에 넣지 않습니다**(누구나 볼 수 있는 저장소입니다). 빈 html은 SODA-GRAMMATIK-KURS의 `server/shell.mjs`로 만듭니다. 빈 html의 제목은 그 페이지의 이름이고, 카카오톡·Teams의 링크 미리보기에 나옵니다. 자세한 것은 그 저장소 README 「서버」에 있습니다.
- **`404.html`**: 없는 주소에 나오는 화면입니다. SODA GRAMMATIK 주소면 여는 화면에 맡기고(빈 html을 아직 만들지 않은 새 페이지, 소문자로 적은 주소), 지워진 옛 저장소의 주소와 소문자로 적은 주소(`/soda-lehrwerk/…`)는 새 주소로 넘깁니다. SODA-Lehrwerk 안에서 없는 주소로 들어오면 그 저장소의 `404.html`이 나옵니다.
- **옛 주소 넘기기(`SODA-VP/`, `SODA-PRP/`, `SODA-Lehrwerk-Grammatik/` 등 12개 폴더, 2026.12.28)**: SODA-Lehrwerk로 합치기 전의 저장소는 지워졌지만, 예전에 올린 스레드 글과 북마크에는 그 주소가 남아 있습니다. 폴더마다 새 주소로 넘기는 `index.html` 하나씩만 있습니다. 목록은 `tools/umzug.py`의 `ALT`에 있고, 고친 뒤 `python3 tools/umzug.py`를 실행하면 폴더와 `404.html`의 목록이 함께 바뀝니다.
- **사이트 소유 확인**: 네이버 서치어드바이저는 호스트 단위(`https://sophiadeutschakademie.github.io`)로만 등록하므로, 네이버 확인 파일(`naver….html`)이나 확인 태그를 이 저장소에 둡니다. 확인 태그는 `index.html`의 `<!-- site-verification -->` 자리에 넣습니다. 구글 서치 콘솔에는 `https://sophiadeutschakademie.github.io/`(URL 접두어)로 등록했고, 확인은 같은 자리의 태그와 `google5c6ec74f11baa728.html` 두 가지로 합니다. **둘 다 지우지 않습니다**(지우면 등록이 풀립니다).

## 사이트맵과 검색엔진 알림

GitHub 작업 `.github/workflows/suche.yml`이 날마다 새벽 5시쯤 `tools/suche.py`를 실행합니다.

1. SODA-Lehrwerk, SODA-Goethe, SODA-TELC에 올라가 있는 `sitemap.xml`을 읽어 이 저장소의 `sitemap.xml`을 새로 만듭니다. 한 곳을 읽지 못하면 그곳의 주소는 예전 것을 그대로 둡니다.
2. 새로 생기거나 바뀐 주소를 IndexNow에 알립니다. 한 번 알리면 빙과 네이버 등이 함께 받습니다. 받지 못한 주소는 `tools/offen.txt`에 적어 두었다가 다음 날 다시 알립니다. 구글은 IndexNow를 받지 않고, 서치 콘솔에 제출한 사이트맵을 스스로 읽습니다.

- 바로 실행하기: 이 저장소의 Actions → 「사이트맵과 검색엔진 알림」 → Run workflow. 「모든 주소를 다시 알리기」는 주소를 크게 바꿨을 때만 씁니다.
- 결과는 같은 화면의 실행 기록에 나옵니다(「받음 (200)」이나 「받음 (202)」면 된 것입니다).
- `24a40f91bc8fdc2f637bf34bb5012fe2.txt`는 IndexNow가 이 사이트의 주인이 맞는지 확인하는 파일입니다. **지우지 않습니다.** 누구나 봐도 되는 값입니다.
- 새 저장소를 만들어 검색에 내보낼 때는 그 저장소 맨 위에 `sitemap.xml`을 두고 `tools/suche.py`의 `QUELLEN`과 `robots.txt`에 이름을 적습니다. 페이지가 하나뿐이면 `sitemap.xml`을 만들지 않고 `tools/suche.py`의 `EINZELN`에 주소만 적어도 됩니다(레벨 테스트가 그렇습니다).
- GitHub는 저장소에 두 달 동안 아무 변화가 없으면 날마다 도는 작업을 멈춥니다. 그때는 Actions 화면에서 다시 켭니다.

## 웹 주소로 열기

Settings → Pages → Build and deployment에서 Source가 `Deploy from a branch`, Branch가 `main` / `/ (root)`인지 확인합니다.

글꼴은 `/SODA-Lehrwerk/assets/pretendard.css`를 함께 씁니다. SODA-Lehrwerk 저장소 이름이 바뀌면 이 주소도 고칩니다.
