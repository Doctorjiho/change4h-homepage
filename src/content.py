# -*- coding: utf-8 -*-
# 홈페이지에 나오는 글은 모두 이 파일에 있습니다.
COURSES = [
 dict(id='staff', who='staff public', t='전 직원 생성형 AI 업무활용', q='처음 쓰는 직원도, 이미 쓰는 직원도 자기 업무에 맞는 사용법을 찾습니다.', **{'for':'사무·현장 직원 전체'}, h='4시간 또는 8시간',
  c='업무에 맞는 질문 구성, 보고서와 메일 초안, 회의 정리와 자료 요약, 사실·수치·출처·보안 검토', o='내 업무 프롬프트 카드, 보고서 초안, AI 결과 검토 체크리스트'),
 dict(id='manager', who='manager public', t='중간관리자 AI 활용역량', q='팀에 AI를 어디까지 맡길지 기준을 세워야 하는 관리자를 위한 과정입니다.', **{'for':'팀장, 파트장, 예비 관리자'}, h='8시간, 12시간, 16시간',
  c='부서 업무 진단, AI에 맡길 일과 사람이 판단할 일 구분, 팀원 결과물 검토, 현황 관리와 의사결정 자료 작성', o='업무자료 진단표, 부서 AI 활용기준표, 부서 적용계획'),
 dict(id='data', who='staff manager public', t='현황관리·데이터 분석·엑셀', q='흩어진 엑셀 파일을 모으고, AI가 계산한 숫자가 맞는지 확인하는 방법까지 익힙니다.', **{'for':'생산·품질·영업·지원 부서 실무자'}, h='8시간, 12시간, 16시간',
  c='Power Query로 데이터 정리, 피벗 교차검증, AI와 함께 만드는 VBA, 차트와 현황 보고', o='자동 집계 파일, 오류 점검표, 관리 지표와 차트'),
 dict(id='ax', who='staff manager', t='업무 자동화와 AX 프로젝트', q='아이디어에 머물던 자동화를 실제로 돌아가는 작은 결과물로 만듭니다.', **{'for':'AX 담당자, 부서별 개선 리더'}, h='4시간(입문), 8시간(실무), 12시간 이상(프로젝트)',
  c='과제 선정과 정의, AI·규칙·사람의 역할 나누기, 핵심 기능 먼저 만들기, 예외 상황 시험, 업무용 웹앱 제작', o='과제 정의서, 동작하는 자동화 결과물 또는 웹앱, 운영 점검표'),
 dict(id='hr', who='hr', t='HR·HRD 업무혁신', q='인사와 교육 업무의 언어를 아는 강사가 HR 실무 자료로 진행합니다.', **{'for':'인사·교육 담당자'}, h='2시간(세미나), 4시간(워크숍), 8시간(실무)',
  c='직무기술서와 역량모델 작성, 교육 요구 분석과 과정 설계, 경력개발계획(CDP), 평가 문항과 설문 분석', o='직무기술서 초안, 역량모델, 교육과정 설계안'),
 dict(id='culture', who='manager hr public', t='조직문화와 변화관리', q='AI를 도입했지만 일하는 방식은 그대로인 조직에 맞는 과정입니다.', **{'for':'경영진, 리더, 조직문화 담당자'}, h='4시간, 8시간(워크숍)',
  c='조직문화 진단, AI 시대 리더의 역할, 변화 저항 다루기, 실행 과제와 정착 점검', o='우리 조직 진단 결과, 실행 과제, 90일 점검 계획'),
 dict(id='sales', who='staff', t='영업·마케팅 AI 활용', q='고객의 말을 읽고, 제안의 근거를 찾고, 다음 행동을 정합니다.', **{'for':'영업, 마케팅, 고객서비스 담당자'}, h='4시간, 6시간, 8시간',
  c='고객·시장 조사, 고객의 소리(VOC) 분석, 제안서와 콘텐츠 초안, 상담 대응 시나리오', o='고객 분석표, 제안서 초안, 고객 대응 프롬프트'),
]
HIST = [
 ('제약·의료',[('씨젠의료재단',['2019','20–21','2022','2023','2024','2026']),('삼아제약',['2025','2026'])]),
 ('공공·협회',[('국립공원공단',['20–21','2022','2023','2025','2026']),('제주개발공사',['20–21','2022']),('메인비즈협회',['2025','2026'])]),
 ('자동차부품·제조',[('성우하이텍',['2019','20–21','2022']),('넥센',['2025','2026']),('화승R&amp;A',['2025','2026']),('파나시아',['2025','2026']),('에스텍',['2025','2026'])]),
 ('방송·통신',[('딜라이브',['2022','2024','2025'])]),
]
CLIENTS = [
 ('자동차·부품','성우하이텍, 넥센, 화승R&amp;A, 오리엔트정공, 쉐보레'),
 ('제조·건설','삼성전자, 삼성엔지니어링, 한솔홈데코, 덕산하이메탈, 파나시아, 에스텍, 세인블루텍'),
 ('제약·의료·헬스케어','씨젠의료재단, 세라젬, 동아쏘시오, 보령제약, 삼아제약, 한국먼디파머, Thermo Fisher'),
 ('공공기관','국립공원공단, 한국교통안전공단, 제주개발공사, 제주관광공사, 부산테크노파크'),
 ('협회·조합','메인비즈협회, 한국표준협회, 한국자동차환경협회, 한국스마트이모빌리티협회, 울산금형산업협동조합, 부산버스운송공제조합'),
 ('호텔·관광','SK핀크스, 제주신화월드, 한화리조트 제주, 프레이저 플레이스 남대문 서울'),
 ('식품·유통·물류','OB맥주, 하림그룹, 동원F&amp;B, 한진'),
 ('방송·통신','딜라이브, LG유플러스'),
 ('대학·교육기관','경기대학교, 제주대학교, 한국기술교육대학교, 인재육성아카데미, 그레이트피플컨설팅'),
]
RECENT = '2026년에는 세라젬, 덕산하이메탈, 파나시아, 국립공원공단, 한국교통안전공단 등 20여 곳에서 생성형 AI 교육과 교재 개발을 진행했습니다.'
CASES = [
 ('세라젬 · 2026','아이디어를 실제 업무 과제로 바꾼 AX 프로젝트 교육','AI로 개선하고 싶은 일은 많지만 어디서부터 만들지 정하기 어려움','과제를 한 문장으로 정의하고 AI, 정해진 규칙, 사람이 맡을 부분을 구분. 가장 작은 기능부터 만들어 예외 상황까지 시험','과제 정의서와 직접 시험해 본 최소 기능 결과물'),
 ('국립공원공단 · 2020–2026','문서 작성 교육에서 AI 전략과 실무까지','공공기관 문서 기준을 지키면서 새로운 업무 도구를 받아들여야 함','비즈니스 문서, 지질공원 해설 교육을 거쳐 2025년 AI 전략, 2026년 관리자·실무자 AI 과정으로 확장','관리자와 실무자의 역할에 맞춘 단계별 교육'),
 ('덕산하이메탈 · 2026','AI가 만든 숫자를 검증하는 엑셀 교육','데이터 정리에 시간이 많이 들고 AI 계산 결과를 그대로 믿기 어려움','보안을 고려해 가상 데이터로 실습 교재를 개발. Power Query로 정리하고 피벗으로 교차검증한 뒤 VBA로 자동화','업무에 맞춘 실습 교재와 검증 절차'),
 ('프레이저 플레이스 남대문 서울 · 2026','고객의 말에서 다음 서비스를 찾는 교육','고객 요청과 후기는 쌓이지만 현장의 행동으로 이어지지 않음','고객 요청과 의견을 AI로 분류하고 드러나지 않은 요구를 해석해 서비스 행동으로 연결','현장에서 쓰는 분석 프롬프트와 서비스 실행안'),
 ('한솔홈데코 · 2024','직무분석에서 시작한 교육체계','직무별로 필요한 역량과 교육의 연결이 필요함','NCS 책임컨설턴트로 직무분석과 역량모델링을 하고, 리더십·영업마케팅 과정 설계와 ChatGPT 교육을 연결','역량모델과 직무에 맞춘 교육과정'),
]
FAQ = [
 ('AI를 거의 써 보지 않은 직원도 참여할 수 있나요?','네. 사전에 활용 수준을 확인해 과제 난이도를 나눕니다. 수준 차이가 크면 입문반과 심화반으로 나누는 편이 좋습니다.'),
 ('회사 자료로 실습해도 안전한가요?','고객 정보나 기밀 자료는 입력하지 않는 것이 원칙입니다. 회사 업무와 구조가 같은 가상 자료를 만들어 실습하고, 사내 보안 기준과 허용된 AI 도구에 맞춰 진행합니다.'),
 ('교육 비용은 어떻게 정해지나요?','대상, 시간, 인원, 실습 자료를 새로 개발하는 범위에 따라 달라집니다. 문의에 이 내용을 적어 주시면 견적을 함께 보내드립니다.'),
 ('고용보험 환급이 되나요?','과정과 훈련기관의 인정 여부에 따라 다릅니다. 환급이 필요하시면 문의할 때 알려 주세요. 함께할 훈련기관을 통해 가능한지 먼저 확인하겠습니다.'),
 ('온라인이나 지방에서도 가능한가요?','전국으로 출강합니다. 실습이 많은 과정은 대면을 권하지만, 특강과 후속 점검은 온라인으로도 진행할 수 있습니다.'),
 ('달력에 비어 있는 날이면 바로 확정되나요?','아닙니다. 달력의 빈 날은 문의할 수 있는 날입니다. 이동과 준비 일정을 확인한 뒤 회신드리고, 서로 확인하면 확정됩니다.'),
]
D1 = '<a href="https://www.businesskorea.co.kr/news/articleView.html?idxno=282584">데이원컴퍼니 DAY1 AX, AI 기업교육 OUTLOOK 2027 관련 보도(2026.12)</a>'
D2 = '<a href="https://zdnet.co.kr/view/?no=20261217235921">팀스파르타 HRD·AX 커넥티드 2027 관련 보도(2026.12)</a>'
TRENDS = [
 ('강의 한 개보다 업무 하나','기업교육 업계는 2027년 AI 교육의 기본 단위가 ‘강의’에서 ‘업무’로 옮겨 간다고 봅니다. 도구 기능을 두루 배우기보다, 특정 업무를 정의해 AI에 맡기고 결과를 검증하는 능력이 중요해집니다.','부서마다 반복해서 시간이 드는 업무를 두세 개만 골라 보세요. 교육 과제는 거기서 나옵니다.',D1),
 ('질문하는 법에서 맡기는 법으로','한 교육기업의 발표에 따르면 AI 개발·에이전트 과정이 2026년 1분기 10개에서 3분기 49개로 늘었습니다. 여러 단계를 AI가 이어서 처리하는 만큼, 어디까지 맡기고 어디서 사람이 멈춰 확인할지 정하는 일이 함께 필요합니다.','자동화할 업무마다 최종 확인하는 사람과 멈춰야 할 조건을 먼저 정해 두세요.',D2),
 ('수료율보다 교육 뒤 90일','교육 성과를 보는 기준도 수료율에서 현업 정착과 투자 효과로 옮겨 가고 있습니다. 교육 당일 만족도만으로는 업무가 달라졌는지 알기 어렵습니다.','교육 전에 작업 시간이나 오류 건수처럼 비교할 지표 하나를 재어 두고, 30일과 90일 뒤에 다시 확인하세요.',D1),
 ('AI 기본법, 활용 기준이 필요한 때','AI 기본법이 2026년 1월 22일 시행되었습니다. 과태료에는 유예기간이 있지만 AI 사업자의 고지·표시 의무는 이미 시행 중입니다. AI를 업무에 쓰기만 하는 회사도 고객에게 AI 결과물을 제공한다면 해당 여부를 살펴보는 것이 좋습니다.','사내 AI 사용 범위, 입력하면 안 되는 자료, 결과 검토 책임자를 한 장으로 정리하세요. 법 적용 여부는 전문가와 확인하시기 바랍니다.','<a href="https://www.kim-yoon.com/insights/360">AI 기본법 해설(법률 자료)</a>, <a href="https://datalaw.kr/posts/ai-basic-law-business-duties/">사업자 의무 정리</a>'),
 ('정부의 AI 훈련 투자도 확대','고용노동부는 2027년 예산안에서 K-디지털 트레이닝 예산을 5,213억 원에서 6,089억 원으로, AI 훈련 인원을 1만 명에서 2만 명으로 늘리는 계획을 내놓았습니다. 정부안 기준이며 확정 예산은 다를 수 있습니다.','재직자 대상 지원은 별도 사업인 경우가 많습니다. 연초 공고 일정을 미리 확인해 두세요.','<a href="https://www.mt.co.kr/economy/2026/09/01/2026090109532447465">머니투데이(2026.9.1)</a>'),
]
from details import DETAILS
def pick(i, title, q):
    c = next(c for c in COURSES if c['id']==i)
    return f'<div><h3>{q}</h3><div><p>{title}</p><a class="pick" href="{DETAILS[i]["slug"]}.html">{c["t"]} 보기</a></div></div>'
HOME = f'''<section class="hero"><div class="wrap"><div class="say"><h1>AI 교육이 끝난 <span style="white-space:nowrap">다음 날,</span> 업무가 달라지도록</h1>
<p class="lead">업종과 직무의 실제 과제로 실습합니다. 참가자는 자기 업무에 바로 쓸 결과물을 들고 돌아갑니다.</p>
<div class="btns"><a class="btn" href="contact.html#form">교육 문의하기</a><a class="btn line" href="contact.html#schedule">가능한 날짜 보기</a></div></div>
<figure><img src="img/parkjiho.jpg" width="900" height="1124" alt="행복한변화연구소 박지호 소장" fetchpriority="high"></figure></div></section>
<section class="facts" aria-label="주요 이력"><div class="wrap"><ul>
<li><b>20여 곳</b><span>2026년 AI 교육·교재 개발을 함께한 기관</span></li><li><b>2012년부터</b><span>기업·공공기관 교육과 컨설팅</span></li><li><b>경영학 박사</b><span>경기대 AI·컴퓨터공학부 산학협력 겸직교수</span></li><li><b>공저자</b><span>『조직문화 트렌드』 2026, 2027</span></li></ul></div></section>
<section class="band"><div class="wrap two"><div><h2>우리 조직도 이런 상황인가요?</h2><p class="lead">교육 담당자에게 자주 듣는 고민과 맞는 과정입니다.</p></div><div class="rows">
{pick('staff','같은 업무라도 쓰는 사람과 쓰지 않는 사람의 차이가 커집니다. 각자의 반복 업무를 골라 실습하면 첫 활용이 쉬워집니다.','“AI 도구는 도입했는데 쓰는 사람만 씁니다.”')}
{pick('data','빠르게 나온 결과일수록 검증이 필요합니다. 숫자와 출처를 확인하는 절차까지 함께 익힙니다.','“AI가 만든 결과를 믿고 써도 될지 불안합니다.”')}
{pick('ax','한 번에 크게 만들기보다 업무 하나를 골라 작게 만들고 시험합니다. 부서가 직접 운영할 수 있는 크기로 시작합니다.','“AX를 하라는데 무엇부터 해야 할지 모르겠습니다.”')}
</div></div></section>
<section class="band tint"><div class="wrap"><h2>AI가 할 일과 사람이 판단할 일을 나눕니다</h2><p class="lead">모든 과정에서 지키는 원칙입니다. AI는 초안과 정리를 맡고, 사실과 책임은 사람이 확인합니다.</p>
<ol class="lanes"><li class="man"><i>사람</i><b>업무를 고릅니다</b><p>사전에 업무와 활용 수준을 확인하고, 효과가 큰 과제를 정합니다.</p></li><li class="ai"><i>AI와 함께</i><b>초안을 만듭니다</b><p>업종에 맞춘 자료로 분석, 문서, 자동화 결과물을 만듭니다.</p></li><li class="man"><i>사람</i><b>검토하고 결정합니다</b><p>사실, 수치, 출처, 누락, 보안을 점검하고 최종 판단합니다.</p></li><li class="ai"><i>AI와 함께</i><b>업무에 정착시킵니다</b><p>잘된 방법을 프롬프트와 점검표로 남겨 동료와 함께 씁니다.</p></li></ol></div></section>
<section class="band"><div class="wrap two"><div><h2>대표 교육과정</h2><p class="lead">시간과 난이도, 실습 과제는 조직에 맞게 바꿉니다.</p><a class="more" href="programs.html">교육과정 모두 보기</a></div><div class="rows">
{''.join(f'<div><h3>{c["t"]}<span class="meta">{c["h"]}</span></h3><div><p>{c["o"]}</p><a class="pick" href="{DETAILS[c["id"]]["slug"]}.html">시간표와 실습 보기</a></div></div>' for c in COURSES[:5])}
</div></div></section>
<section class="band tint"><div class="wrap"><h2>한 번의 강의로 끝나지 않은 고객들</h2><p class="lead">두 해 이상 교육이나 컨설팅을 함께한 고객을 업종별로 묶었습니다. 점은 진행한 해를 뜻합니다.</p>{{{{HIST}}}}<a class="more" href="results.html">사례와 업종별 고객 보기</a></div></section>
<section class="band"><div class="wrap"><h2>교육 현장에서 나온 질문에 답합니다</h2><div style="margin-top:36px">{{{{POSTS}}}}</div><a class="more" href="posts.html">현장 글 모두 보기</a></div></section>
<section class="band wine"><div class="wrap"><h2>2027년, AI 교육은 이렇게 바뀝니다</h2><div class="three"><div><h3>업무 하나를 끝까지</h3><p>도구 기능 소개보다 업무를 정의하고 맡기고 검증하는 능력이 중심이 됩니다.</p></div><div><h3>에이전트에게 맡기는 기준</h3><p>여러 단계를 AI가 처리할수록 사람이 확인할 지점을 먼저 정해야 합니다.</p></div><div><h3>교육 뒤 90일까지</h3><p>수료율 대신 현업에서 계속 쓰는지, 무엇이 줄었는지를 봅니다.</p></div></div><div class="btns"><a class="btn line" href="insights.html">근거와 준비할 일 보기</a></div></div></section>
<section class="band"><div class="wrap book"><div><h2>강의 가능한 날짜를 먼저 확인하세요</h2><p class="lead">문의할 수 있는 날짜를 달력에 표시합니다. 날짜를 누르면 희망일이 담긴 문의 화면으로 이동합니다.</p><div class="contact"><a href="mailto:again516@naver.com">again516@naver.com</a></div></div><div class="cal" id="cal"><p>달력을 보려면 자바스크립트를 켜 주세요. 메일로도 일정을 확인하실 수 있습니다.</p></div></div></section>
<section class="band tint"><div class="wrap work"><img src="img/book-change.jpg" width="560" height="840" loading="lazy" alt="『변화가 성과로 남는 조직』 표지"><div><h2>기업 교육 현장을 안에서 겪은 강사</h2><p class="lead">박지호 소장은 GSK 교육팀장, 현대모비스 글로벌인재개발실을 거쳐 2012년부터 행복한변화연구소를 운영하고 있습니다. 교육을 의뢰하는 쪽과 진행하는 쪽을 모두 경험했습니다.</p><p class="lead">AI·AX 시대에 진단에서 실행, 성과, 정착까지 조직을 바꾸는 방법을 담은 『변화가 성과로 남는 조직』을 2027년 1월 출간합니다.</p><a class="more" href="about.html">소장 소개 보기</a></div></div></section>
<section class="band"><div class="wrap two"><div><h2>자주 묻는 질문</h2></div><div>{{{{FAQ}}}}</div></div></section>
<section class="band tint"><div class="wrap two"><div><h2>개인을 위한 논문·출간 코칭</h2></div><div><p class="lead" style="margin-top:0">박사 논문을 쓰는 연구자와 첫 책을 준비하는 전문가를 위한 1:1 코칭도 진행합니다. 대신 쓰지 않고 끝까지 직접 완성하도록 돕습니다.</p><a class="more" href="coaching.html">논문·출간 코칭 보기</a></div></div></section>'''
PROGRAMS = '''<section class="band"><div class="wrap"><h2>누구를 위한 교육인가요?</h2><div class="chips" role="group" aria-label="대상별 과정 보기"><button type="button" data-who="all" aria-pressed="true">전체</button><button type="button" data-who="staff" aria-pressed="false">직원·실무자</button><button type="button" data-who="manager" aria-pressed="false">관리자·리더</button><button type="button" data-who="hr" aria-pressed="false">HR·교육 담당</button><button type="button" data-who="public" aria-pressed="false">공공기관</button></div><div style="margin-top:44px">{{COURSES}}</div></div></section>
<section class="band tint"><div class="wrap two"><div><h2>8시간 과정은 이렇게 흘러갑니다</h2><p class="lead">오전에 기준을 세우고 오후에는 자기 업무로 실습합니다.</p></div><table class="time"><tbody><tr><th scope="row">1~2교시</th><td>업무에 쓰는 생성형 AI의 원리와 한계</td><td>업종 사례, 보안 기준</td></tr><tr><th scope="row">3~4교시</th><td>좋은 요청의 구조와 검토 기준</td><td>같은 과제를 여러 방식으로 비교</td></tr><tr><th scope="row">5~7교시</th><td>직무별 실습 과제 수행</td><td>개인 업무 결과물 제작과 개별 코칭</td></tr><tr><th scope="row">8교시</th><td>결과 공유와 적용 계획</td><td>동료 검토, 점검표 정리</td></tr></tbody></table></div></section>
<section class="band"><div class="wrap"><h2>한 가지 주제를 깊게 다루는 4시간</h2><div class="three" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,235px),1fr))"><div><h3>AI 딥리서치</h3><p>AI가 찾은 자료를 실제 보고서에 써도 될까? 출처를 확인하고 근거를 연결합니다.</p></div><div><h3>AI 데이터 검증</h3><p>AI가 만든 숫자는 맞을까? 다른 방법으로 다시 계산해 오류를 찾습니다.</p></div><div><h3>업무 오케스트레이션</h3><p>어디까지 AI에 맡길까? 단계를 나누고 사람이 확인할 지점을 정합니다.</p></div><div><h3>내 업무 웹앱 만들기</h3><p>반복 업무를 처리하는 작은 웹앱을 코딩 경험 없이 만들어 봅니다.</p></div></div><p class="lead" style="margin-top:48px">NCS 기반 직무분석, 역량모델링, 교육체계 수립 컨설팅과 호텔·서비스 현장, 연구·논문, 취업 분야 AI 과정도 상담할 수 있습니다.</p></div></section>'''
def cv(rows): return '<ul class="cv">'+''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a,b in rows)+'</ul>'
BOOKS = [
 ('조직문화 트렌드 2027','AI를 도입한 조직이 개인의 생산성을 조직의 변화로 잇는 방법','2026년 10월, 공저, 플랜비디자인','https://www.yes24.com/product/goods/196822138'),
 ('조직문화 트렌드 2026','위기 속에서 다시 쓰는 조직문화의 방향','2025년 11월, 공저, 플랜비디자인','https://www.yes24.com/product/goods/167455622'),
 ('매번 하던 설명, 책으로 씁니다','AI와 함께 첫 장과 목차를 완성하는 기업현장교사의 50일 책 쓰기','2027년 1월, 전자책, 유페이퍼','https://doctorj.upaper.kr/content/1239455'),
 ('알겠죠? 대신 할 말','신입을 가르치는 사람의 현장 소통법','2027년 1월, 전자책, 유페이퍼','https://doctorj.upaper.kr/content/1239200'),
 ('왜 우리 회사는 가르쳐도 남지 않을까','일학습병행 우수사례에서 찾은 현장훈련의 구조와 체크리스트','2027년 1월, 전자책, 유페이퍼','https://doctorj.upaper.kr/content/1238881'),
 ('뽑히는 나, 고르는 회사','2027 취준생을 위한 채용공고·조직문화·첫 직장 선택법','2026년 12월, 전자책, 부크크','https://bookk.co.kr/bookStore/6b1123b12af6d36c1c88f8f6'),
 ('NCS 합격설명서','질문과 답으로 풀어 쓴 NCS와 능력중심채용 안내서','2015년 9월, 공저, 박문각, 절판','https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=64015804'),
]
def books(): return ''.join(f'<div><h3><a href="{u}" target="_blank" rel="noopener">{t}</a><span class="meta">{m}</span></h3><p>{d}</p></div>' for t,d,m,u in BOOKS)
ABOUT = f'''<section class="hero"><div class="wrap"><div class="say"><h1>교육을 업무의 변화로 잇는 사람, 박지호</h1><p class="lead">행복한변화연구소 소장. 기업의 인재개발 현장과 대학, 컨설팅을 거치며 사람과 조직이 일하는 방식을 연구해 왔습니다. 지금은 생성형 AI를 실제 업무에 연결하는 교육에 집중합니다.</p></div><figure><img src="img/parkjiho.jpg" width="900" height="1124" alt="박지호 소장"></figure></div></section>
<section class="band"><div class="wrap two"><div><h2>기술보다 업무를 먼저 봅니다</h2></div><div><p>같은 AI 도구라도 영업 담당자와 품질 담당자에게 필요한 사용법은 다릅니다. 그래서 교육을 준비할 때 도구 목록보다 업무 목록을 먼저 봅니다. 어디에 시간이 많이 들고, 어떤 실수가 위험하고, 누가 마지막에 책임지는지를 확인합니다.</p><p style="margin-top:16px">기업 교육팀과 인재개발 부서에서 일한 경험을 바탕으로, 교육장에서 배운 내용이 업무로 이어지는지를 모든 과정의 기준으로 삼습니다.</p></div></div></section>
<section class="band tint"><div class="wrap two"><h2>경력과 학력</h2><div class="stack3"><div><h3>현재</h3>{cv([('2012~','행복한변화연구소 소장'),('2025~','경기대학교 AI·컴퓨터공학부 산학협력 겸직교수'),('2014~','한국기술교육대학교 능력개발교육원 강사'),('현재','한국표준협회 전문위원')])}</div>
<div><h3>주요 경력</h3>{cv([('2023~2026','서울벤처대학원대학교 융합산업학과 겸임교수'),('2012','현대모비스 글로벌인재개발실'),('2011~2012','동아제약 영업본부 영업교육팀 부장(파견)'),('2002~2012','GSK GBU 교육팀장'),('2000~2002','엑스퍼트컨설팅 컨설턴트'),('1999~2000','동아건설산업 인재개발원')])}</div>
<div><h3>학력과 자격</h3>{cv([('박사','서울벤처대학원대학교 경영학'),('석사','중앙대학교 경영학(인사·조직·전략)'),('학사','서울대학교 농산업교육학과(산업인력개발)'),('2023','NCS 기업활용 컨설팅 우수컨설턴트'),('자격','직업능력개발훈련교사 3급, 중등학교 정교사 2급')])}</div></div></div></section>
<section class="band"><div class="wrap work"><img src="img/book-change.jpg" width="560" height="840" loading="lazy" alt="『변화가 성과로 남는 조직』 표지"><div><h2>변화가 성과로 남는 조직</h2><p class="lead">AI·AX 시대, 진단에서 실행·성과·정착까지 조직을 바꾸는 법을 담았습니다.</p><p class="small" style="margin-top:16px">2027년 1월 출간, 작가와</p></div></div></section>
<section class="band tint" id="books"><div class="wrap two"><div><h2>저서</h2><p class="lead">조직문화, 현장 교육, 취업, 책 쓰기를 다룹니다. 제목을 누르면 서점으로 이동합니다.</p></div><div class="rows books">{books()}</div></div></section>'''
CONTACT = '''<section class="page"><div class="wrap"><h1>일정 확인과 문의</h1><p class="lead">달력에서 희망일을 고르면 문의서에 자동으로 들어갑니다. 급한 일정은 문의 내용에 적어 주세요.</p><div class="contact"><a href="mailto:again516@naver.com">again516@naver.com</a></div></div></section>
<section class="band"><div class="wrap book"><div id="schedule"><h2>가능한 날짜</h2><p class="lead" style="margin-bottom:24px">빈 날짜는 문의할 수 있는 날이며, 회신으로 서로 확인한 뒤 확정됩니다.</p><div class="cal" id="cal"><p>달력을 보려면 자바스크립트를 켜 주세요. 메일로도 일정을 확인하실 수 있습니다.</p></div><p id="picked" class="small" role="status" style="margin-top:12px"></p></div>
<div id="form"><h2>문의하기</h2><p class="lead" style="margin-bottom:24px">별표가 있는 항목만 적으셔도 됩니다.</p><form id="ask" name="inquiry" method="POST" data-netlify="true" netlify-honeypot="web" novalidate><input type="hidden" name="form-name" value="inquiry"><input type="hidden" name="subject" data-remove-prefix value="[홈페이지 문의] 새 문의가 접수되었습니다">
<label>이름 *<input id="f-name" name="name" autocomplete="name" required maxlength="50"></label><label>회사·기관 *<input id="f-org" name="org" autocomplete="organization" placeholder="개인이면 ‘개인’" required maxlength="100"></label>
<label>이메일 *<input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required maxlength="120"></label><label>연락처<input id="f-tel" name="tel" type="tel" autocomplete="tel" maxlength="40"></label>
<label class="full">관심 분야<select id="f-course" name="course"><option>아직 정하지 않았습니다</option>{{OPTS}}<option data-id="thesis">박사 논문 코칭</option><option data-id="book">집필·출간 코칭</option><option>컨설팅·기타</option></select></label>
<label>희망일<input id="f-date" name="date" placeholder="달력에서 고르거나 직접 입력" maxlength="60"></label><label>인원·시간<input id="f-size" name="size" placeholder="예: 30명, 8시간" maxlength="100"></label>
<label class="full">문의 내용 *<textarea id="f-text" name="text" required maxlength="4000" placeholder="교육은 대상과 해결하고 싶은 업무를, 코칭은 현재 단계와 막힌 부분을 적어 주세요."></textarea></label>
<div class="trap" aria-hidden="true"><label>웹사이트<input id="f-web" name="web" tabindex="-1" autocomplete="off"></label></div>
<label class="full agree"><input id="f-ok" name="agree" value="개인정보 수집·이용 동의" type="checkbox" required><span>문의 답변을 위해 이름, 소속, 이메일, 연락처(선택)를 수집하고 1년간 보관하는 데 동의합니다. 동의하지 않으면 온라인 문의를 접수할 수 없습니다. <a href="privacy.html">개인정보처리방침</a></span></label>
<div class="full"><button class="btn" id="send" type="submit">문의 보내기</button></div><p id="msg" class="full" role="status"></p>
<div id="copybox" class="full" hidden><label>문의 내용 복사<textarea id="copytext" readonly></textarea></label><button class="btn line" id="copy" type="button" style="margin-top:10px">내용 복사하기</button></div></form></div></div></section>'''
PRIVACY = '''<section class="band prose"><div class="wrap"><h1>개인정보처리방침</h1><p class="lead">행복한변화연구소(이하 연구소)는 교육·코칭 문의에 답하는 데 필요한 정보만 받습니다.</p>
<h2>수집하는 항목과 목적</h2><ul><li>필수: 이름, 회사·기관, 이메일, 문의 내용</li><li>선택: 연락처, 희망일, 인원·시간</li><li>목적: 교육·코칭 문의 확인, 회신, 일정 협의와 견적 안내</li></ul>
<h2>보유 기간</h2><p>문의를 받은 날부터 1년간 보관한 뒤 삭제합니다. 계약으로 이어진 경우에는 관련 법령에서 정한 기간 동안 보관합니다.</p>
<h2>제3자 제공</h2><p>받은 정보를 다른 곳에 제공하지 않습니다. 법령에 따른 요청이 있는 경우는 예외입니다.</p>
<h2>처리에 이용하는 서비스</h2><ul><li>Netlify, Inc.(미국): 홈페이지 운영과 온라인 문의 접수. ‘문의 보내기’를 누르는 시점에 입력한 항목이 암호화된 통신으로 미국 서버에 전송되어 보관됩니다.</li><li>네이버 메일: 문의 메일 수신과 보관</li></ul><p>국외 처리를 원하지 않으시면 again516@naver.com으로 직접 메일을 보내 주세요.</p>
<h2>파기 방법</h2><p>보유 기간이 끝나면 문의 접수함, 메일함과 휴지통에서 삭제해 복구할 수 없게 합니다.</p>
<h2>정보주체의 권리</h2><p>언제든지 본인의 정보를 열람, 정정, 삭제하거나 처리 정지를 요청할 수 있습니다. 아래 연락처로 알려 주시면 지체 없이 처리합니다.</p>
<h2>안전성 확보와 쿠키</h2><p>문의 메일은 담당자만 확인하며 계정에 접근 제한을 적용합니다. 이 홈페이지는 방문자를 추적하는 쿠키를 사용하지 않습니다.</p>
<h2>개인정보 보호책임자</h2><p>박지호 소장 · again516@naver.com</p>
<p>개인정보 침해에 대한 상담은 개인정보침해신고센터(국번 없이 118)에서 받을 수 있습니다.</p><p class="small" style="margin-top:32px">시행일: 2027년 1월 1일</p></div></section>'''
def steps(rows): return '<div class="rows">'+''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in rows)+'</div>'
COACH_FAQ = [
 ('논문이나 원고를 대신 써 주나요?','아닙니다. 질문과 피드백으로 직접 완성하도록 돕습니다. 문장 대필, 데이터 작성이나 수정, 허위 인용은 하지 않습니다.'),
 ('지도교수님이 계신데 코칭을 받아도 되나요?','코칭은 지도교수의 지도를 대신하지 않습니다. 시작하기 전에 소속 대학원과 학과의 외부 도움, 연구윤리, AI 활용 규정을 먼저 확인해 주세요.'),
 ('생성형 AI를 써도 되나요?','대학, 학술지, 출판사마다 기준이 다릅니다. 해당 규정을 함께 확인하고, 허용되는 범위에서 점검 도구로 쓰는 방법과 활용 사실을 밝히는 방법을 안내합니다.'),
 ('학위 취득이나 출간, 판매를 보장하나요?','보장하지 않습니다. 논문의 판단은 지도교수와 심사위원이, 출간 여부는 출판사가 합니다. 코칭에서는 그 전에 스스로 점검하고 고칠 부분을 분명히 합니다.'),
 ('비용과 기간은 어떻게 되나요?','지금 단계와 원하는 범위에 따라 다릅니다. 문의에 현재 상황과 목표 시기를 적어 주시면 맞는 방식과 비용을 안내해 드립니다.'),
]
COACHING = f'''<section class="page"><div class="wrap"><h1>논문과 책, 끝까지 직접 쓰도록 돕습니다</h1><p class="lead">막힌 지점을 함께 찾고, 다음에 쓸 부분을 정합니다. 대신 쓰지 않고 스스로 완성하도록 코칭합니다.</p><div class="btns"><a class="btn" href="#thesis">박사 논문 코칭</a><a class="btn line" href="#book">집필·출간 코칭</a></div></div></section>
<section class="band" id="thesis"><div class="wrap two"><div><h2>박사 논문 코칭</h2><p class="lead">주제는 있지만 연구질문이 흔들리거나, 심사 의견을 받고 어디부터 고칠지 막막한 분을 위한 코칭입니다.</p><div class="btns"><a class="btn line" href="contact.html?course=thesis#form">논문 코칭 문의하기</a></div></div>
{steps([('연구질문','관심사를 검증할 수 있는 한 문장으로 좁히고, 구할 수 있는 자료로 답할 수 있는지 확인합니다.'),('문헌 정리','논문을 같은 항목으로 비교하고, 주장마다 근거가 있는 위치를 남깁니다.'),('연구 공백','‘연구가 부족하다’에서 멈추지 않고, 무엇이 덜 검증되었는지 구체적으로 적습니다.'),('가설과 연구모형','개념과 측정 방법을 연결하고, 다른 설명이 가능한지 미리 따져 봅니다.'),('결과 해석','결과, 해석, 주장을 구분해 자료가 말하는 범위를 넘지 않게 합니다.'),('원고와 심사 준비','목차의 흐름을 점검하고, 심사 의견을 항목별로 나눠 수정 순서를 정합니다.')])}</div></section>
<section class="band tint" id="book"><div class="wrap two"><div><h2>집필·출간 코칭</h2><p class="lead">강의와 실무 경험은 많은데 책으로 묶지 못한 전문가, 강사, 실무자를 위한 코칭입니다.</p><p style="margin-top:20px">책 쓰는 순서를 하루 한 가지씩 정리한 <a class="tl" href="https://doctorj.upaper.kr/content/1239455" target="_blank" rel="noopener">『매번 하던 설명, 책으로 씁니다』</a>의 저자가 직접 코칭합니다.</p><div class="btns"><a class="btn line" href="contact.html?course=book#form">출간 코칭 문의하기</a></div></div>
{steps([('독자와 주제','누가 어떤 문제로 이 책을 펼칠지 정하고, 한 문장으로 소개할 수 있게 만듭니다.'),('제목과 목차','강의안과 메모를 모아 독자가 따라올 수 있는 순서로 다시 놓습니다.'),('원고 집필','장마다 할 말을 정하고 쓴 글에 피드백을 드려 다음 원고로 이어 갑니다.'),('검토와 교정','사실, 출처, 인용, 저작권을 확인하고 읽기 어려운 문장을 고칩니다.'),('출간 준비','표지 방향, 저자 소개, 책 소개, 판권에 들어갈 내용을 정리합니다.'),('등록과 알리기','전자책 등록이나 출판사 투고를 준비하고, 출간 뒤 알릴 글을 만듭니다.')])}</div></section>
<section class="band"><div class="wrap"><h2>돕는 일과 하지 않는 일</h2><p class="lead">논문과 책의 주인은 쓰는 사람입니다. 시작할 때 이 기준을 함께 확인합니다.</p><div class="vs"><div><h3>돕습니다</h3><ul><li>질문을 던져 생각을 정리하기</li><li>논리와 구조의 빈틈 찾기</li><li>쓴 원고에 피드백하기</li><li>근거와 출처를 확인하는 방법 익히기</li><li>AI를 규정에 맞게 점검 도구로 쓰기</li></ul></div><div><h3>하지 않습니다</h3><ul><li>논문이나 원고 대필</li><li>데이터 작성, 조작, 결과 바꾸기</li><li>확인되지 않은 문헌 인용</li><li>지도교수나 심사위원의 역할 대신하기</li><li>학위 취득이나 판매 부수 보장</li></ul></div></div></div></section>
<section class="band tint"><div class="wrap work"><img src="img/book-change.jpg" width="560" height="840" loading="lazy" alt="『변화가 성과로 남는 조직』 표지"><div><h2>직접 연구하고, 직접 출간한 경험으로</h2>{{{{CV}}}}<a class="more" href="about.html#books">저서 모두 보기</a></div></div></section>
<section class="band"><div class="wrap two"><div><h2>진행 방식</h2><p class="lead">처음부터 모든 과정을 정하지 않아도 됩니다. 필요한 단계만 골라 시작할 수 있습니다.</p></div>{steps([('문의','지금 단계, 막힌 부분, 목표 시기를 알려 주세요. 이때 원고나 연구 자료는 보내지 않으셔도 됩니다.'),('범위 정하기','도울 부분과 직접 하실 부분을 나누고 횟수, 방식, 비용을 정합니다.'),('코칭','쓴 내용을 함께 보고, 다음 만남까지 쓸 부분을 정합니다.'),('점검','처음 정한 목표와 비교해 남은 일을 정리합니다.')])}</div></section>
<section class="band tint"><div class="wrap two"><div><h2>자주 묻는 질문</h2></div><div>{{{{FAQ}}}}</div></div></section>
<section class="band wine"><div class="wrap"><h2>지금 어디에서 막혀 있나요?</h2><p class="lead">완성된 계획이 없어도 괜찮습니다. 현재 단계와 고민만 적어 주세요.</p><div class="btns"><a class="btn" href="contact.html?course=thesis#form">논문 코칭 문의</a><a class="btn line" href="contact.html?course=book#form">출간 코칭 문의</a></div></div></section>'''.replace('{{CV}}', '<div style="margin-top:28px">'+cv([('연구','경영학 박사, 경영학 석사(인사·조직·전략)'),('대학','경기대학교 AI·컴퓨터공학부 산학협력 겸직교수, 전 서울벤처대학원대학교 겸임교수'),('논문 교육','제주대학교 일반대학원 생성형 AI 활용 논문 작성 특강(2026)'),('출간','『조직문화 트렌드』 2026·2027 공저, 『변화가 성과로 남는 조직』, 『매번 하던 설명, 책으로 씁니다』 등')])+'</div>')
