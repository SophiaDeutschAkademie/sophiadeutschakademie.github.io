/* SODA GRAMMATIK · 여는 화면
   - SODA GRAMMATIK의 내용(페이지·음성·글꼴)은 비공개 저장소 SODA-GRAMMATIK-KURS에 있고, 서버(Cloudflare Worker soda-grammatik-kurs)가
     학습 포탈에 로그인한 사람에게만 보냅니다. 이 폴더에는 같은 주소로 들어온 사람을 확인하고 서버에서 페이지를 받아 보여 주는 이 스크립트와
     주소마다 하나씩 있는 빈 화면(html)만 있습니다. 내용은 여기에 넣지 않습니다.
   - 순서: 포탈 로그인(localStorage 'soda-portal:session') 확인 → 서버에서 출입증 받기(13시간, 'soda-portal:gk'에 둠) → 페이지 받기 → 이 화면을 그 페이지로 바꿈.
     주소가 그대로라서 학생이 저장한 답안(localStorage)과 책갈피, 다른 학습 앱에서 오는 링크가 그대로 이어집니다.
   - 로그인이 없으면 포탈 로그인 화면으로 보내고, 로그인하면 보던 주소로 돌아옵니다. 로그인한 뒤 선생님이 학생 파일을 새로 저장해
     저장된 키로 열리지 않으면 relogin=1을 붙여 비밀번호를 다시 받습니다.
   - 인터넷이 끊겼을 때는 이 기기에 남아 있는 페이지를 보여 줍니다(로그인과 출입증이 살아 있는 동안). */
(function () {
  'use strict';
  if (window.SODA_GK_ZUGANG) return;
  window.SODA_GK_ZUGANG = 1;
  var D = document, W = window, L = location, R = D.documentElement;
  var API = 'https://soda-grammatik-kurs.windschlaf.workers.dev';
  if (W.SODA_GK_API && /^https?:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(L.origin)) API = String(W.SODA_GK_API).replace(/\/+$/, ''); // 내 컴퓨터에서 시험할 때만
  var SRC = (D.currentScript && D.currentScript.src) || '';
  var BASE = SRC ? SRC.replace(/^[a-z]+:\/\/[^\/]+/i, '').replace(/[^\/]*$/, '') : '/SODA-GRAMMATIK-KURS/';
  var PORTAL = '/SODA-LERNPORTAL/', SKEY = 'soda-portal:session', TKEY = 'soda-portal:gk';

  function read(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } }
  function write(k, o) { try { if (o) localStorage.setItem(k, JSON.stringify(o)); else localStorage.removeItem(k); } catch (e) {} }
  function session() { var s = read(SKEY); return s && s.v === 1 && s.sid && s.k && s.exp > Date.now() ? s : null; }
  function login(again) { L.replace(PORTAL + '?next=' + encodeURIComponent(L.pathname + L.search + L.hash) + (again ? '&relogin=1' : '')); }

  /* 기다리는 동안의 화면. 문법 사이트에서 고른 밝은/어두운 화면을 따릅니다 */
  var light = false;
  try { light = localStorage.getItem('soda-gk-theme') === 'light'; } catch (e) {}
  R.style.background = light ? '#FAFAF8' : '#14161C';
  R.style.colorScheme = light ? 'light' : 'dark';
  var timer = 0;
  function notice(text, links) {
    clearTimeout(timer);
    if (!D.body) { D.addEventListener('DOMContentLoaded', function () { notice(text, links); }); return; }
    var box = D.createElement('div'), p = D.createElement('p'), ink = light ? '#384568' : '#DDE2F2';
    box.style.cssText = 'box-sizing:border-box;min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;padding:32px 24px;text-align:center;color:' + ink
      + ';font:500 16px/1.7 "Pretendard Variable",Pretendard,"Noto Sans KR",system-ui,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;word-break:keep-all';
    p.style.cssText = 'margin:0;max-width:420px';
    p.setAttribute('role', 'status');
    p.textContent = text;
    box.appendChild(p);
    (links || []).forEach(function (x) {
      var b = D.createElement(typeof x[1] === 'string' ? 'a' : 'button');
      b.textContent = x[0];
      if (typeof x[1] === 'string') b.href = x[1]; else { b.type = 'button'; b.addEventListener('click', x[1]); }
      b.style.cssText = 'display:inline-block;min-width:160px;padding:11px 20px;border-radius:10px;border:1px solid ' + ink + ';background:transparent;color:' + ink + ';font:inherit;font-weight:700;text-decoration:none;cursor:pointer';
      box.appendChild(b);
    });
    D.body.style.margin = '0';
    D.body.textContent = '';
    D.body.appendChild(box);
  }
  function waiting() {
    clearTimeout(timer);
    timer = setTimeout(function () {
      notice('불러오는 중입니다.');
      timer = setTimeout(function () { notice('불러오는 데 시간이 걸리고 있습니다. 인터넷 연결을 확인해 주십시오.', [['다시 시도', retry]]); }, 12000);
    }, 700);
  }
  function retry() { L.reload(); }

  /* 출입증: 지금 로그인(학생 파일 id와 로그인 시각)에서 받은 것만 씁니다 */
  function token(s) {
    var t = read(TKEY);
    if (t && t.tok && t.sid === s.sid && t.at === s.at && t.exp > Date.now() + 60000) return Promise.resolve(t.tok);
    return fetch(API + '/token', { method: 'POST', headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify({ sid: s.sid, k: s.k }), credentials: 'omit' }).then(function (r) {
      if (r.status === 401 || r.status === 404) throw { why: 'login' };
      if (r.status !== 200) throw { why: 'server' };
      return r.json().then(function (j) { write(TKEY, { sid: s.sid, at: s.at, tok: j.tok, exp: j.exp }); return j.tok; });
    });
  }
  var path = L.pathname.slice(BASE.length);
  if (!path || /\/$/.test(path)) path += 'index.html';
  function page(tok) {
    var u = API + '/p/' + path, h = { Accept: 'text/html;soda=' + tok }; // Authorization 머리글과 달리 브라우저가 사전 요청(OPTIONS)을 보내지 않습니다
    return fetch(u, { headers: h, credentials: 'omit' }).catch(function (e) {
      return fetch(u, { headers: h, credentials: 'omit', cache: 'force-cache' }); // 연결되지 않으면 이 기기에 남아 있는 것
    });
  }
  /* 받은 페이지로 이 화면을 바꿉니다. 이 화면이 다 열린 뒤에 바꿔야 새 페이지의 load·DOMContentLoaded가 제때 일어납니다 */
  function show(html) {
    clearTimeout(timer);
    function put() { D.open(); D.write(html); D.close(); }
    if (D.readyState === 'complete') put();
    else W.addEventListener('load', function () { setTimeout(put, 0); });
  }

  var round = 0;
  function run() {
    var s = session();
    if (!s) { login(false); return; }
    waiting();
    token(s).then(page).then(function (r) {
      if (r.status === 200) return r.text().then(show);
      if (r.status === 404) { notice('이 주소에는 페이지가 없습니다.', [['목차로 가기', BASE + '#toc']]); return; }
      if (r.status === 401 && round++ < 1) { write(TKEY, null); run(); return; } // 출입증이 끝났으면 한 번 새로 받습니다
      throw { why: 'server' };
    }).catch(function (e) {
      var why = e && e.why;
      if (why === 'login') {
        if (!s.t) { login(true); return; }
        notice('선생님 로그인을 확인하지 못했습니다. 학습 포탈의 관리자 화면에서 SODA GRAMMATIK 버튼으로 다시 열어 주십시오.', [['학습 포탈로 가기', PORTAL], ['다시 시도', retry]]);
      } else if (why === 'server') {
        notice('서버가 잠시 응답하지 않습니다. 잠시 뒤에 다시 시도해 주십시오.', [['다시 시도', retry]]);
      } else {
        if (round++ < 1) { setTimeout(run, 1200); return; }
        notice('페이지를 불러오지 못했습니다. 인터넷 연결을 확인한 뒤 다시 시도해 주십시오.', [['다시 시도', retry]]);
      }
    });
  }
  run();
})();
