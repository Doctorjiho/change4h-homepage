#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""행복한변화연구소 홈페이지 빌드.  python3 build.py [https://도메인]"""
import sys, json, shutil, pathlib, html
SRC = pathlib.Path(__file__).parent; OUT = SRC.parent / 'site'
DOMAIN = (sys.argv[1] if len(sys.argv) > 1 else 'https://change4h.com').rstrip('/')   # 예: https://www.example.co.kr
NAVER = ''; GOOGLE = ''            # 검색 등록 때 받은 소유확인 코드
MAIL = 'again516@naver.com'; DATE = '2026-12-31'
NAV = [('programs.html','교육과정'),('results.html','교육 실적'),('insights.html','2027 변화'),('posts.html','현장 글'),('coaching.html','논문·출간 코칭'),('about.html','소장 소개')]
from content import *
from posts import SERIES, POSTS
from details import DETAILS
import struct
png_h = lambda f: struct.unpack('>I', (SRC/'img'/f).read_bytes()[20:24])[0]
LH, FH = png_h('logo.png'), png_h('logo-white.png')

def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>'
U = lambda p: f'{DOMAIN}/' + ('' if p == 'index.html' else p.removesuffix('.html'))
PERSON = {"@type":"Person","name":"박지호","jobTitle":"행복한변화연구소 소장","alumniOf":["서울벤처대학원대학교","중앙대학교","서울대학교"],"knowsAbout":["생성형 AI 기업교육","AI 전환(AX)","HRD","조직문화","변화관리"]}
ORG = {"@context":"https://schema.org","@type":"ProfessionalService","name":"행복한변화연구소","alternateName":["행복한 변화연구소","행복한 변화 연구소"],"foundingDate":"2012","founder":PERSON,"email":MAIL,"areaServed":"KR","description":"기업·공공기관 생성형 AI 교육, AX 프로젝트, HRD·조직문화 교육과 컨설팅, 논문·출간 코칭"}
if DOMAIN: ORG["url"] = DOMAIN + '/'; ORG["image"] = DOMAIN + '/img/og.png'; ORG["logo"] = DOMAIN + '/img/logo.png'

def page(name, title, desc, body, extra=(), index=True, img='og.png', cur=None, art=None):
    cur = cur or name
    nav = ''.join(f'<li><a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a></li>' for h,t in NAV)
    og = (DOMAIN + '/' if DOMAIN else '') + 'img/' + img
    lds = [ORG, *extra] if name != '404.html' else []
    if name not in ('index.html','404.html') and DOMAIN:
        lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"홈","item":DOMAIN+'/'},{"@type":"ListItem","position":2,"name":title.split(' | ')[0],"item":U(name)}]})
    e = html.escape
    doc = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{e(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(desc)}">
{'' if index else '<meta name="robots" content="noindex">'}
{f'<link rel="canonical" href="{U(name)}"><meta property="og:url" content="{U(name)}">' if DOMAIN and index else ''}
{f'<meta name="naver-site-verification" content="{NAVER}">' if NAVER else ''}{f'<meta name="google-site-verification" content="{GOOGLE}">' if GOOGLE else ''}
<meta property="og:type" content="{'article' if art else 'website'}">{f'<meta property="article:published_time" content="{art["date"]}"><meta property="article:modified_time" content="{art["mod"]}"><meta name="author" content="박지호">' if art else ''}<meta property="og:locale" content="ko_KR"><meta property="og:site_name" content="행복한변화연구소">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#ab9c91">
<link rel="icon" href="img/favicon.png" type="image/png" sizes="96x96"><link rel="apple-touch-icon" href="img/icon-180.png">
<meta name="naver-site-verification" content="b1b7f53b2c3c0dd99e4b3bd8d23fb0deb8cea7d8">
<link rel="preload" href="fonts/serif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css"><link rel="alternate" type="application/rss+xml" title="행복한변화연구소 현장 글" href="rss.xml">
{''.join(map(ld, lds))}
</head>
<body>
<a class="skip" href="#main">본문으로 바로가기</a>
<header class="top"><div class="wrap"><a class="brand" href="index.html"><img src="img/logo.png" width="760" height="{LH}" alt="행복한변화연구소"></a>
<a class="ask" href="contact.html#form">문의</a><button id="menu" type="button" aria-expanded="false" aria-controls="nav">메뉴</button>
<nav id="nav" aria-label="주 메뉴"><ul>{nav}<li><a class="go" href="contact.html"{" aria-current=page" if name=='contact.html' else ""} style="color:#fff">일정·문의</a></li></ul></nav></div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><div><img class="flogo" src="img/logo-white.png" width="560" height="{FH}" alt="행복한변화연구소"><p>소장 박지호 · 전국 출강</p><p class="copy">© 2012–2027 행복한변화연구소</p></div>
<div><a href="mailto:{MAIL}">{MAIL}</a></div>
<div><a href="contact.html">일정 확인과 문의</a><br><a href="privacy.html">개인정보처리방침</a></div></div></footer>
<script src="config.js"></script><script src="js/app.js"></script>
</body>
</html>
'''
    (OUT / name).write_text('\n'.join(l for l in doc.split('\n') if l.strip()) + '\n', encoding='utf-8')

def head(h, p): return f'<section class="page"><div class="wrap"><h1>{h}</h1><p class="lead">{p}</p></div></section>'
CTA = '<section class="band wine"><div class="wrap"><h2>교육 대상과 고민부터 들려주세요</h2><p class="lead">과정을 아직 정하지 않으셔도 됩니다. 누가 어떤 업무에서 막히는지 알려 주시면 맞는 내용과 시간을 제안드립니다.</p><div class="btns"><a class="btn" href="contact.html#form">교육 문의하기</a><a class="btn line" href="contact.html#schedule">가능한 날짜 보기</a></div></div></section>'
Y = ['2019','20–21','2022','2023','2024','2025','2026']
def hist():
    row = lambda n,ys: '<tr><th scope="row">'+n+'</th>'+''.join('<td>'+(f'<span role="img" aria-label="{y}년 진행"></span>' if y in ys else '')+'</td>' for y in Y)+'</tr>'
    r = ''.join(f'<tbody><tr class="grp"><th scope="rowgroup" colspan="{len(Y)+1}">{g}</th></tr>'+''.join(row(n,ys) for n,ys in rows)+'</tbody>' for g,rows in HIST)
    return '<table class="hist"><thead><tr><th scope="col">고객</th>'+''.join(f'<th scope="col">{y}</th>' for y in Y)+f'</tr></thead>{r}</table>'
faq = lambda: ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)

kd = lambda d: '{}년 {}월 {}일'.format(*map(int, d.split('-')))
def items(ps, h='h2'): return ''.join(f'<article class="item" data-who="{p["series"]}"><div><span class="tag">{SERIES[p["series"]][0]}</span><time datetime="{p["date"]}">{kd(p["date"])}</time></div><div><{h}><a href="{p["slug"]}.html">{p["t"]}</a></{h}><p>{p["d"]}</p></div></article>' for p in ps)
def daily():
    e = html.escape; F = {'p':'p','h':'h4','q':'blockquote','l':'p'}
    def one(x): return ('<div class="tb"><table>' + ''.join('<tr>'+''.join(f'<td>{e(c)}</td>' for c in r)+'</tr>' for r in x[1]) + '</table></div>') if x[0]=='t' else f'<{F[x[0]]}>{e(x[1])}</{F[x[0]]}>'
    return ''.join(f'<details class="day" data-who="{p["s"]}"><summary><span class="tag">{SERIES[p["s"]][0]}</span> <time datetime="{p["d"]}">{kd(p["d"])}</time><b>{e(p["t"])}</b></summary><div>{"".join(map(one,p["x"]))}</div></details>' for p in json.loads((SRC/'daily.json').read_text(encoding='utf-8')))
def course(c):
    d = DETAILS[c['id']]; x = d['ex']; p = next(p for p in POSTS if p['slug'] == d['post'][0]); t = 0; rows = ''
    for m, a, o in d['plan']:
        rows += f'<tr><th scope="row">{t//60}:{t%60:02d}~{(t+m)//60}:{(t+m)%60:02d}</th><td>{a}<span class="out">남는 것: {o}</span></td><td>{o}</td></tr>'; t += m
    outs = ', '.join(o for _, _, o in d['plan'])
    doc = [('과정명', c['t']), ('교육 목적', d['goal']), ('대상', c['for']), ('교육 시간', c['h']), ('주요 내용', c['c']), ('교육 결과물', c['o']), ('완료 확인', d['check']), ('교육 후 적용', d['after']), ('강사', '박지호 (행복한변화연구소 소장, 경영학 박사, 경기대학교 AI·컴퓨터공학부 산학협력 겸직교수)')]
    ask = f'contact.html?course={c["id"]}#form'
    body = f'''<section class="page"><div class="wrap"><a class="ser" href="programs.html">교육과정</a><h1>{c['t']}</h1><p class="lead">{d['lead']}</p><p class="by">{c['for']} · {c['h']}</p><div class="btns"><a class="btn" href="{ask}">이 과정 문의하기</a><a class="btn line" href="#summary">품의서용 요약 보기</a></div></div></section>
<section class="band"><div class="wrap two"><div><h2>이런 때 필요합니다</h2></div><ul class="when">{''.join(f'<li>{w}</li>' for w in d['when'])}</ul></div></section>
<section class="band tint"><div class="wrap"><h2>{d['hours']} 과정 시간표</h2><p class="lead">쉬는 시간과 점심시간을 뺀 교육 시간 기준의 예시입니다. 직무와 수준에 맞춰 실습과 시간 배분을 바꿉니다.</p><table class="time plan"><thead><tr><th scope="col">시간</th><th scope="col">하는 일</th><th scope="col">남는 것</th></tr></thead><tbody>{rows}</tbody></table><p class="lead">{d['other']}</p></div></section>
<section class="band"><div class="wrap two"><div><h2>{x['h']}</h2><p class="lead">{x['p']}</p><p class="small" style="margin-top:14px">교육용 가상 사례입니다.</p></div><div><table class="say2 ex"><thead><tr>{''.join(f'<th scope="col">{h}</th>' for h in x['head'])}</tr></thead><tbody>{''.join(f'<tr><th scope="row">{q[0]}</th><td>{q[1]}</td><td>{q[2]}</td></tr>' for q in x['rows'])}</tbody></table><p>{x['end']}</p></div></div></section>
<section class="band tint" id="summary"><div class="wrap two"><div><h2>품의서에 옮겨 쓸 요약</h2><p class="lead">내부 검토에 필요한 항목만 모았습니다. 그대로 복사하거나 인쇄해 쓰셔도 됩니다.</p><div class="btns"><button class="btn" type="button" id="copysum" hidden>요약 복사하기</button><button class="btn line" type="button" id="print" hidden>이 과정 인쇄하기</button></div><p class="small" id="sumsay" role="status" style="margin-top:12px"></p></div><dl class="sum" id="sum">{''.join(f'<div><dt>{a}</dt><dd>{v}</dd></div>' for a, v in doc)}</dl></div></section>
<section class="band"><div class="wrap two"><div><h2>교육 전에 확인할 것</h2><p class="lead">아직 정하지 않은 항목은 비워 두고 문의하셔도 됩니다.</p></div><div class="rows"><div><h3>참여할 사람</h3><p>직무와 직급, 인원, AI를 써 본 정도</p></div><div><h3>쓸 수 있는 환경</h3><p>회사에서 허용한 AI 도구와 계정, 노트북, 인터넷 접속 제한</p></div><div><h3>실습 자료</h3><p>기본은 가상 자료입니다. 회사 자료는 사용 허락을 받은 범위에서만 씁니다.</p></div><div><h3>바꾸고 싶은 업무</h3><p>시간이 많이 들거나 자주 틀리는 업무 한두 가지</p></div></div></div></section>
<section class="band tint"><div class="wrap two"><div><h2>함께 읽을 글</h2></div><div><h3><a class="tl" href="{p['slug']}.html">{p['t']}</a></h3><p class="lead" style="margin-top:10px">{p['d']}</p><a class="more" href="programs.html">다른 교육과정 보기</a></div></div></section>'''
    page(d['slug']+'.html', d['title'] + ' | 행복한변화연구소', d['desc'], body + CTA.replace('contact.html#form', ask), [{"@context":"https://schema.org","@type":"Course","name":c['t'],"description":d['desc'],"url":U(d['slug']+'.html'),"inLanguage":"ko","teaches":c['c'],"audience":{"@type":"Audience","audienceType":c['for']},"provider":{"@type":"Organization","name":"행복한변화연구소","url":DOMAIN+'/'}}], cur='programs.html', img=d['slug']+'.jpg')
EXT = ' target="_blank" rel="noopener"'
def posts():
    who = {**PERSON, "url": U('about.html')}; pub = {"@type":"Organization","name":"행복한변화연구소","url":U('index.html'),"logo":{"@type":"ImageObject","url":U('img/logo.png')}}
    se = ''.join(f'<div><h3>{n}</h3><p>{d}</p></div>' for n,d in SERIES.values())
    chips = '<div class="chips" role="group" aria-label="주제별 글 보기"><button type="button" data-who="all" aria-pressed="true">전체</button>' + ''.join(f'<button type="button" data-who="{k}" aria-pressed="false">{v[0]}</button>' for k,v in SERIES.items() if any(p['series']==k for p in POSTS)) + '</div>'
    page('posts.html','현장 글: AI 교육, 조직변화, 현장 지도 | 행복한변화연구소','기업 AI 교육, 조직문화, 신입·후배 지도에서 자주 부딪히는 질문에 박지호 소장이 답합니다. 바로 해 볼 수 있는 방법과 출처를 함께 적습니다.',
      head('교육 현장에서 나온 질문에 답합니다','한 편에 질문 하나를 다룹니다. 바로 해 볼 수 있는 방법과 근거를 함께 적습니다.')
      + f'<section class="band"><div class="wrap">{chips}<div style="margin-top:36px">{items(POSTS)}</div></div></section><section class="band" id="daily"><div class="wrap"><h2>평일마다 쓰는 짧은 글</h2><p class="lead">현장에서 가르치고 이끄는 분께 드리는 한 가지 이야기입니다. 제목을 누르면 전체 글이 펼쳐집니다.</p><div id="days">{daily()}</div></div></section><section class="band tint"><div class="wrap two"><div><h2>세 가지 주제</h2></div><div class="rows">{se}</div></div></section>' + CTA,
      [{"@context":"https://schema.org","@type":"Blog","name":"행복한변화연구소 현장 글","url":U('posts.html'),"blogPost":[{"@type":"BlogPosting","headline":p['t'],"url":U(p['slug']+'.html'),"datePublished":p['date']} for p in POSTS]}])
    for p in POSTS:
        n = p['slug'] + '.html'; a,b,l,x = p['side']; img = p['slug'] + '.jpg'
        up = f' · 고침 <time datetime="{p["mod"]}">{kd(p["mod"])}</time>' if p['mod'] != p['date'] else ''
        src = ''.join(f'<li><a href="{u}"{EXT if u.startswith("http") else ""}>{s}</a></li>' for s,u in p['src'])
        bk = p.get('book'); box = f'<p class="bk"><b>바탕이 된 책</b><a href="{bk[3]}">『{bk[0]}』</a><br>{bk[1]}<br>{bk[2]}</p>' if bk else ''
        more = [q for q in POSTS if q is not p][:3]
        page(n, p['t'] + ' | 행복한변화연구소', p['d'],
          f'<article><header class="page"><div class="wrap"><a class="ser" href="posts.html?topic={p["series"]}">{SERIES[p["series"]][0]}</a><h1>{p["t"]}</h1><p class="by"><a href="about.html">박지호 소장</a> · <time datetime="{p["date"]}">{kd(p["date"])}</time>{up}</p></div></header>'
          f'<div class="band"><div class="wrap read"><div class="text">{p["body"]}<div class="src"><b>참고한 자료</b><ul>{src}</ul><p>{p["note"]}</p></div></div>'
          f'<aside><b>{a}</b><p>{b}</p><a class="btn" href="{l}">{x}</a>{box}</aside></div></div></article>'
          + (f'<section class="band tint"><div class="wrap"><h2>다른 글</h2><div style="margin-top:28px">{items(more,"h3")}</div></div></section>' if more else '') + CTA,
          [{"@context":"https://schema.org","@type":"BlogPosting","headline":p['t'],"description":p['d'],"image":U('img/'+img),"datePublished":p['date'],"dateModified":p['mod'],"author":who,"publisher":pub,"mainEntityOfPage":U(n),"inLanguage":"ko","articleSection":SERIES[p['series']][0],"citation":[u for _,u in p['src'] if u.startswith('http')], **({"isBasedOn":{"@type":"Book","name":bk[0],"author":{"@type":"Person","name":"박지호"}}} if bk else {})}],
          img=img, cur='posts.html', art=p)
    import datetime as dt; from email.utils import format_datetime
    e = html.escape; when = lambda d: format_datetime(dt.datetime.fromisoformat(d + 'T09:00:00+09:00'))
    (OUT/'rss.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>행복한변화연구소 현장 글</title>'
      f'<link>{U("posts.html")}</link><description>기업 AI 교육과 현장 지도에서 나온 질문에 답합니다.</description><language>ko</language><atom:link href="{U("rss.xml")}" rel="self" type="application/rss+xml"/>'
      + ''.join(f'<item><title>{e(p["t"])}</title><link>{U(p["slug"]+".html")}</link><guid>{U(p["slug"]+".html")}</guid><pubDate>{when(p["date"])}</pubDate><description>{e(p["d"])}</description></item>' for p in POSTS) + '</channel></rss>\n')

def build():
    for d in ('css','js','img','fonts'): (OUT/d).mkdir(parents=True, exist_ok=True)
    shutil.copy(SRC/'style.css', OUT/'css'); shutil.copy(SRC/'app.js', OUT/'js'); shutil.copy(SRC/'config.js', OUT)
    for f in (SRC/'img').iterdir(): shutil.copy(f, OUT/'img')
    for f in (SRC/'fonts').glob('*.woff2'): shutil.copy(f, OUT/'fonts')

    page('index.html', '생성형 AI 기업교육 강사 박지호 | 행복한변화연구소',
      '기업·공공기관 맞춤 생성형 AI 교육. 업종과 직무의 실제 과제로 실습해 참가자가 자기 업무 결과물을 완성합니다. 교육과정, 실적, 가능한 강의 날짜를 확인하세요.',
      HOME.replace('{{POSTS}}', items(POSTS[:2],'h3')).replace('{{HIST}}', hist()).replace('{{FAQ}}', faq()) + CTA,
      [{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}])

    cs = ''.join(f'''<article class="course" id="{c['id']}" data-who="{c['who']}"><div><h2>{c['t']}</h2><p class="lead">{c['q']}</p><div class="btns"><a class="btn line" href="{DETAILS[c['id']]['slug']}.html">시간표와 실습 보기</a></div></div>
<dl><div><dt>추천 대상과 시간</dt><dd>{c['for']} · {c['h']}</dd></div><div><dt>핵심 내용</dt><dd>{c['c']}</dd></div><div class="out"><dt>교육이 끝나면 남는 것</dt><dd>{c['o']}</dd></div></dl></article>''' for c in COURSES)
    page('programs.html', '생성형 AI 교육과정 | 행복한변화연구소',
      '전 직원 AI 업무활용, 중간관리자 AI, 데이터 분석·엑셀, 업무 자동화·AX 프로젝트, HR·HRD, 조직문화, 영업·마케팅 교육과정의 대상·시간·산출물을 안내합니다.',
      head('업무에서 출발하는 교육과정','대표 과정 일곱 가지입니다. 어느 과정이든 조직의 업종, 직무, 보안 기준에 맞춰 실습 과제를 바꿔 진행합니다.') + PROGRAMS.replace('{{COURSES}}', cs) + CTA,
      [{"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Course","url":U(DETAILS[c['id']]['slug']+'.html'),"name":c['t'],"description":c['c'],"provider":{"@type":"Organization","name":"행복한변화연구소"}}} for i,c in enumerate(COURSES)]}])

    for c in COURSES: course(c)
    cl = ''.join(f'<div><dt>{a} <span>{len(b.split(", "))}</span></dt><dd>{b}</dd></div>' for a,b in CLIENTS)
    ca = ''.join(f'<article class="case"><h3><span class="tag">{a}</span>{b}</h3><dl><div><dt>과제</dt><dd>{c}</dd></div><div><dt>한 일</dt><dd>{d}</dd></div><div><dt>남은 것</dt><dd>{e}</dd></div></dl></article>' for a,b,c,d,e in CASES)
    page('results.html', '기업·공공기관 AI 교육 실적과 사례 | 행복한변화연구소',
      '제조, 제약·의료, 공공, 호텔, 통신 등 업종별 교육 고객과 여러 해 이어진 재의뢰 이력, 세라젬·국립공원공단·한솔홈데코 등 대표 사례를 소개합니다.',
      head('다시 찾은 고객이 많은 교육','여러 해 이어진 고객, 업종별 고객, 과제가 분명했던 사례 순서로 정리했습니다.')
      + f'<section class="band"><div class="wrap"><h2>두 해 이상 함께한 고객</h2><p class="lead">업종별로 묶고, 교육이나 컨설팅을 진행한 해를 점으로 표시했습니다.</p>{hist()}</div></section>'
      + f'<section class="band tint"><div class="wrap"><h2>업종별 주요 고객</h2><p class="lead">직접 의뢰와 교육기관을 통한 출강을 함께 담았습니다.</p><dl class="clients" style="margin-top:32px">{cl}</dl><p class="lead">{RECENT}</p></div></section>'
      + f'<section class="band"><div class="wrap"><h2>대표 사례</h2><div style="margin-top:36px">{ca}</div></div></section>' + CTA)
    page('about.html','박지호 소장 소개 | 행복한변화연구소',
      '박지호 소장. 경영학 박사, 경기대학교 AI·컴퓨터공학부 산학협력 겸직교수. 현대모비스, GSK 교육팀장을 거친 생성형 AI·HRD·조직문화 전문 강사이자 『조직문화 트렌드 2027』 공저자.', ABOUT + CTA, [{"@context":"https://schema.org","@type":"ProfilePage","mainEntity":PERSON}] + [{"@context":"https://schema.org","@type":"Book","name":t,"description":d,"author":{"@type":"Person","name":"박지호"},"url":u} for t,d,m,u in BOOKS])
    tr = ''.join(f'<article class="trend"><h2>{a}</h2><div style="margin-top:16px"><p>{b}</p><div class="do"><b>교육 담당자가 준비할 것</b><p>{c}</p></div><p class="small">출처: {d}</p></div></article>' for a,b,c,d in TRENDS)
    page('insights.html','2027 AI 기업교육 트렌드 | 행복한변화연구소',
      '2027년 기업 AI 교육은 무엇이 달라지나. 업무 단위 교육, AI 에이전트, 교육 후 현업 정착, AI 기본법까지 교육 담당자가 준비할 일을 정리했습니다.',
      head('2027년, AI 교육에서 달라지는 것','도구 사용법을 배우는 단계는 지나고 있습니다. 교육 담당자가 내년 계획을 세울 때 살펴볼 변화를 정리했습니다.')
      + f'<section class="band"><div class="wrap">{tr}<p class="small" style="margin-top:32px">2026년 12월 30일 기준으로 정리했습니다. 예산과 제도는 바뀔 수 있으니 신청 전에 해당 기관 공고를 확인해 주세요.</p></div></section>' + CTA)
    page('coaching.html','박사 논문 코칭·책 출간 코칭 | 행복한변화연구소',
      '박사 논문의 연구질문, 문헌 정리, 연구모형부터 책의 기획, 목차, 원고, 전자책 출간까지. 대필하지 않고 스스로 완성하도록 돕는 박지호 소장의 1:1 코칭입니다.',
      COACHING.replace('{{FAQ}}', ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in COACH_FAQ)),
      [{"@context":"https://schema.org","@type":"Service","name":n,"description":d,"provider":{"@type":"ProfessionalService","name":"행복한변화연구소"},"areaServed":"KR"} for n,d in (('박사 논문 코칭','연구질문, 문헌 정리, 연구모형, 결과 해석, 심사 준비를 스스로 완성하도록 돕는 코칭'),('도서 집필·출간 코칭','기획, 목차, 원고, 교정, 전자책 등록까지 돕는 코칭'))]
      + [{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in COACH_FAQ]}])
    opts = ''.join(f'<option data-id="{c["id"]}">{c["t"]}</option>' for c in COURSES)
    page('contact.html','강의 가능 일정 확인과 교육 문의 | 행복한변화연구소',
      '박지호 소장에게 문의할 수 있는 날짜를 달력에서 확인하고 교육을 문의하세요. 이메일 again516@naver.com.',
      CONTACT.replace('{{OPTS}}', opts))
    page('privacy.html','개인정보처리방침 | 행복한변화연구소','행복한변화연구소 홈페이지의 교육 문의 접수 과정에서 수집하는 개인정보 항목과 이용 목적, 보유 기간을 안내합니다.', PRIVACY)
    page('404.html','페이지를 찾을 수 없습니다 | 행복한변화연구소','요청하신 페이지를 찾을 수 없습니다.', '<section class="band"><div class="wrap"><h1>찾으시는 페이지가 없습니다</h1><p class="lead">주소가 바뀌었거나 잘못 입력되었습니다.</p><div class="btns"><a class="btn" href="index.html">홈으로 가기</a></div></div></section>', index=False)
    posts()
    g = 'google24675477199e5ea3.html'; (OUT/g).write_text(f'google-site-verification: {g}')   # 구글 소유확인 파일. 지우지 않습니다.
    (OUT/'robots.txt').write_text('User-agent: *\nAllow: /\n' + (f'Sitemap: {DOMAIN}/sitemap.xml\n' if DOMAIN else ''))
    if DOMAIN:
        mods = {p['slug']+'.html': p['mod'] for p in POSTS}
        ps = ['index.html','programs.html',*(d['slug']+'.html' for d in DETAILS.values()),'results.html','insights.html','posts.html','coaching.html','about.html','contact.html','privacy.html', *mods]
        (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{U(p)}</loc><lastmod>{mods.get(p, DATE)}</lastmod></url>' for p in ps)+'</urlset>\n')
build()
