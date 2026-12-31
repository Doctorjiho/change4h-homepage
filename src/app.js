{
const S = window.SITE || {}, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

/* 모바일 메뉴 */
const menu = $('#menu'), nav = $('#nav');
if (menu) menu.addEventListener('click', () => {
  const on = nav.classList.toggle('on'); menu.setAttribute('aria-expanded', on); menu.textContent = on ? '닫기' : '메뉴';
});

/* 교육과정 대상별, 글 주제별 보기 */
let who = 'all';
const filter = () => {
  $$('.course,.item,.day').forEach(c => c.hidden = who !== 'all' && !c.dataset.who.split(' ').includes(who));
  const d = $('#daily'); if (d) d.hidden = !$('.day:not([hidden])', d);
};
$$('.chips button').forEach(b => b.addEventListener('click', () => {
  $$('.chips button').forEach(x => x.setAttribute('aria-pressed', x === b));
  who = b.dataset.who; filter();
}));

const topic = new URLSearchParams(location.search).get('topic'), chip = topic && $$('.chips button').find(b => b.dataset.who === topic);
if (chip) chip.click();

/* 드라이브에서 가져온 짧은 글: 연결되면 최신 글로 바꾸고, 실패하면 들어 있던 글을 그대로 둠 */
const days = $('#days');
if (days && S.endpoint) {
  const names = { ai: 'AI 교육과 업무 적용', culture: '조직문화와 변화', teach: '현장에서 가르치기' }, tags = { p: 'p', h: 'h4', q: 'blockquote', l: 'p' };
  const el = (t, text, kids = []) => { const n = document.createElement(t); if (text) n.textContent = text; n.append(...kids); return n; };
  const block = ([t, v]) => {
    if (t !== 't') return el(tags[t] || 'p', String(v));
    const box = el('div', '', [el('table', '', v.map(r => el('tr', '', r.map(c => el('td', String(c))))))]); box.className = 'tb'; return box;
  };
  const stop = new AbortController(), t = setTimeout(() => stop.abort(), 15000);
  fetch(S.endpoint + '?posts=1', { signal: stop.signal }).then(r => r.json()).then(d => {
    const list = d.ok && d.posts.filter(p => names[p.s] && /^\d{4}-\d\d-\d\d$/.test(p.d)).map(p => {
      const [y, m, n] = p.d.split('-').map(Number), tag = el('span', names[p.s]), time = el('time', y + '년 ' + m + '월 ' + n + '일');
      tag.className = 'tag'; time.dateTime = p.d;
      const x = el('details', '', [el('summary', '', [tag, ' ', time, el('b', p.t)]), el('div', '', p.x.map(block))]); x.className = 'day'; x.dataset.who = p.s; return x;
    });
    if (list && list.length && !$('.day[open]')) { days.replaceChildren(...list); filter(); }
  }).catch(() => {}).finally(() => clearTimeout(t));
}

/* 일정 확인 달력 */
const cal = $('#cal'), pad = n => String(n).padStart(2, '0');
const key = (y, m, d) => y + '-' + pad(m + 1) + '-' + pad(d);
const now = new Date(), day = n => { const d = new Date(now); d.setDate(d.getDate() + n); return d; }, k0 = d => key(d.getFullYear(), d.getMonth(), d.getDate());
const today = k0(now), soon = k0(day(3)); // 준비 기간을 고려해 3일 뒤부터 문의 가능으로 표시
let busy = (S.snapshot && S.snapshot.busy) || {}, state = S.endpoint ? 'loading' : 'snapshot', picked = '', ym = now.getFullYear() * 12 + now.getMonth();
const first = ym, last = ym + 11;
if (day(7).getMonth() !== now.getMonth()) ym++; // 월말에는 다음 달부터 보여 줌
const say = k => { const [y, m, d] = k.split('-').map(Number); return y + '년 ' + m + '월 ' + d + '일(' + '일월화수목금토'[new Date(y, m - 1, d).getDay()] + ')'; };

function draw() {
  if (!cal) return;
  const y = Math.floor(ym / 12), m = ym % 12, start = new Date(y, m, 1).getDay(), n = new Date(y, m + 1, 0).getDate();
  let cells = Array(start).fill('<td></td>');
  for (let d = 1; d <= n; d++) {
    const k = key(y, m, d), w = (start + d - 1) % 7, b = busy[k], h = (S.holidays || {})[k];
    let c;
    if (k < today) c = '<span class="off">' + d + '</span>';
    else if (b === 'full') c = '<span class="busy" aria-label="' + say(k) + ' 마감">' + d + '<small>마감</small></span>';
    else if (h) c = '<span class="off">' + d + '<small>' + h + '</small></span>';
    else if (k < soon || state === 'loading') c = '<span class="off">' + d + '</span>';
    else if (b === 'am' || b === 'pm') c = '<button type="button" class="half ' + b + '" data-k="' + k + '" aria-pressed="' + (k === picked) + '" aria-label="' + say(k) + (b === 'am' ? ' 오후' : ' 오전') + ' 문의 가능">' + d + '<small>' + (b === 'am' ? '오후' : '오전') + '</small></button>';
    else if (w === 0 || w === 6) c = '<span class="off">' + d + '<small>협의</small></span>';
    else c = '<button type="button" class="open" data-k="' + k + '" aria-pressed="' + (k === picked) + '" aria-label="' + say(k) + ' 문의 가능">' + d + '</button>';
    cells.push('<td>' + c + '</td>');
  }
  while (cells.length % 7) cells.push('<td></td>');
  let rows = ''; for (let i = 0; i < cells.length; i += 7) rows += '<tr>' + cells.slice(i, i + 7).join('') + '</tr>';
  const src = state === 'live' ? '소장의 일정과 연결된 달력입니다.' : state === 'loading' ? '일정을 불러오는 중입니다.'
    : say(S.snapshot.date) + ' 기준 일정입니다. 최신 일정은 문의 주시면 바로 확인해 드립니다.';
  cal.innerHTML = '<div class="bar"><button type="button" data-go="-1" aria-label="이전 달"' + (ym <= first ? ' disabled' : '') + '>‹</button><b aria-live="polite">' + y + '년 ' + (m + 1) + '월</b><button type="button" data-go="1" aria-label="다음 달"' + (ym >= last ? ' disabled' : '') + '>›</button></div>'
    + '<table><thead><tr>' + [...'일월화수목금토'].map(x => '<th scope="col">' + x + '</th>').join('') + '</tr></thead><tbody>' + rows + '</tbody></table>'
    + '<p class="note">와인색은 마감된 날, 테두리가 있는 날은 문의할 수 있는 날입니다. ' + src + '</p>';
}
if (cal) {
  draw();
  cal.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.go) { const g = b.dataset.go; ym = Math.min(last, Math.max(first, ym + +g)); draw(); const nb = $('[data-go="' + g + '"]', cal); if (nb && !nb.disabled) nb.focus(); return; }
    const k = b.dataset.k; if (!k) return;
    const f = $('#f-date');
    if (!f) { location.href = 'contact.html?date=' + k + '#form'; return; }
    picked = k; draw(); f.value = say(k); const nb = $('[data-k="' + k + '"]', cal); if (nb) nb.focus();
    $('#picked').textContent = say(k) + '을 희망일로 넣었습니다.';
  });
  if (S.endpoint) {
    const stop = new AbortController(), t = setTimeout(() => stop.abort(), 9000);
    fetch(S.endpoint, { signal: stop.signal }).then(r => r.json()).then(d => {
      if (!d || !d.ok || typeof d.busy !== 'object') throw 0;
      busy = {}; for (const k in d.busy) if (/^\d{4}-\d\d-\d\d$/.test(k)) busy[k] = d.busy[k];
      state = 'live'; draw();
    }).catch(() => { state = 'snapshot'; draw(); }).finally(() => clearTimeout(t));
  }
}

/* 품의서용 요약 */
const sum = $('#sum');
if (sum) {
  const c = $('#copysum'), p = $('#print'); c.hidden = p.hidden = false;
  p.addEventListener('click', () => window.print());
  c.addEventListener('click', async () => {
    const t = $$('div', sum).map(d => d.children[0].textContent + ': ' + d.children[1].textContent).join('\n') + '\n' + location.href.split(/[?#]/)[0];
    try { await navigator.clipboard.writeText(t); $('#sumsay').textContent = '복사했습니다. 품의서에 붙여 넣으세요.'; }
    catch (e) { getSelection().selectAllChildren(sum); $('#sumsay').textContent = '요약을 선택해 두었습니다. Ctrl+C를 눌러 복사해 주세요.'; }
  });
}

/* 문의 */
const form = $('#ask');
if (form) {
  const q = new URLSearchParams(location.search), msg = $('#msg'), send = $('#send'), copy = $('#copybox');
  const f = id => $('#f-' + id);
  if (q.get('date') && /^\d{4}-\d\d-\d\d$/.test(q.get('date'))) { picked = q.get('date'); f('date').value = say(picked); const [y, m] = picked.split('-'); ym = Math.min(last, Math.max(first, y * 12 + +m - 1)); draw(); }
  if (q.get('course')) [...f('course').options].forEach(o => { if (o.dataset.id === q.get('course')) o.selected = true; });
  // 실제 홈페이지 주소에서만 온라인 접수를 씁니다. 미리보기에서는 메일로 보냅니다.
  const online = S.endpoint || /(^|\.)change4h\.com$|\.netlify\.app$/.test(location.hostname);
  if (!online) send.textContent = '메일로 문의 보내기';
  const body = v => ['이름: ' + v.name, '소속: ' + v.org, '이메일: ' + v.email, '연락처: ' + (v.tel || '-'), '관심 분야: ' + v.course, '희망일: ' + (v.date || '-'), '인원·시간: ' + (v.size || '-'), '', v.text].join('\n');
  const show = (t, bad) => { msg.textContent = t; msg.className = 'full' + (bad ? ' bad' : ''); };
  const byMail = (v, lead) => {
    const subject = '[홈페이지 문의] ' + v.org + ' ' + v.name;
    copy.hidden = false; copy.querySelector('textarea').value = '제목: ' + subject + '\n\n' + body(v);
    show(lead + '\n메일이 열리지 않으면 아래 내용을 복사해 ' + S.email + ' 로 보내 주세요.', false);
    location.href = 'mailto:' + S.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body(v));
  };
  form.addEventListener('submit', async e => {
    e.preventDefault(); copy.hidden = true;
    const v = {}; ['name', 'org', 'email', 'tel', 'course', 'date', 'size', 'text', 'web'].forEach(k => v[k] = f(k).value.trim());
    const wrong = [['name', !v.name, '이름을 적어 주세요.'], ['org', !v.org, '소속을 적어 주세요.'], ['email', !/^\S+@\S+\.\S+$/.test(v.email), '회신받을 이메일 주소를 확인해 주세요.'], ['text', !v.text, '문의 내용을 적어 주세요.'], ['ok', !f('ok').checked, '개인정보 수집·이용에 동의해 주세요.']];
    wrong.forEach(w => f(w[0]).setAttribute('aria-invalid', w[1]));
    const w = wrong.find(x => x[1]); if (w) { show(w[2], true); f(w[0]).focus(); return; }
    if (!online) { byMail(v, '메일 앱에 문의 내용을 채워 두었습니다. 보내기를 눌러야 접수됩니다.'); return; }
    const label = send.textContent; send.disabled = true; send.textContent = '보내는 중';
    try {
      const stop = new AbortController(), t = setTimeout(() => stop.abort(), 20000);
      const r = S.endpoint ? await fetch(S.endpoint, { method: 'POST', body: JSON.stringify(v), signal: stop.signal }).then(x => x.json())
        : await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString(), signal: stop.signal });
      clearTimeout(t); if (!r.ok) throw 0;
      form.reset(); picked = ''; draw(); $('#picked').textContent = ''; show('문의가 접수되었습니다. 남겨 주신 이메일로 회신드리겠습니다.');
    } catch (err) { byMail(v, '지금은 바로 접수하지 못해 메일로 보내실 수 있게 준비했습니다.'); }
    send.disabled = false; send.textContent = label;
  });
  $('#copy').addEventListener('click', async () => {
    const t = copy.querySelector('textarea'); t.select();
    try { await navigator.clipboard.writeText(t.value); $('#copy').textContent = '복사했습니다'; } catch (e) { $('#copy').textContent = '선택된 글을 복사해 주세요'; }
  });
}
}
