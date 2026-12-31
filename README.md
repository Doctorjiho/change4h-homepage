# 행복한변화연구소 홈페이지

- `site/` : 방문자에게 보이는 완성본입니다. 이 폴더만 인터넷에 올라갑니다. 직접 고치지 않습니다.
- `src/` : 원본입니다. 글은 `posts.py`, 나머지 페이지는 `content.py`, 모양은 `style.css`에 있습니다.
- `src/Code.gs` : 구글 캘린더, 문의 메일, 드라이브 원고를 연결하는 코드입니다. Google Apps Script에 붙여 넣어 씁니다.
- `netlify.toml` : Netlify가 `site` 폴더를 올리도록 정한 설정입니다.

원본을 고친 뒤 `python3 src/build.py`를 실행하면 `site`가 새로 만들어집니다.
`main`에 저장된 내용이 홈페이지에 반영됩니다.
