/**
 * 행복한변화연구소 홈페이지 연결 스크립트
 * 1) 매일 아침 캘린더를 살펴, 새로 생기거나 시간이 바뀐 일정이 있으면 확인 메일을 보냅니다.
 * 2) 메일의 확인 화면에서 직접 확정한 일정만 홈페이지 달력에 '마감'으로 나타납니다.
 *    홈페이지에는 날짜와 종일·오전·오후만 전달되고 제목, 고객사 이름, 장소는 나가지 않습니다.
 * 3) 홈페이지 문의를 네이버 메일로 보냅니다.
 * 4) 드라이브에 저장한 게시글 원고 가운데 기업 고객에게 맞는 글을 골라 메일로 알리고, 확정한 글을 홈페이지에 보여 줍니다.
 */
const MAIL_TO = 'again516@naver.com';
const CALENDAR_ID = '';     // 비워 두면 이 구글 계정의 기본 캘린더
const CHECK_HOUR = 7;       // 매일 확인 메일을 보내는 시각(7 = 오전 7~8시 사이)
const MONTHS = 12;
const TZ = 'Asia/Seoul';
// 강의는 제목에 아래 말이 있어도 일정으로 봅니다. 단, 준비·완료·취소는 제외합니다.
const LECTURE = /^(강의|세미나|특강|워크숍|컨설팅)/;
const LECTURE_SKIP = /(준비|완료|취소)/;
// 자리를 비우지 않는 메모로 보이는 말. 확인 화면 아래쪽에 따로 모읍니다.
const MEMO = /(송금|입금|납부|납입|충전|해지|구독|용돈|학원비|교육비|생활비|보험료|카드값|생일|기념일|준비|작성|제출|발행|검토|연장|갱신|완료|취소|마감|확인|주문|결제)/;

/* ───── 홈페이지에 날짜 전달, 확인 화면 열기 ───── */
function doGet(e) {
  try {
    const props = PropertiesService.getScriptProperties();
    const token = e && e.parameter && e.parameter.review;
    if (token) {
      if (token !== props.getProperty('TOKEN')) return out_('{"ok":false}');
      return HtmlService.createHtmlOutput(reviewPage_(token)).setTitle('일정 확인').addMetaTag('viewport', 'width=device-width,initial-scale=1');
    }
    const pick = e && e.parameter && e.parameter.pick;
    if (pick) {
      if (pick !== props.getProperty('TOKEN')) return out_('{"ok":false}');
      return HtmlService.createHtmlOutput(postPage_(pick)).setTitle('글 확인').addMetaTag('viewport', 'width=device-width,initial-scale=1');
    }
    if (e && e.parameter && e.parameter.posts) {
      const box = CacheService.getScriptCache(); let list = box.get('posts');
      if (!list) { list = JSON.stringify({ ok: true, posts: publicPosts_() }); try { box.put('posts', list, 1800); } catch (big) {} }
      return out_(list);
    }
    if (!props.getProperty('URL')) {                       // 배포 뒤 처음 열렸을 때 첫 확인 메일 발송
      const url = ScriptApp.getService().getUrl();
      if (/\/exec$/.test(url)) { props.setProperty('URL', url); 매일_일정_확인(); }
    }
    const cache = CacheService.getScriptCache();
    let text = cache.get('busy');
    if (!text) { text = JSON.stringify({ ok: true, busy: readBusy_() }); cache.put('busy', text, 600); }
    return out_(text);
  } catch (err) { console.error(err); return out_('{"ok":false}'); }
}

/* ───── 일정 읽기 ───── */
function items_() {
  const cal = CALENDAR_ID ? CalendarApp.getCalendarById(CALENDAR_ID) : CalendarApp.getDefaultCalendar();
  const from = new Date(); from.setHours(0, 0, 0, 0);
  const to = new Date(from); to.setMonth(to.getMonth() + MONTHS);
  const saved = PropertiesService.getScriptProperties().getProperties(), map = {};
  cal.getEvents(from, to).forEach(ev => {
    const s = ev.getStartTime(), f = ev.getEndTime(), allDay = ev.isAllDayEvent(), title = ev.getTitle().trim() || '(제목 없음)';
    const again = ev.isRecurringEvent();
    // 일정이 옮겨지면 열쇠가 달라져 다시 확인을 받습니다. 반복 일정은 한 번만 확인합니다.
    const id = ev.getId() + '|' + (again ? fmt_(s, 'HH:mm') + fmt_(f, 'HH:mm') : s.getTime() + '|' + f.getTime()) + '|' + title;
    const key = 'd_' + Utilities.base64EncodeWebSafe(Utilities.computeDigest(Utilities.DigestAlgorithm.MD5, id, Utilities.Charset.UTF_8)).slice(0, 22);
    if (!map[key]) {
      const memo = LECTURE.test(title) ? LECTURE_SKIP.test(title) : MEMO.test(title), part = part_(s, f, allDay);
      map[key] = { key: key, title: title, again: again, memo: memo || part === 'no', suggest: memo ? 'no' : part, choice: saved[key] || '', days: [], when: when_(s, f, allDay) };
    }
    days_(s, f).forEach(d => map[key].days.push(d));
  });
  return Object.keys(map).map(k => map[k]);
}
function part_(s, f, allDay) {
  if (allDay || days_(s, f).length > 1) return 'full';
  const a = hour_(s), b = hour_(f) || 24;
  return a >= 18 ? 'no' : b <= 13 ? 'am' : a >= 13 ? 'pm' : 'full';
}
function days_(s, f) {
  const list = [], end = Math.max(s.getTime(), f.getTime() - 1);
  for (let t = s.getTime(); ; t += 86400000) {
    const d = fmt_(new Date(Math.min(t, end)), 'yyyy-MM-dd');
    if (list.indexOf(d) < 0) list.push(d);
    if (t >= end) return list;
  }
}
function when_(s, f, allDay) {
  const w = d => fmt_(d, 'M월 d일') + '(' + '월화수목금토일'[Number(fmt_(d, 'u')) - 1] + ')', d = days_(s, f), last = new Date(Math.max(s.getTime(), f.getTime() - 1));
  if (allDay) return d.length > 1 ? w(s) + ' ~ ' + w(last) : w(s) + ' 종일';
  return w(s) + ' ' + fmt_(s, 'HH:mm') + ' ~ ' + (d.length > 1 ? w(last) + ' ' : '') + fmt_(f, 'HH:mm');
}
function hour_(d) { return Number(fmt_(d, 'H')) + Number(fmt_(d, 'm')) / 60; }
function fmt_(d, p) { return Utilities.formatDate(d, TZ, p); }

/** 확정한 일정만 날짜별로 모읍니다. */
function readBusy_() {
  const busy = {};
  items_().forEach(i => {
    if (['full', 'am', 'pm'].indexOf(i.choice) < 0) return;
    i.days.forEach(d => busy[d] = busy[d] && busy[d] !== i.choice ? 'full' : i.choice);
  });
  return busy;
}

/* ───── 매일 확인 메일 ───── */
function 매일_일정_확인() {
  try { sendReview_(); } catch (err) { console.error(err); }
  try { sendPosts_(); } catch (err) { console.error(err); }
}

function sendReview_() {
  const props = PropertiesService.getScriptProperties(), url = props.getProperty('URL');
  if (!url) return;
  const items = items_(), list = items.filter(i => !i.choice && !i.memo);
  if (!list.length) return;                                 // 새로 확인할 일정이 없으면 보내지 않음
  MailApp.sendEmail({
    to: MAIL_TO, name: '행복한변화연구소 홈페이지', subject: '[일정 확인] 홈페이지에 반영할 일정 ' + list.length + '건',
    body: ['새로 생기거나 바뀐 일정입니다. 아래 주소에서 확정하시면 홈페이지 달력에 반영됩니다.', '확정하기 전까지는 홈페이지에 나타나지 않습니다.', '', ...list.slice(0, 40).map(i => '· ' + i.when + (i.again ? ' (반복)' : '') + '  ' + i.title), '', '확인하고 확정하기', url + '?review=' + token_(), '', '이 주소로 일정 제목을 볼 수 있으니 다른 분께 전달하지 마세요.'].join('\n')
  });
}

/* ───── 확인 화면 ───── */
function reviewPage_(token) {
  const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
  const names = { full: '종일 마감', am: '오전 마감', pm: '오후 마감', no: '표시 안 함' };
  const row = i => '<label><span><b>' + esc(i.title) + '</b>' + esc(i.when) + (i.again ? ' · 반복' : '') + '</span><select data-k="' + i.key + '">' +
    Object.keys(names).map(n => '<option value="' + n + '"' + (n === (i.choice || i.suggest) ? ' selected' : '') + '>' + names[n] + '</option>').join('') + '</select></label>';
  const all = items_(), now = all.filter(i => !i.choice && !i.memo), memo = all.filter(i => !i.choice && i.memo), done = all.filter(i => i.choice);
  const box = (t, list) => list.length ? '<details><summary>' + t + ' ' + list.length + '건</summary>' + list.map(row).join('') + '</details>' : '';
  return '<!doctype html><html lang="ko"><style>body{margin:0;padding:24px 18px 110px;font:17px/1.6 "Apple SD Gothic Neo","Malgun Gothic",sans-serif;color:#1d1816;max-width:680px;margin:auto;word-break:keep-all}h1{font-size:25px;margin:0 0 6px}p{margin:0 0 18px;color:#5a504a}label{display:flex;gap:14px;align-items:center;justify-content:space-between;border-top:1px solid #d9d0c9;padding:14px 0}label b{display:block}label span{min-width:0;overflow-wrap:anywhere;font-size:15px}label b{font-size:17px}select{font-size:16px;min-height:48px;flex:none;padding:0 8px;background:#fff;color:#1d1816;border:1px solid #93867d;border-radius:4px}summary{padding:16px 0;font-weight:700;cursor:pointer}details{border-top:1px solid #d9d0c9}div{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #d9d0c9;padding:12px 18px}button{width:100%;min-height:52px;font-size:17px;font-weight:700;color:#fff;background:#7a1f2e;border:0;border-radius:4px}button:disabled{opacity:.6}</style>' +
    '<h1>홈페이지에 반영할 일정</h1><p>' + (now.length ? '이동과 준비 시간을 생각해 고른 뒤 아래 버튼을 눌러 주세요. 홈페이지에는 제목 없이 ‘마감’으로만 나타납니다.' : '새로 확인할 일정이 없습니다. 이미 정한 일정은 아래에서 바꿀 수 있습니다.') + '</p>' +
    now.map(row).join('') + box('메모나 저녁 일정으로 보이는 것', memo) + box('이미 정한 일정', done) +
    '<div><button id="go">확정하고 홈페이지에 반영</button></div><script>document.getElementById("go").onclick=function(){var b=this,c={};document.querySelectorAll("select").forEach(function(s){c[s.dataset.k]=s.value});b.disabled=true;b.textContent="반영하는 중";google.script.run.withSuccessHandler(function(n){b.textContent=n<0?"반영하지 못했습니다. 메일의 주소로 다시 열어 주세요":"반영했습니다. 마감 일정 "+n+"건";b.disabled=false}).withFailureHandler(function(){b.textContent="반영하지 못했습니다. 다시 눌러 주세요";b.disabled=false}).saveReview("' + token + '",c)}</script></html>';
}

function saveReview(token, choices) {
  const props = PropertiesService.getScriptProperties(), right = props.getProperty('TOKEN');
  if (!right || token !== right) return -1;
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    const valid = {}, set = {};
    items_().forEach(i => { valid[i.key] = 1; if (['full', 'am', 'pm', 'no'].indexOf(choices[i.key]) >= 0) set[i.key] = choices[i.key]; });
    props.setProperties(set);
    props.getKeys().forEach(k => { if (k.indexOf('d_') === 0 && !valid[k]) props.deleteProperty(k); });  // 지난 일정 정리
    CacheService.getScriptCache().remove('busy');
    return Object.keys(valid).filter(k => ['full', 'am', 'pm'].indexOf(props.getProperty(k)) >= 0).length;
  } finally { lock.releaseLock(); }
}

/* ───── 문의 메일 ───── */
function doPost(e) {
  try {
    const v = JSON.parse(e.postData.contents);
    if (v.web) return out_('{"ok":true}');                          // 자동 등록 프로그램 차단
    const s = (x, n) => String(x || '').slice(0, n).trim();
    const line = (x, n) => s(x, n).replace(/[\r\n]+/g, ' ');
    const email = line(v.email, 120);
    if (!line(v.name, 50) || !line(v.org, 100) || !s(v.text, 4000) || !/^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+$/.test(email)) return out_('{"ok":false}');
    const lock = LockService.getScriptLock(); lock.waitLock(5000);
    const cache = CacheService.getScriptCache(), n = Number(cache.get('n') || 0);
    if (n >= 20) { lock.releaseLock(); return out_('{"ok":false}'); } // 짧은 시간에 몰리는 스팸 방지
    cache.put('n', String(n + 1), 3600); lock.releaseLock();
    MailApp.sendEmail({
      to: MAIL_TO, replyTo: email, name: '행복한변화연구소 홈페이지',
      subject: '[홈페이지 문의] ' + line(v.org, 100) + ' ' + line(v.name, 50),
      body: ['이름: ' + line(v.name, 50), '소속: ' + line(v.org, 100), '이메일: ' + email, '연락처: ' + (line(v.tel, 40) || '-'),
        '관심 분야: ' + (line(v.course, 100) || '-'), '희망일: ' + (line(v.date, 60) || '-'), '인원·시간: ' + (line(v.size, 100) || '-'), '', s(v.text, 4000),
        '', '이 메일에 답장하면 문의하신 분께 바로 전달됩니다.'].join('\n')
    });
    return out_('{"ok":true}');
  } catch (err) { console.error(err); return out_('{"ok":false}'); }
}
function out_(text) { return ContentService.createTextOutput(text).setMimeType(ContentService.MimeType.JSON); }

/* ───── 드라이브의 게시글 원고 가져오기 ─────
   게시판에 올리려고 드라이브에 저장한 원고를 읽습니다. 확정한 글만, 정해진 날짜부터 홈페이지에 나타납니다.
   1) 현장에밑줄을긋다_W05_20261228-20270101_….docx : 제목마다 한 편, 월요일부터 하루 한 편
   2) 분야_No.017_제목_ver.01.md                     : 확정한 날부터 평일 하루 한 편                              */
const POST_AUTO = false;    // true로 바꾸면 확인을 기다리지 않고 적합한 글을 바로 반영합니다.
const POST_SHOW = 10;       // 홈페이지에 보이는 글 수
const POST_DOCX = /^현장에\s*밑줄을\s*긋다_W\d+_(\d{4})(\d\d)(\d\d)-\d{8}.*\.docx$/;
const POST_MD = /^(.+?)_No\.(\d+)_(.+)_ver[.\d]*\.md$/;
// 제목에 아래 말이 있으면 일반 기업 고객에게 맞지 않는 글로 보고 선택을 풀어 둡니다.
const POST_SKIP = /(일학습|OJT|교사|학습근로자|학습기업|능력단위|외부평가|승급|수당|자격|공고|모집|안내|이벤트|비밀글|사자성어)/;
const POST_TOPIC = { ai: 'AI 교육과 업무 적용', culture: '조직문화와 변화', teach: '현장에서 가르치기' };

function topic_(name) {
  if (/(AI|인공지능|GPT|데이터|자동화|디지털)/i.test(name)) return 'ai';
  return /(조직|문화|리더|팀장|회의|갈등|세대|인재|변화|멘토링|면담|야근)/.test(name) ? 'culture' : 'teach';
}
function clean_(s) {
  return String(s).replace(/[\u2060\u200b\ufeff]/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
}
/** 워드 원고: 제목 1마다 한 편으로 나눕니다. */
function readDocx_(blob) {
  const file = Utilities.unzip(blob.setContentType('application/zip')).filter(b => b.getName() === 'word/document.xml')[0], posts = [];
  if (!file) return posts;
  (file.getDataAsString('UTF-8').match(/<w:p[ >][\s\S]*?<\/w:p>/g) || []).forEach(p => {
    const text = clean_((p.match(/<w:t(?: [^>]*)?>[^<]*<\/w:t>/g) || []).map(t => t.replace(/<[^>]+>/g, '')).join(''));
    if (!text) return;
    if (/<w:pStyle w:val="(1|Heading1|제목1)"/.test(p)) posts.push({ t: text, x: [] });
    else if (posts.length) posts[posts.length - 1].x.push(['p', text]);
  });
  return posts;
}
/** 마크다운 원고: 소제목, 문단, 목록, 인용, 표만 남깁니다. */
function readMd_(text) {
  const plain = s => clean_(s.replace(/\\([*_#`>|~\-\[\]().!])/g, '$1').replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/\*+|`/g, '')), x = [];
  let title = '';
  text.replace(/\r/g, '').split('\n').forEach(line => {
    const s = line.trim().replace(/^\\(?=[#>|\-])/, ''), last = x[x.length - 1];
    let m;
    if (!s || /^-{3,}$/.test(s) || /^\**함께 읽을 주제/.test(s)) return;
    if (m = s.match(/^#\s+(.+)/)) { if (title) x.push(['h', plain(m[1])]); else title = plain(m[1]); }
    else if (m = s.match(/^#{2,}\s+(.+)/)) x.push(['h', plain(m[1])]);
    else if (m = s.match(/^>\s*(.+)/)) x.push(['q', plain(m[1])]);
    else if (m = s.match(/^(?:[-*+]|\d+\.)\s+(.+)/)) x.push(['l', plain(m[1])]);
    else if (s[0] === '|') {
      if (/^[|\s:\-]+$/.test(s)) return;
      const row = s.replace(/^\||\|$/g, '').split('|').map(plain);
      if (last && last[0] === 't') last[1].push(row); else x.push(['t', [row]]);
    } else x.push(['p', plain(s)]);
  });
  return { t: title, x: x };
}
function md5_(s) { return Utilities.base64EncodeWebSafe(Utilities.computeDigest(Utilities.DigestAlgorithm.MD5, s, Utilities.Charset.UTF_8)).slice(0, 22); }
function addDays_(ymd, n) { return fmt_(new Date(new Date(ymd + 'T12:00:00+09:00').getTime() + n * 86400000), 'yyyy-MM-dd'); }
function token_() {
  const props = PropertiesService.getScriptProperties();
  if (!props.getProperty('TOKEN')) props.setProperty('TOKEN', (Utilities.getUuid() + Utilities.getUuid()).replace(/-/g, ''));
  return props.getProperty('TOKEN');
}
/* 가져온 글은 내 드라이브의 비공개 파일 한 개에 모아 둡니다. */
function loadPosts_() {
  const id = PropertiesService.getScriptProperties().getProperty('POSTS');
  return id ? JSON.parse(DriveApp.getFileById(id).getBlob().getDataAsString('UTF-8')) : { files: {}, posts: [] };
}
function storePosts_(db) {
  const props = PropertiesService.getScriptProperties(), id = props.getProperty('POSTS'), text = JSON.stringify(db);
  if (id) DriveApp.getFileById(id).setContent(text);
  else props.setProperty('POSTS', DriveApp.createFile('홈페이지_게시글_보관(지우지 마세요).json', text, 'application/json').getId());
  CacheService.getScriptCache().remove('posts');
}
function eachFile_(query, f) { const it = DriveApp.searchFiles(query); while (it.hasNext()) f(it.next()); }

/** 새 원고를 찾아 후보에 넣고, 새 후보 수를 돌려줍니다. */
function scanPosts_() {
  const db = loadPosts_(), today = fmt_(new Date(), 'yyyy-MM-dd'), have = {}, before = db.posts.length;
  let read = 0;
  db.posts.forEach(p => have[p.k] = 1);
  const add = (p, d, name) => {
    if (!p.t || !p.x.length) return;
    const k = md5_(p.t); if (have[k]) return; have[k] = 1;
    const ok = !POST_SKIP.test(p.t);
    db.posts.push({ k: k, t: p.t, s: topic_(name + ' ' + p.t), d: d, x: p.x, ok: ok, st: POST_AUTO ? (ok ? 'yes' : 'no') : '' });
  };
  const fresh = f => {                                   // 이미 읽었고 바뀌지 않은 파일은 건너뜀
    const v = String(f.getLastUpdated().getTime()); if (db.files[f.getId()] === v) return false;
    db.files[f.getId()] = v; read++; return true;
  };
  eachFile_("title contains '현장에밑줄을긋다' and trashed = false", f => {
    const m = f.getName().match(POST_DOCX); if (!m) return;
    const start = m[1] + '-' + m[2] + '-' + m[3];
    if (start < addDays_(today, -10) || start > addDays_(today, 4) || !fresh(f)) return;
    readDocx_(f.getBlob()).forEach((p, i) => add(p, addDays_(start, i), ''));
  });
  eachFile_("mimeType = 'text/markdown' and trashed = false and modifiedDate > '" + addDays_(today, -30) + "T00:00:00'", f => {
    const m = f.getName().match(POST_MD); if (!m || !fresh(f)) return;
    add(readMd_(f.getBlob().getDataAsString('UTF-8')), '', m[1]);
  });
  if (POST_AUTO) spread_(db, today);
  if (read) storePosts_(db);
  return db.posts.length - before;
}
/** 날짜가 없는 글은 확정한 날부터 하루 한 편씩 비어 있는 평일에 놓습니다. */
function spread_(db, today) {
  const used = {}; db.posts.forEach(p => { if (p.st === 'yes' && p.d) used[p.d] = 1; });
  let d = today;
  db.posts.forEach(p => { if (p.st !== 'yes' || p.d) return; while (used[d] || new Date(d + 'T00:00:00Z').getUTCDay() % 6 === 0) d = addDays_(d, 1); p.d = d; used[d] = 1; });
}
function publicPosts_() {
  const today = fmt_(new Date(), 'yyyy-MM-dd');
  return loadPosts_().posts.filter(p => p.st === 'yes' && p.d && p.d <= today).sort((a, b) => a.d < b.d ? 1 : -1).slice(0, POST_SHOW).map(p => ({ t: p.t, s: p.s, d: p.d, x: p.x }));
}

function sendPosts_() {
  const added = scanPosts_(), url = PropertiesService.getScriptProperties().getProperty('URL');
  if (!added || !url || POST_AUTO) return;
  const list = loadPosts_().posts.filter(p => !p.st);
  MailApp.sendEmail({
    to: MAIL_TO, name: '행복한변화연구소 홈페이지', subject: '[글 확인] 홈페이지에 올릴 글 후보 ' + list.length + '편',
    body: ['드라이브에서 새 원고를 찾았습니다. 기업 고객에게 맞는 글은 미리 골라 두었습니다.', '확정하기 전까지는 홈페이지에 나타나지 않습니다.', '', ...list.slice(0, 40).map(p => (p.ok ? '[추천] ' : '[제외] ') + p.t), '', '확인하고 확정하기', url + '?pick=' + token_(), '', '이 주소로 글을 고를 수 있으니 다른 분께 전달하지 마세요.'].join('\n')
  });
}
function postPage_(token) {
  const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';'), all = loadPosts_().posts;
  const row = p => '<label><input type="checkbox" data-k="' + p.k + '"' + ((p.st ? p.st === 'yes' : p.ok) ? ' checked' : '') + '><span><b>' + esc(p.t) + '</b>' + POST_TOPIC[p.s] + ' · ' + (p.d ? p.d.replace(/-0?/g, '.') : '확정한 날부터 차례로') + '</span></label>';
  const now = all.filter(p => !p.st), done = all.filter(p => p.st).slice(-40).reverse();
  return '<!doctype html><html lang="ko"><style>body{margin:0;padding:24px 18px 110px;font:17px/1.6 "Apple SD Gothic Neo","Malgun Gothic",sans-serif;color:#1d1816;max-width:680px;margin:auto;word-break:keep-all}h1{font-size:25px;margin:0 0 6px}p{margin:0 0 18px;color:#5a504a}label{display:flex;gap:14px;align-items:flex-start;border-top:1px solid #d9d0c9;padding:14px 0;cursor:pointer}label span{min-width:0;overflow-wrap:anywhere;font-size:15px}label b{display:block;font-size:17px}input{width:24px;height:24px;flex:none;margin:2px 0 0;accent-color:#7a1f2e}summary{padding:16px 0;font-weight:700;cursor:pointer}details{border-top:1px solid #d9d0c9}div{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #d9d0c9;padding:12px 18px}button{width:100%;min-height:52px;font-size:17px;font-weight:700;color:#fff;background:#7a1f2e;border:0;border-radius:4px}button:disabled{opacity:.6}</style>' +
    '<h1>홈페이지에 올릴 글</h1><p>' + (now.length ? '표시된 글이 홈페이지에 올라갑니다. 올리지 않을 글은 표시를 지워 주세요.' : '새로 확인할 글이 없습니다. 이미 정한 글은 아래에서 바꿀 수 있습니다.') + '</p>' + now.map(row).join('') +
    (done.length ? '<details><summary>이미 정한 글 ' + done.length + '편</summary>' + done.map(row).join('') + '</details>' : '') +
    '<div><button id="go">확정하고 홈페이지에 반영</button></div><script>document.getElementById("go").onclick=function(){var b=this,c={};document.querySelectorAll("input").forEach(function(s){c[s.dataset.k]=s.checked});b.disabled=true;b.textContent="반영하는 중";google.script.run.withSuccessHandler(function(n){b.textContent=n<0?"반영하지 못했습니다. 메일의 주소로 다시 열어 주세요":"반영했습니다. 올릴 글 "+n+"편";b.disabled=false}).withFailureHandler(function(){b.textContent="반영하지 못했습니다. 다시 눌러 주세요";b.disabled=false}).savePosts("' + token + '",c)}</script></html>';
}
function savePosts(token, choices) {
  const right = PropertiesService.getScriptProperties().getProperty('TOKEN');
  if (!right || token !== right) return -1;
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    const db = loadPosts_();
    db.posts.forEach(p => { if (typeof choices[p.k] === 'boolean') p.st = choices[p.k] ? 'yes' : 'no'; });
    spread_(db, fmt_(new Date(), 'yyyy-MM-dd')); storePosts_(db);
    return db.posts.filter(p => choices[p.k] === true).length;
  } finally { lock.releaseLock(); }
}

/** 배포 전에 한 번 실행합니다. 권한을 허용하고, 매일 확인을 예약하고, 네이버 메일로 시험 메일을 보냅니다. */
function 처음_한번_실행() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === '매일_일정_확인').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('매일_일정_확인').timeBased().everyDays(1).atHour(CHECK_HOUR).inTimezone(TZ).create();
  Logger.log('앞으로 12개월 일정 ' + items_().length + '건을 읽었습니다.');
  Logger.log('드라이브에서 새 글 후보 ' + scanPosts_() + '편을 찾았습니다.');
  MailApp.sendEmail(MAIL_TO, '[홈페이지 연결 시험] 메일이 도착했습니다', '이 메일이 보이면 메일 연결이 된 것입니다. 이어서 안내서의 배포 순서를 진행해 주세요.');
}
