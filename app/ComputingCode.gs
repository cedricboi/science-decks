/* ================================================================== */
/* Computing: the Spreadsheet Coaches, students' files and their PINs   */
/* ================================================================== */
//
// Release 28, and from release 52 an ordinary class (the end of this file):
//   - Every file a Coach checks is saved in Drive: Worksheet Hub > Computing > class > sub-chapter > student code, and
//     named with the code, never the name. Every try is kept. The "Computing files" tab of the Hub sheet lists them.
//   - The Coaches (one HTML file per sub-chapter) and their Excel task files stay private: they sit in the teacher's
//     Drive, in Worksheet Hub > Computing > Coaches and task files. computing.json on the lesson site only lists their
//     names. Students download a Coach from the Computing page, open it on their laptop and sign in once inside it.
//     The teacher opens each Coach to a class in the Teacher Hub's Computing tab.
//   - Release 47: the interactive textbooks (kind 'book' in computing.json). Their activities are not Excel files
//     (scene missions, picture questions, drag and drop, a boss game), so each one is a row in the "Computing progress"
//     tab, one row per student and activity, kept up to date with the best score and the number of tries. The textbook
//     reads its own rows back, so a student who opens it on another laptop carries on where they were.
//
// One web address, as before:
//   /exec?computing        the students' computing page
//   doPost { api: 'cmp' }  the Coaches: sign in, save a checked file, list files, save and read back textbook progress

var CMP_ROSTER_TAB = 'Computing students';
var CMP_LOG_TAB = 'Computing files';
var CMP_LOG_COLS = ['Saved at', 'Class', 'Code', 'Coach', 'Part', 'Part name', 'Try', 'Score', 'Out of', 'File name', 'File ID', 'Upload ID'];
var CMP_PROG_TAB = 'Computing progress';
var CMP_PROG_COLS = ['When', 'Class', 'Code', 'Book', 'Activity', 'Kind', 'Score', 'Of', 'Tries', 'UID'];
var CMP_PROG_KINDS = ['mission', 'mcq', 'dnd', 'tf', 'order', 'game', 'section'];
var CMP_PROG_MAX = 60;                   // activities in one 'progress' call
var CMP_FOLDER = 'Computing';
var CMP_MAX_BYTES = 8 * 1024 * 1024;     // an Excel file from a Coach task is far smaller than this
var CMP_ASSETS = 'Coaches and task files';
var CMP_CATALOG_RAW = 'https://raw.githubusercontent.com/cedricboi/science-decks/main/computing.json';

/* ---------- the class list ---------- */

function cmpSs_() { hubSheet_(TABS.students.name); return HUB_SS_; }
function cmpTab_(name, headers) {
  var ss = cmpSs_(), sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.getRange(1, 1, 1, headers.length).setValues([headers]).setFontWeight('bold').setBackground('#e8f3ec');
    sh.setFrozenRows(1);
  }
  return sh;
}
function cmpRosterSheet_() { return cmpTab_(CMP_ROSTER_TAB, ['Class', 'Reg No', 'Name', 'Code']); }
function cmpNormClass_(c) { return String(c || '').trim().toUpperCase().replace(/\s+/g, ''); }

function cmpFind_(cls, name) {
  var list = cmpRoster_()[cmpNormClass_(cls)] || [];
  for (var i = 0; i < list.length; i++) if (list[i].name === name) return list[i];
  return null;
}
/* The name as typed, matched like learnwithmrcedric's (capitals, spaces and word order do not matter; two words of a
   long name are enough when they fit one student only). The class list never leaves the server. */
function cmpTyped_(cls, typed) {
  var key = cmpNormClass_(cls), tw = nameWords_(typed);
  if (!cmpRoster_()[key] || !tw.length || String(typed).length > 120) return null;
  var tj = tw.join(''), ts = tw.slice().sort().join(' '), exact = [], part = [];
  cmpRoster_()[key].forEach(function (s) {
    var w = nameWords_(s.name);
    if (w.slice().sort().join(' ') === ts || w.join('') === tj) exact.push(s);
    else if (tw.length >= 2 && tw.every(function (x) { return w.indexOf(x) >= 0; })) part.push(s);
  });
  var hit = exact.length === 1 ? exact[0] : !exact.length && part.length === 1 ? part[0] : null;
  // the same account as learnwithmrcedric's (release 52)
  return hit ? { cls: key, plain: key, name: hit.name, reg: hit.reg, code: hit.code } : null;
}

/* ---------- PINs and tickets ---------- */

function cmpIssue_(who, v) {
  var p = b64u_(Utilities.newBlob(JSON.stringify({ k: 'cmp', c: who.plain, n: who.name, v: v || 0, t: Date.now() })).getBytes());
  return 'ct1.' + p + '.' + stSign_('cmp|' + p);
}
/* The student a computing ticket belongs to, or null (signed out, PIN reset, too old, or no longer on the list). */
function cmpCheck_(ct) {
  var m = /^ct1\.([A-Za-z0-9_-]{8,600})\.([A-Za-z0-9_-]{32})$/.exec(String(ct || ''));
  if (!m || stSign_('cmp|' + m[1]) !== m[2]) return null;
  var x = null;
  try { x = JSON.parse(unb64u_(m[1])); } catch (err) { return null; }
  if (!x || x.k !== 'cmp' || !x.c || !x.n || !(Date.now() - x.t < ST_DAYS * 86400000)) return null;
  var id = acctId_(x.c, x.n), cache = CacheService.getScriptCache(), ver = cache.get('sv_' + id);
  if (ver === null || ver === undefined) { var a = acctGet_(id); ver = a ? String(a.v || 0) : '-'; cachePut_('sv_' + id, ver, 21600); }
  if (String(ver) !== String(x.v || 0)) return null;
  var s = cmpFind_(x.c, x.n);
  if (!s) return null;
  return { cls: cmpNormClass_(x.c), name: s.name, code: s.code, id: id };
}
function cmpWho_(ct) {
  var who = cmpCheck_(ct);
  if (!who) throw new Error('SIGNED_OUT: Sign in again with your name and password.');
  return who;
}
function cmpOut_(who, v) { return { ok: true, ct: cmpIssue_(who, v), cls: who.plain, name: who.name }; }
var CMP_NOMATCH_PIN = 'That name and PIN do not match. Type your name as it is on the class list. First time here? Choose Set up my PIN.';

function apiCmpInfo() { return { classes: cmpClasses_(), questions: ST_QUESTIONS }; }
function apiCmpSignIn(cls, typed, pin) {
  var who = cmpTyped_(cls, typed), ncls = cmpNormClass_(cls);
  var left = stTryAny_('stf_', who, ncls, typed);
  var id = who ? acctId_(who.cls, who.name) : '', a = who ? acctGet_(id) : null;
  if (!who || !a || !a.ph || stHash_(a.s, String(pin == null ? '' : pin).trim()) !== a.ph) throw new Error(stNoMatch_('stf_', left, CMP_NOMATCH_PIN));
  stClear_('stf_', id);
  return cmpOut_(who, a.v);
}
/* Release 33: the name and a password, without the class, as for Science (see apiStSignIn2). */
var CMP_NOMATCH_PASS = 'That name and password do not match. Type your full name as it is on the class list. It is the same password as learnwithmrcedric.';
function apiCmpSignIn2(typed, pass, cls) {
  if (!nameWords_(typed).length) throw new Error('Type your name.');
  if (!String(pass == null ? '' : pass).trim()) throw new Error('Type your password.');
  var all = cls ? [cmpTyped_(cls, typed)].filter(Boolean) : cmpClasses_().map(function (c) { return cmpTyped_(c, typed); }).filter(Boolean);
  var m = stMatchPass_(all, typed, pass, CMP_NOMATCH_PASS, '*');
  if (m.needClass) return { needClass: m.needClass };
  var out = cmpOut_(m.hit, acctGet_(acctId_(m.hit.cls, m.hit.name)).v);
  out.weak = m.weak;
  return out;
}
function apiCmpChangePass(ct, oldPass, newPass) {
  var w = cmpWho_(ct), id = w.id;
  newPass = stPassOk_(newPass, w.name);
  var left = stTry_('stf_', id), a = acctGet_(id);
  if (!a || !a.ph || stHash_(a.s, String(oldPass == null ? '' : oldPass).trim()) !== a.ph) throw new Error(stNoMatch_('stf_', left, 'Your current password is not right.'));
  return withLock_(function () {
    var b = acctGet_(id) || a;
    b.ph = stHash_(b.s, newPass); b.v = (Number(b.v) || 0) + 1; b.at = Date.now();
    acctPut_(id, b);
    stClear_('stf_', id);
    cachePut_('sv_' + id, String(b.v), 21600);
    return cmpOut_({ cls: w.cls, plain: w.cls, name: w.name }, b.v);
  }, 10000);
}
/* The first time: the name and the register number, then a password and a security question. */
function apiCmpSetup(cls, typed, reg, pin, q, answer) {
  pin = stPassOk_(pin, typed);
  q = Math.round(Number(q));
  if (!(q >= 0 && q < ST_QUESTIONS.length)) throw new Error('Choose a question.');
  var ans = stAnswer_(answer);
  if (ans.length < 2) throw new Error('Type an answer to your question that you will remember.');
  if (!nameWords_(typed).length) throw new Error('Type your name.');
  if (!cmpRoster_()[cmpNormClass_(cls)]) throw new Error('Choose your class.');
  var who = cmpTyped_(cls, typed), regTyped = String(reg == null ? '' : reg).trim().replace(/^0+(?=\d)/, '');
  if (!regTyped) throw new Error('Type your register number. No register number? Ask your teacher.');
  var left = stTryAny_('srf_', who, cmpNormClass_(cls), typed);
  if (!who || !who.reg || regTyped !== String(who.reg).trim().replace(/^0+(?=\d)/, '')) {
    throw new Error(left > 0 ? 'That name and register number do not match the class list. ' + left + (left === 1 ? ' try' : ' tries') + ' left.' : 'That name and register number do not match. Ask your teacher to reset your password.');
  }
  var id = acctId_(who.cls, who.name);
  return withLock_(function () {
    var a = acctGet_(id);
    if (a && a.ph) throw new Error('You already have a password. Go back and sign in, or use Forgot password.');
    var s = Utilities.getUuid().replace(/-/g, ''), v = (a ? Number(a.v) || 0 : 0) + 1;
    acctPut_(id, { c: who.cls, n: who.name, s: s, ph: stHash_(s, pin), q: q, ah: stHash_(s, 'a|' + ans), v: v, at: Date.now() });
    stClear_('srf_', id); stClear_('stf_', id); stClear_('saf_', id);
    return cmpOut_(who, v);
  }, 10000);
}
function apiCmpForgot(cls, typed, q, answer, pin) {
  pin = stPassOk_(pin, typed);
  var who = cmpTyped_(cls, typed);
  var left = stTryAny_('saf_', who, cmpNormClass_(cls), typed);
  var id = who ? acctId_(who.cls, who.name) : '', a = who ? acctGet_(id) : null;
  if (!who || !a || !a.ph || Number(q) !== Number(a.q) || stHash_(a.s, 'a|' + stAnswer_(answer)) !== a.ah) throw new Error(stNoMatch_('saf_', left, 'That name, question and answer do not match.'));
  return withLock_(function () {
    var b = acctGet_(id) || a;
    b.ph = stHash_(b.s, pin); b.v = (Number(b.v) || 0) + 1; b.at = Date.now();
    acctPut_(id, b);
    stClear_('saf_', id); stClear_('stf_', id);
    return cmpOut_(who, b.v);
  }, 10000);
}
function apiCmpMe(ct) { var w = cmpCheck_(ct); return w ? { ok: true, cls: w.cls, name: w.name } : { ok: false }; }
/* Sign out on this laptop only ends the ticket kept there; Sign out everywhere (and a new PIN) ends every ticket. */
function apiCmpSignOutAll(ct) {
  var w = cmpWho_(ct);
  return withLock_(function () { var a = acctGet_(w.id) || {}; a.v = (Number(a.v) || 0) + 1; acctPut_(w.id, a); return { ok: true }; }, 10000);
}

/* ---------- the Coaches on the lesson site ---------- */

/* computing.json: { coaches: [{ id: '8.4', title, chapter, file, parts: [[id, name]], files: [paths] }] }, ten minutes.
   Release 47: an entry may carry kind 'book' (an interactive textbook; the default is 'coach') and an activities list,
   [[id, name, section, kind]], so the Teacher Hub can name the columns of its progress grid (kind is one of
   CMP_PROG_KINDS and may be left out, which means mission). */
function cmpCatalog_() {
  var cache = CacheService.getScriptCache(), hit = cache.get('cmp_cat');
  if (hit) { try { return JSON.parse(hit); } catch (err) { /* read again */ } }
  var cat = { coaches: [] };
  try {
    var res = UrlFetchApp.fetch(CMP_CATALOG_RAW, { muteHttpExceptions: true });
    if (res.getResponseCode() === 200) {
      var r = JSON.parse(res.getContentText('UTF-8'));
      cat.coaches = (Array.isArray(r.coaches) ? r.coaches : []).filter(function (c) { return c && /^[\w.-]{1,12}$/.test(String(c.id || '')); }).slice(0, 80).map(function (c) {
        return { id: String(c.id), kind: c.kind === 'book' ? 'book' : 'coach', title: String(c.title || '').slice(0, 80), chapter: String(c.chapter || '').slice(0, 80), file: String(c.file || '').split('/').pop().slice(0, 120),
          parts: (Array.isArray(c.parts) ? c.parts : []).slice(0, 20).map(function (p) { return [String(p[0]).slice(0, 12), String(p[1] || p[0]).slice(0, 40)]; }),
          files: (Array.isArray(c.files) ? c.files : []).slice(0, 30).map(function (f) { return String(f).split('/').pop().slice(0, 120); }),
          activities: (Array.isArray(c.activities) ? c.activities : []).filter(function (a) { return Array.isArray(a) && /^[\w.-]{1,40}$/.test(String(a[0] || '')); }).slice(0, 120)
            .map(function (a) { return [String(a[0]), String(a[1] || a[0]).slice(0, 60), String(a[2] || '').slice(0, 20), CMP_PROG_KINDS.indexOf(a[3]) >= 0 ? a[3] : 'mission']; }) };
      });
      cachePut_('cmp_cat', JSON.stringify(cat), 600);
      cachePut_('cmp_cat_last', JSON.stringify(cat), 21600);
    } else throw new Error('no catalogue');
  } catch (err) {
    var last = cache.get('cmp_cat_last');
    if (last) { try { cat = JSON.parse(last); } catch (e2) { /* empty */ } }
  }
  return cat;
}
function cmpCoach_(id) { return cmpCatalog_().coaches.filter(function (c) { return c.id === id; })[0] || null; }
function cmpOpenFor_(cls) {
  try { return JSON.parse(PropertiesService.getScriptProperties().getProperty('cmp_open_' + cmpNormClass_(cls)) || '[]'); } catch (err) { return []; }
}

/* ---------- the Coaches and task files, in Drive ---------- */

function cmpAssetFolder_() { return childFolder_(childFolder_(folder_('ROOT'), CMP_FOLDER), CMP_ASSETS); }
/* { file name: file id } of the files in that folder, kept ten minutes. */
function cmpAssets_(fresh) {
  var cache = CacheService.getScriptCache(), hit = fresh ? null : cache.get('cmp_assets');
  if (hit) { try { return JSON.parse(hit); } catch (err) { /* read again */ } }
  var out = {}, it = cmpAssetFolder_().getFiles();
  while (it.hasNext()) { var f = it.next(); if (!f.isTrashed || !f.isTrashed()) out[f.getName()] = f.getId(); }
  cachePut_('cmp_assets', JSON.stringify(out), 600);
  return out;
}
/* A Coach or one of its task files, for a student whose class has that Coach open. */
function apiCmpAsset(ct, coachId, name) {
  var who = cmpWho_(ct), c = cmpCoach_(String(coachId || ''));
  if (!c || cmpOpenFor_(who.cls).indexOf(c.id) < 0) throw new Error('This Coach is not open to your class.');
  return cmpGetAsset_(c, name);
}

/* ---------- saving a checked file ---------- */

function cmpLogSheet_() { return cmpTab_(CMP_LOG_TAB, CMP_LOG_COLS); }
/* Every saved file, as objects. */
function cmpLog_() {
  var sh = cmpLogSheet_(), last = sh.getLastRow();
  if (last < 2) return [];
  return sh.getRange(2, 1, last - 1, CMP_LOG_COLS.length).getValues().map(function (r) {
    return { t: r[0] ? new Date(r[0]).getTime() : 0, cls: cmpNormClass_(r[1]), code: String(r[2]), coach: String(r[3]), part: String(r[4]), partName: String(r[5]),
      n: Number(r[6]) || 1, score: r[7] === '' ? null : Number(r[7]), of: r[8] === '' ? null : Number(r[8]), file: String(r[9]), id: String(r[10]), uid: String(r[11]) };
  });
}
function cmpFolderFor_(who, coachId) {
  var root = childFolder_(folder_('ROOT'), CMP_FOLDER), c = cmpCoach_(coachId);
  var sub = hubClean_(coachId + (c && c.title ? ' ' + c.title : ''));
  return childFolder_(childFolder_(childFolder_(root, who.cls), sub), who.code);
}
function cmpStamp_(t) { return Utilities.formatDate(new Date(t), Session.getScriptTimeZone() || 'Asia/Singapore', 'yyyy-MM-dd HHmm'); }

/* d: { ct, coach, part, partName, fileStem, data (base64 of the .xlsx), score, of, uid } */
function cmpSave_(d) {
  var who = cmpWho_(d.ct);
  var coach = String(d.coach || ''), part = String(d.part || '').toLowerCase();
  if (!/^[\w.-]{1,12}$/.test(coach)) throw new Error('This Coach is not known.');
  if (!/^[a-z0-9]{1,12}$/.test(part)) throw new Error('This part of the Coach is not known.');
  var bytes = null;
  try { bytes = Utilities.base64Decode(String(d.data || '')); } catch (err) { bytes = null; }
  if (!bytes || bytes.length < 22 || bytes.length > CMP_MAX_BYTES) throw new Error('This file could not be saved. Save it in Excel again, then drop it in again.');
  if (!(bytes[0] === 0x50 && bytes[1] === 0x4B)) throw new Error('This is not an Excel workbook (.xlsx).');
  var score = d.score == null || d.score === '' || isNaN(Number(d.score)) ? '' : Math.max(0, Math.round(Number(d.score)));
  var of = d.of == null || d.of === '' || isNaN(Number(d.of)) ? '' : Math.max(0, Math.round(Number(d.of)));
  var uid = String(d.uid || '').replace(/[^\w-]/g, '').slice(0, 40);
  var partName = hubClean_(String(d.partName || part.toUpperCase())).slice(0, 40);
  var stem = hubClean_(String(d.fileStem || 'File')).replace(/\s+/g, '_').slice(0, 30) || 'File';
  return withLock_(function () {
    var log = cmpLog_();
    if (uid) { var dup = log.filter(function (x) { return x.uid === uid; })[0]; if (dup) return { ok: true, n: dup.n, again: true, t: dup.t }; }
    var n = log.filter(function (x) { return x.cls === who.cls && x.code === who.code && x.coach === coach && x.part === part; }).length + 1;
    var now = Date.now();
    var name = who.code + ' ' + coach + ' ' + partName + ' ' + stem + ' try ' + n + (score !== '' && of !== '' ? ' (' + score + ' of ' + of + ')' : '') + ' ' + cmpStamp_(now) + '.xlsx';
    var blob = Utilities.newBlob(bytes, 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', name);
    var file = cmpFolderFor_(who, coach).createFile(blob);
    CacheService.getScriptCache().remove('cmp_best_' + who.cls);
    cmpLogSheet_().appendRow([new Date(now), who.cls, who.code, coach, part, partName, n, score, of, name, file.getId(), uid]);
    return { ok: true, n: n, t: now };
  }, 20000);
}
/* The student's own files, newest first: [{ coach, part, partName, n, score, of, t, id }]. */
function cmpFilesOf_(who) {
  return cmpLog_().filter(function (x) { return x.cls === who.cls && x.code === who.code; })
    .sort(function (a, b) { return b.t - a.t; })
    .map(function (x) { return { coach: x.coach, part: x.part, partName: x.partName, n: x.n, score: x.score, of: x.of, t: x.t, id: x.id }; });
}
/* One of the student's own files, as base64 (to download again). */
function cmpFileOf_(who, id) {
  id = String(id || '');
  var row = cmpLog_().filter(function (x) { return x.id === id && x.cls === who.cls && x.code === who.code; })[0];
  if (!row) throw new Error('That file is not one of yours.');
  var name = row.coach + ' ' + row.partName + ' try ' + row.n + '.xlsx';
  return { ok: true, name: name.replace(/[\\\/:*?"<>|]+/g, ' '), data: Utilities.base64Encode(DriveApp.getFileById(id).getBlob().getBytes()) };
}

/* ---------- the interactive textbooks' progress (release 47) ---------- */
//
// One row per student, book and activity in the "Computing progress" tab. A row is made the first time an activity is
// saved and brought up to date after that: the best score stays, Tries counts every save, When is the newest save and
// UID is the newest save's id. A save that comes in twice (the same UID, from a retry) changes nothing.

function cmpProgSheet_() { return cmpTab_(CMP_PROG_TAB, CMP_PROG_COLS); }
/* Every progress row, as objects, with its row number in the sheet. */
function cmpProg_() {
  var sh = cmpProgSheet_(), last = sh.getLastRow();
  if (last < 2) return [];
  return sh.getRange(2, 1, last - 1, CMP_PROG_COLS.length).getValues().map(function (r, i) {
    return { row: i + 2, t: r[0] ? new Date(r[0]).getTime() : 0, cls: cmpNormClass_(r[1]), code: String(r[2]), book: String(r[3]), id: String(r[4]), kind: String(r[5]),
      score: r[6] === '' ? null : Number(r[6]), of: r[7] === '' ? null : Number(r[7]), tries: Number(r[8]) || 1, uid: String(r[9]) };
  });
}
function cmpProgKey_(x) { return x.cls + '|' + x.code + '|' + x.book + '|' + x.id; }
function cmpProgNum_(v) { return v == null || v === '' || isNaN(Number(v)) ? '' : Math.max(0, Math.round(Number(v))); }
/* Whether a new save is at least as good as the row's best: by the share of the marks when both have marks, else by
   the score itself (a game's best score has no marks). A save with no score never beats one with a score. */
function cmpProgBetter_(score, of, oldScore, oldOf) {
  if (oldScore == null || oldScore === '') return true;
  if (score == null || score === '') return false;
  if (of != null && of !== '' && oldOf != null && oldOf !== '') {
    var a = score / Math.max(1, of), b = oldScore / Math.max(1, oldOf);
    return a !== b ? a > b : score >= oldScore;
  }
  return score >= oldScore;
}

/* d: { ct, book, items: [{ id, kind, score, of, uid }] }, up to CMP_PROG_MAX items. The book must be open to the
   student's class, as a Coach must be for its files. Gives { ok: true, saved: n, skipped: n }. */
function cmpProgress_(d) {
  var who = cmpWho_(d.ct), book = String(d.book || '');
  if (!/^[\w.-]{1,12}$/.test(book)) throw new Error('This book is not known.');
  var c = cmpCoach_(book);
  if (!c || cmpOpenFor_(who.cls).indexOf(c.id) < 0) throw new Error('This book is not open to your class.');
  var items = Array.isArray(d.items) ? d.items.slice(0, CMP_PROG_MAX) : [];
  if (!items.length) throw new Error('There is nothing to save.');
  items = items.map(function (it) {
    it = it || {};
    var id = String(it.id || ''), kind = String(it.kind || ''), uid = it.uid == null ? '' : String(it.uid);
    if (!/^[\w.-]{1,40}$/.test(id)) throw new Error('This activity is not known.');
    if (CMP_PROG_KINDS.indexOf(kind) < 0) throw new Error('This kind of activity is not known.');
    if (uid && !/^[\w-]{1,40}$/.test(uid)) throw new Error('This save has no proper id.');
    return { id: id, kind: kind, score: cmpProgNum_(it.score), of: cmpProgNum_(it.of), uid: uid };
  });
  return withLock_(function () {
    var sh = cmpProgSheet_(), rows = cmpProg_(), by = {}, seen = {};
    rows.forEach(function (x) { by[cmpProgKey_(x)] = x; if (x.uid) seen[x.uid] = 1; });
    var now = new Date(), saved = 0, skipped = 0, fresh = [], W = CMP_PROG_COLS.length;
    items.forEach(function (it) {
      if (it.uid && seen[it.uid]) { skipped++; return; }
      if (it.uid) seen[it.uid] = 1;
      var k = who.cls + '|' + who.code + '|' + book + '|' + it.id, old = by[k];
      if (old) {
        // the best score stays, the tries go up, and the time and id are the newest save's
        if (cmpProgBetter_(it.score, it.of, old.score, old.of)) { old.score = it.score === '' ? null : it.score; old.of = it.of === '' ? null : it.of; }
        old.tries = old.tries + 1; old.kind = it.kind; old.uid = it.uid; old.t = now.getTime();
        if (old.row) sh.getRange(old.row, 1, 1, W).setValues([cmpProgRow_(old)]);   // a row made earlier in this call is written with the new ones below
      } else {
        fresh.push(by[k] = { row: 0, t: now.getTime(), cls: who.cls, code: who.code, book: book, id: it.id, kind: it.kind, score: it.score === '' ? null : it.score, of: it.of === '' ? null : it.of, tries: 1, uid: it.uid });
      }
      saved++;
    });
    CacheService.getScriptCache().remove('cmp_best_' + who.cls);
    if (fresh.length) sh.getRange(sh.getLastRow() + 1, 1, fresh.length, W).setValues(fresh.map(cmpProgRow_));
    return { ok: true, saved: saved, skipped: skipped };
  }, 20000);
}
function cmpProgRow_(x) { return [new Date(x.t), x.cls, x.code, x.book, x.id, x.kind, x.score == null ? '' : x.score, x.of == null ? '' : x.of, x.tries, x.uid]; }
/* The student's own rows for one book: { ok: true, items: [{ id, kind, score, of, tries, t }] }. */
function cmpProgressOf_(who, book) {
  book = String(book || '');
  if (!/^[\w.-]{1,12}$/.test(book)) throw new Error('This book is not known.');
  return { ok: true, items: cmpProg_().filter(function (x) { return x.cls === who.cls && x.code === who.code && x.book === book; })
    .map(function (x) { return { id: x.id, kind: x.kind, score: x.score, of: x.of, tries: x.tries, t: x.t }; }) };
}

/* ---------- the student's page ---------- */

function cmpPage_() {
  return HtmlService.createHtmlOutput(pageAssembled_('Computing'))
    .setTitle('Computing · learnwithmrcedric')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1, viewport-fit=cover')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}
/* What the student sees: the Coaches open to their class, with their own files. */
function apiCmpHome(ct) {
  var who = cmpWho_(ct), open = cmpOpenFor_(who.cls), cat = cmpCatalog_();
  var files = cmpFilesOf_(who);
  return {
    ok: true, cls: who.cls, name: who.name, app: selfUrl_(),
    coaches: cat.coaches.filter(function (c) { return open.indexOf(c.id) >= 0; }),
    files: files
  };
}
function apiCmpFile(ct, id) { return cmpFileOf_(cmpWho_(ct), id); }

/* The Coaches' calls (from the lesson site, or a Coach opened from the laptop): { api: 'cmp', op, ... }. */
function cmpPost_(d) {
  try {
    if (d.op === 'info') return { ok: true, classes: cmpClasses_() };
    if (d.op === 'signin') return apiCmpSignIn2(d.name, d.pin, d.cls);
    if (d.op === 'me') return apiCmpMe(d.ct);
    if (d.op === 'save') return cmpSave_(d);
    if (d.op === 'files') return { ok: true, files: cmpFilesOf_(cmpWho_(d.ct)) };
    if (d.op === 'progress') return cmpProgress_(d);
    if (d.op === 'progressOf') return cmpProgressOf_(cmpWho_(d.ct), d.book);
  } catch (err) {
    return { ok: false, error: String(err && err.message || err) };
  }
  return { ok: false, error: 'Unknown request.' };
}

/* ---------- the Teacher Hub's Computing tab ---------- */

function api_t_cmp(token) {
  teacher_(token);
  var roster = cmpRoster_(), opened = {};
  Object.keys(roster).forEach(function (c) { opened[c] = cmpOpenFor_(c); });
  var url = '';
  try { url = cmpSs_().getUrl() + '#gid=' + hubSheet_(TABS.students.name).getSheetId(); } catch (err) { url = ''; }
  return { classes: Object.keys(roster).sort().map(function (c) { return { cls: c, n: roster[c].length }; }), open: opened,
    coaches: cmpCatalog_().coaches, rosterUrl: url, studentUrl: selfUrl_() || '', assets: cmpAssetState_() };
}
function api_t_cmpOpen(token, cls, coachId, on) {
  teacher_(token);
  cls = cmpNormClass_(cls); coachId = String(coachId || '');
  if (!cmpRoster_()[cls]) throw new Error('That class is not on the class list.');
  if (!/^[\w.-]{1,12}$/.test(coachId)) throw new Error('Choose a Coach.');
  return withLock_(function () {
    var list = cmpOpenFor_(cls).filter(function (x) { return x !== coachId; });
    if (on) list.push(coachId);
    PropertiesService.getScriptProperties().setProperty('cmp_open_' + cls, JSON.stringify(list.slice(-80)));
    verBump_('cls_' + hubNormClass_(cls));
    return list;
  }, 10000);
}
/* A class's grid: each student, and for each Coach part their newest try (score, when, Drive link) and how many tries. */
function api_t_cmpClass(token, cls) {
  teacher_(token);
  cls = cmpNormClass_(cls);
  var list = cmpRoster_()[cls] || [], props = PropertiesService.getScriptProperties(), by = {};
  cmpLog_().forEach(function (x) {
    if (x.cls !== cls) return;
    var k = x.code + '|' + x.coach + '|' + x.part, o = by[k];
    if (!o) o = by[k] = { tries: 0, best: null, last: null };
    o.tries++;
    if (!o.last || x.t > o.last.t) o.last = { t: x.t, score: x.score, of: x.of, url: 'https://drive.google.com/file/d/' + x.id + '/view' };
    if (x.score != null && x.of != null && (!o.best || x.score / Math.max(1, x.of) > o.best.score / Math.max(1, o.best.of))) o.best = { score: x.score, of: x.of };
  });
  var folder = '';
  try { folder = childFolder_(childFolder_(folder_('ROOT'), CMP_FOLDER), cls).getUrl(); } catch (err) { folder = ''; }
  return {
    cls: cls, folder: folder, open: cmpOpenFor_(cls),
    students: list.map(function (s) {
      var a = null; try { a = JSON.parse(props.getProperty('acct_' + acctId_(cls, s.name)) || 'null'); } catch (err) { a = null; }
      return { name: s.name, reg: s.reg, code: s.code, pin: !!(a && a.ph) };
    }),
    cells: by
  };
}
/* Which bucket of the progress grid an activity counts in: missions, questions, the game, or none (a section marker). */
function cmpProgBucket_(kind) { return kind === 'mission' ? 'm' : kind === 'game' ? 'g' : kind === 'section' ? '' : 'q'; }
/* A mission is done when its best score is all its marks (or it was saved without marks); a question is right when
   its best score is all its marks. */
function cmpProgDone_(x) { return x.of == null ? x.score == null || x.score > 0 : x.score != null && x.score >= x.of; }
/* A class's progress in one textbook (release 47): the book's sections and activities (from computing.json, plus any
   activity the book saved that the list does not name, under Other), and for each student every activity's best
   score, marks, tries and time, with each section's missions done, questions right and best game score. */
function api_t_cmpBook(token, cls, bookId) {
  teacher_(token);
  cls = cmpNormClass_(cls); bookId = String(bookId || '');
  if (!/^[\w.-]{1,12}$/.test(bookId)) throw new Error('Choose a book.');
  var c = cmpCoach_(bookId);
  if (!c) throw new Error('That book is not on the lesson site (computing.json).');
  var list = cmpRoster_()[cls] || [], props = PropertiesService.getScriptProperties();
  var secs = [], secBy = {}, actKind = {};
  var section = function (name) { if (!secBy[name]) { secBy[name] = { name: name, acts: [], mt: 0, qt: 0, gt: 0 }; secs.push(secBy[name]); } return secBy[name]; };
  (c.activities || []).forEach(function (a) {
    if (actKind[a[0]]) return;
    var kind = CMP_PROG_KINDS.indexOf(a[3]) >= 0 ? a[3] : 'mission', s = section(a[2] || 'Activities'), b = cmpProgBucket_(kind);
    actKind[a[0]] = { kind: kind, sec: s.name }; s.acts.push([a[0], a[1], kind]);
    if (b === 'm') s.mt++; else if (b === 'q') s.qt++; else if (b === 'g') s.gt++;
  });
  var cells = {};
  cmpProg_().forEach(function (x) {
    if (x.cls !== cls || x.book !== bookId) return;
    if (!actKind[x.id]) {   // saved by the book, not named in computing.json
      var kind = CMP_PROG_KINDS.indexOf(x.kind) >= 0 ? x.kind : 'mission', s = section('Other'), b = cmpProgBucket_(kind);
      actKind[x.id] = { kind: kind, sec: 'Other' }; s.acts.push([x.id, x.id, kind]);
      if (b === 'm') s.mt++; else if (b === 'q') s.qt++; else if (b === 'g') s.gt++;
    }
    (cells[x.code] = cells[x.code] || {})[x.id] = { score: x.score, of: x.of, tries: x.tries, t: x.t, kind: x.kind };
  });
  return {
    cls: cls, book: bookId, open: cmpOpenFor_(cls).indexOf(bookId) >= 0, sections: secs,
    students: list.map(function (s) {
      var a = null; try { a = JSON.parse(props.getProperty('acct_' + acctId_(cls, s.name)) || 'null'); } catch (err) { a = null; }
      var mine = cells[s.code] || {}, by = {};
      secs.forEach(function (sec) { by[sec.name] = { md: 0, qr: 0, game: null }; });
      Object.keys(mine).forEach(function (id) {
        var k = actKind[id], o = by[k.sec], x = mine[id], b = cmpProgBucket_(k.kind);
        if (b === 'm') { if (cmpProgDone_(x)) o.md++; }
        else if (b === 'q') { if (x.of != null && cmpProgDone_(x)) o.qr++; }
        else if (b === 'g') { if (!o.game || (x.score || 0) > (o.game.score || 0)) o.game = { score: x.score, of: x.of, tries: x.tries }; }
      });
      return { name: s.name, reg: s.reg, code: s.code, pin: !!(a && a.ph), cells: mine, secs: by };
    })
  };
}
/* Sign a computing student out everywhere (kind 'out'), or reset their PIN so they set it up again (kind 'pin'). */
function api_t_cmpReset(token, cls, name, kind) {
  teacher_(token);
  var s = cmpFind_(cls, name);
  if (!s) throw new Error('That student is not on the class list.');
  var id = acctId_(cmpNormClass_(cls), s.name);
  return withLock_(function () {
    var a = acctGet_(id) || { c: cmpNormClass_(cls), n: s.name, v: 0 };
    a.v = (Number(a.v) || 0) + 1;
    if (kind === 'pin') { delete a.ph; delete a.ah; delete a.q; delete a.s; delete a.at; }
    acctPut_(id, a);
    ['stf_', 'saf_', 'srf_'].forEach(function (k) { stClear_(k, id); });
    return { ok: true };
  }, 10000);
}
/* Which Coaches and task files are in the Drive folder, and which are still missing. */
function cmpAssetState_() {
  try {
    var have = cmpAssets_(true), missing = [], n = 0;
    cmpCatalog_().coaches.forEach(function (c) { [c.file].concat(c.files).forEach(function (f) { n++; if (!have[f]) missing.push(f); }); });
    return { url: cmpAssetFolder_().getUrl(), total: n, missing: missing };
  } catch (err) { return { url: '', total: 0, missing: [], error: String(err && err.message || err) }; }
}
/* Makes the three tabs (if they are not there yet) and gives each student a code. */
function api_t_cmpSetup(token) {
  teacher_(token);
  cmpLogSheet_(); cmpProgSheet_();
  return api_t_cmp(token);
}

/* ================================================================== */
/* Release 52: a computing class is an ordinary class                  */
/* ================================================================== */
//
// Its students are in the Students tab with everyone else, sign in to learnwithmrcedric with the same name and password
// they type inside a Coach, and find their Coaches in My file. The teacher gives Coaches from the Library. The old tab
// "Computing students" is left as it is: anyone in it who is not in the Students tab yet is copied over once, with the
// same code and the same password, so nothing saved before is lost.

function cmpJoin_() {
  var cache = CacheService.getScriptCache();
  if (cache.get('cmp_join')) return;
  var ss = cmpSs_(), old = ss.getSheetByName(CMP_ROSTER_TAB), last = old ? old.getLastRow() : 0, props = PropertiesService.getScriptProperties();
  if (last <= Math.max(1, Number(props.getProperty('cmp_joined') || 1))) { cachePut_('cmp_join', '1', 600); return; }
  withLock_(function () {
    var from = Math.max(1, Number(props.getProperty('cmp_joined') || 1)) + 1; last = old.getLastRow();
    if (last < from) return;
    var have = {}, codes = {}, sh = hubSheet_(TABS.students.name), cc = stuCodeCol_(sh), add = [], seen = {};
    forgetStudents_();
    var is = {}, clash = {}, rows = old.getRange(from, 1, last - from + 1, 4).getValues();
    getStudents_().forEach(function (s) { have[studentKey_(s)] = 1; is[s.cls] = 1; if (s.code) codes[s.code] = 1; });
    // a computing class named like another class, with other students in it, keeps apart: 2A becomes 2ACOMP
    if (from === 2) rows.forEach(function (r) { var c = hubNormClass_(r[0]), n = String(r[2] || '').trim(); if (c && n && is[c] && !have[studentKey_({ cls: c, name: n })]) clash[c] = 1; });
    Object.keys(clash).forEach(function (c) { var o = cmpOpenFor_(c); if (o.length) cmpOpenMany_(c + 'COMP', o, true); });
    rows.forEach(function (r) {
      var was = hubNormClass_(r[0]), cls = was && (clash[was] || is[was + 'COMP']) ? was + 'COMP' : was, name = String(r[2] || '').replace(/\s+/g, ' ').trim();
      if (!cls || !name) return;
      var s = { cls: cls, name: name }, k = studentKey_(s), code = String(r[3] || '').trim().toUpperCase();
      if (have[k] || seen[k]) return;
      seen[k] = 1;
      if (!/^C\d+$/.test(code) || codes[code]) code = ''; else codes[code] = 1;
      add.push([cls, String(r[1] == null ? '' : r[1]).trim(), name, code]);
      // the password they already have
      var a = acctGet_(acctId_('CMP:' + was, name)), id = acctId_(cls, name);
      if (a && a.ph && !acctGet_(id)) { a.c = cls; acctPut_(id, a); }
    });
    if (add.length) {
      var at = sh.getLastRow() + 1;
      if (sh.getMaxRows && sh.insertRowsAfter && at + add.length - 1 > sh.getMaxRows()) sh.insertRowsAfter(sh.getMaxRows(), at + add.length - 1 - sh.getMaxRows());
      sh.getRange(at, 1, add.length, 3).setNumberFormat('@').setValues(add.map(function (r) { return r.slice(0, 3); }));
      sh.getRange(at, cc, add.length, 1).setNumberFormat('@').setValues(add.map(function (r) { return [r[3]]; }));
      SpreadsheetApp.flush();
      forgetStudents_(); try { cache.remove('roster'); } catch (err) { /* two minutes late */ }
    }
    props.setProperty('cmp_joined', String(last));
  }, 20000);
  cachePut_('cmp_join', '1', 600);
}
/* { CLASS: [{ name, reg, code }] }: every class, from the Students tab. */
function cmpRoster_() {
  try { cmpJoin_(); } catch (err) { /* tried again in a while */ }
  var out = {};
  getStudents_().forEach(function (s) { var c = cmpNormClass_(s.cls); (out[c] = out[c] || []).push({ name: s.name, reg: s.reg, code: studentCode_(s) }); });
  return out;
}
/* The classes that have a Coach, or every class while none has. */
function cmpClasses_() {
  var all = Object.keys(cmpRoster_()).sort(), got = all.filter(function (c) { return cmpOpenFor_(c).length > 0; });
  return got.length ? got : all.filter(function (c) { return c !== 'TEST'; });
}
/* The Coaches as chapters, in the Library's own shape: { key, name, num, coaches: [...] }. */
var CMP_SUBJECT = 'g1computing';
function cmpChapters_() {
  var out = [], by = {};
  cmpCatalog_().coaches.forEach(function (c) {
    var name = String(c.chapter || 'Coaches').replace(/^(chapter\s+\d+[a-z]?)\s+(?=[A-Za-z])/i, '$1 \u2014 '), k = chapterKey_(CMP_SUBJECT, name);
    if (!by[k]) { var m = /\bchapter\s+(\d+[a-z]?)\b/i.exec(name); out.push(by[k] = { key: k, subject: CMP_SUBJECT, subjectName: 'Computing', color: '#5EE0A0', name: name, num: m ? m[1] : '', decks: [], coaches: [] }); }
    by[k].coaches.push(c);
  });
  return out;
}
/* What a class has done, kept two minutes: { code: { coach: { n: activities or parts tried, p: { part: [best, of, file id] } } } }. */
function cmpBest_(cls) {
  cls = cmpNormClass_(cls);
  var hit = getBig_('cmp_best_' + cls), out = {}, at = function (code, c) { var s = out[code] = out[code] || {}; return s[c] = s[c] || { n: 0, p: {} }; };
  if (hit) { try { return JSON.parse(hit); } catch (err) { /* worked out again */ } }
  cmpLog_().forEach(function (x) {
    if (x.cls !== cls) return;
    var o = at(x.code, x.coach), p = o.p[x.part];
    if (!p) { p = o.p[x.part] = [null, null, '', 0]; o.n++; }
    if (x.score != null && x.of != null && (p[0] == null || x.score / Math.max(1, x.of) >= p[0] / Math.max(1, p[1]))) { p[0] = x.score; p[1] = x.of; }
    if (x.t >= p[3]) { p[2] = x.id; p[3] = x.t; }
  });
  cmpProg_().forEach(function (x) { if (x.cls === cls && x.kind !== 'section') at(x.code, x.book).n++; });
  putBig_('cmp_best_' + cls, JSON.stringify(out), 120);
  return out;
}
/* For the Teacher Hub's first load: { open: { class: [ids] }, n: { class: { id: students who have started } }, of: { class: students } }. */
function cmpDash_() {
  var out = { open: {}, n: {}, of: {} };
  var R = cmpRoster_();
  Object.keys(R).forEach(function (c) {
    var open = cmpOpenFor_(c); if (!open.length) return;
    out.open[c] = open; out.of[c] = R[c].length; var n = out.n[c] = {}, B = cmpBest_(c);
    R[c].forEach(function (s) { var b = B[s.code] || {}; open.forEach(function (id) { if (b[id]) n[id] = (n[id] || 0) + 1; }); });
  });
  return out;
}
/* Give a class several Coaches in one go, or take them back. */
function cmpOpenMany_(cls, ids, on) {
  cls = cmpNormClass_(cls);
  var list = cmpOpenFor_(cls).filter(function (x) { return ids.indexOf(x) < 0; });
  if (on) list = list.concat(ids);
  PropertiesService.getScriptProperties().setProperty('cmp_open_' + cls, JSON.stringify(list.slice(-80)));
}
/* A Coach or one of its task files, as the browser saves it. */
function cmpGetAsset_(c, name) {
  name = String(name || (c && c.file) || '');
  if (!c || (name !== c.file && c.files.indexOf(name) < 0)) throw new Error('That file is not part of this Coach.');
  var id = cmpAssets_()[name] || cmpAssets_(true)[name];
  if (!id) throw new Error('This one is not in the Coaches folder yet: ' + name);
  var b = DriveApp.getFileById(id).getBlob();
  return { ok: true, name: name, type: /\.html?$/i.test(name) ? 'text/html' : 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', data: Utilities.base64Encode(b.getBytes()) };
}
/* The teacher opens a Coach on the laptop, whether or not a class has it. */
function api_t_cmpAsset(token, coachId, name) { teacher_(token); return cmpGetAsset_(cmpCoach_(String(coachId || '')), name); }
/* learnwithmrcedric: the Coaches a class has, in My file: { chapter key: [{ id, kind, title, file, files, parts: [[id, name, best, of, file id]], n, of }] }. */
function cmpFor_(cls, code) {
  var open = cmpOpenFor_(cls), out = {};
  if (!open.length) return out;
  var mine = cmpBest_(cls)[code] || {};
  cmpChapters_().forEach(function (ch) {
    ch.coaches.forEach(function (c) {
      if (open.indexOf(c.id) < 0) return;
      var b = mine[c.id] || { n: 0, p: {} };
      (out[ch.key] = out[ch.key] || []).push({ id: c.id, kind: c.kind, title: c.title, file: c.file, files: c.files, n: b.n, at: open.indexOf(c.id), of: c.kind === 'book' ? c.activities.length : c.parts.length,
        parts: c.parts.map(function (p) { var x = b.p[p[0]] || []; return [p[0], p[1], x[0] == null ? null : x[0], x[1] == null ? null : x[1], x[2] || '']; }) });
    });
  });
  return out;
}
/* A student saves a Coach, one of its files, or their own last try. */
function s_coach(st, coachId, name, tryId) {
  var who = stWho_(st), cls = cmpNormClass_(who.cls), c = cmpCoach_(String(coachId || ''));
  if (!c || cmpOpenFor_(cls).indexOf(c.id) < 0) throw new Error('Mr Cedric has taken this one back.');
  if (!tryId) { try { return cmpGetAsset_(c, name); } catch (e) { throw new Error(/Coaches folder/.test(e.message) ? 'This file is not here yet. Tell Mr Cedric.' : e.message); } }
  var s = hubFindStudent_(hubNormClass_(who.cls), who.name), f = cmpFileOf_({ cls: cls, code: s ? studentCode_(s) : '' }, tryId);
  f.type = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet';
  return f;
}
