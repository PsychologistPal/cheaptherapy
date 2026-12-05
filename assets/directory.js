/* Cheap Therapy directory: search results and profile pages, driven by /data/therapists.json */
var CT = (function () {
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function load() {
    return fetch('/data/therapists.json', { cache: 'no-cache' })
      .then(function (r) { return r.ok ? r.json() : []; })
      .then(function (d) { return (d || []).filter(function (t) { return t.active !== false; }); })
      .catch(function () { return []; });
  }
  function lc(s) { return String(s || '').toLowerCase(); }
  function hay(t) {
    return lc([t.name, t.designation, (t.concerns || []).join(' '), (t.approaches || []).join(' '), t.bio].join(' '));
  }
  function feeText(t) {
    return '$' + esc(t.feeLow) + (t.feeHigh && t.feeHigh !== t.feeLow ? '<span class="muted" style="font-size:15px;font-weight:500"> – $' + esc(t.feeHigh) + '</span>' : '');
  }
  function where(t) {
    var p = [];
    if (t.city) p.push(esc(t.city));
    if (t.online) p.push(t.city ? 'online' : 'Online across Ontario');
    return p.join(' · ').replace(' · online', ' & online');
  }
  function avatar(t, size) {
    var s = size || 88;
    return t.photo
      ? '<img class="avatar" style="width:' + s + 'px;height:' + s + 'px" src="' + esc(t.photo) + '" alt="">'
      : '<div class="avatar" style="width:' + s + 'px;height:' + s + 'px" aria-hidden="true"></div>';
  }

  function search() {
    var form = document.getElementById('filters');
    var params = new URLSearchParams(location.search);
    var state = { max: Number(params.get('max') || 0) };
    ['q', 'city', 'type', 'designation', 'lang'].forEach(function (k) { if (params.get(k) && form[k]) form[k].value = params.get(k); });
    ['online', 'inperson', 'open', 'consult', 'supervised'].forEach(function (k) { if (params.get(k) && form[k]) form[k].checked = true; });
    var pills = document.querySelectorAll('#fees .pill');
    function setPills() { pills.forEach(function (p) { p.setAttribute('aria-pressed', Number(p.dataset.fee) === state.max ? 'true' : 'false'); }); }
    pills.forEach(function (p) { p.addEventListener('click', function () { state.max = Number(p.dataset.fee); setPills(); render(); }); });
    setPills();

    load().then(function (all) {
      form.addEventListener('input', render);
      form.addEventListener('change', render);
      document.getElementById('sort').addEventListener('change', render);
      form.addEventListener('submit', function (e) { e.preventDefault(); });
      window.__all = all;
      render();
    });

    function render() {
      var all = window.__all || [];
      var q = lc(form.q.value).trim(), city = lc(form.city.value).trim();
      var list = all.filter(function (t) {
        if (state.max && Number(t.feeLow) > state.max) return false;
        if (q && hay(t).indexOf(q) < 0) return false;
        if (city && lc(t.city).indexOf(city) < 0 && !(t.online && form.online.checked)) return false;
        if (form.online.checked && !t.online) return false;
        if (form.inperson.checked && !t.city) return false;
        if (form.open.checked && !(t.lowCostSpots > 0)) return false;
        if (form.consult.checked && !t.freeConsult) return false;
        if (form.supervised.checked && !t.supervised) return false;
        if (form.type.value && (t.sessionTypes || []).indexOf(form.type.value) < 0) return false;
        if (form.designation.value && t.designation !== form.designation.value) return false;
        if (form.lang.value && (t.languages || []).indexOf(form.lang.value) < 0) return false;
        return true;
      });
      var sort = document.getElementById('sort').value;
      list.sort(function (a, b) {
        if (sort === 'open') return (b.lowCostSpots > 0) - (a.lowCostSpots > 0) || a.feeLow - b.feeLow;
        return a.feeLow - b.feeLow;
      });
      var h = document.getElementById('count');
      var box = document.getElementById('list');
      if (!all.length) {
        h.textContent = 'Find a therapist';
        box.innerHTML = '<div class="card" style="text-align:center;padding:36px"><h2 style="font-size:24px;margin-bottom:10px">We\'re onboarding our first therapists</h2>' +
          '<p class="muted" style="margin:0 auto 18px;max-width:520px">Cheap Therapy is opening soon. We\'re verifying registered therapists across Ontario who offer reduced-fee sessions. Please check back shortly.</p>' +
          '<p class="tiny" style="margin:0">Need support now? Call or text 9-8-8 any time.</p>' +
          '<p style="margin:20px 0 0"><a href="/for-therapists/">Are you a therapist? List your practice</a></p></div>';
        return;
      }
      h.textContent = list.length + (list.length === 1 ? ' therapist' : ' therapists');
      if (!list.length) {
        box.innerHTML = '<div class="card" style="text-align:center;border-style:dashed">No one matches all of those filters yet. Try a higher fee limit, online sessions or fewer filters.</div>';
        return;
      }
      box.innerHTML = list.map(function (t) {
        var url = '/therapist/?id=' + encodeURIComponent(t.id);
        return '<article class="card tcard">' + avatar(t) +
          '<div style="flex:999 1 300px;min-width:0;display:flex;flex-direction:column;gap:7px">' +
          '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center"><h2 style="font-size:21px"><a href="' + url + '" style="color:#142B47;text-decoration:none">' + esc(t.name) + '</a></h2><span class="badge">Verified</span></div>' +
          '<p class="tiny" style="margin:0">' + esc(t.designation) + (t.supervised ? ', supervised' : '') + ' · ' + where(t) + '</p>' +
          '<p class="muted" style="margin:0">' + esc(t.summary || '') + '</p>' +
          '<p class="tiny" style="margin:0">' + esc((t.concerns || []).slice(0, 4).join(' · ')) + (t.languages && t.languages.length ? ' · ' + esc(t.languages.join(', ')) : '') + '</p></div>' +
          '<div class="fee"><p class="feebig" style="margin:0">' + feeText(t) + '</p><p class="tiny" style="margin:0">per session</p>' +
          (t.lowCostSpots > 0 ? '<p style="margin:0;font-weight:600;color:#14477F;font-size:14px">' + esc(t.lowCostSpots) + ' low-cost spot' + (t.lowCostSpots > 1 ? 's' : '') + ' open</p>' : '<p class="tiny" style="margin:0">Reduced-fee spots currently full</p>') +
          '<a class="btn" href="' + url + '">View profile</a></div></article>';
      }).join('');
    }
  }

  function profile() {
    var id = new URLSearchParams(location.search).get('id');
    var box = document.getElementById('profile');
    load().then(function (all) {
      var t = all.filter(function (x) { return x.id === id; })[0];
      if (!t) {
        box.innerHTML = '<div class="card" style="text-align:center;padding:36px"><h1 style="font-size:28px;margin-bottom:10px">Profile not found</h1><p class="muted">This therapist may no longer be listed.</p><a class="btn" href="/therapists/">Back to search</a></div>';
        return;
      }
      document.title = t.name + ', ' + t.designation + ' | Cheap Therapy';
      function list(a) { return (a || []).map(esc).join('<br>'); }
      var contact = [];
      if (t.bookingUrl) contact.push('<a class="btn" href="' + esc(t.bookingUrl) + '" rel="noopener" target="_blank">' + (t.freeConsult ? 'Book a free consultation' : 'Book a session') + '</a>');
      if (t.email) contact.push('<a class="btn ghost" href="mailto:' + esc(t.email) + '">Email ' + esc(t.name.split(' ')[0]) + '</a>');
      if (t.phone) contact.push('<a class="btn ghost" href="tel:' + esc(t.phone.replace(/[^0-9+]/g, '')) + '">Call ' + esc(t.phone) + '</a>');
      if (t.website) contact.push('<a href="' + esc(t.website) + '" rel="noopener" target="_blank">Visit website</a>');
      box.innerHTML =
        '<p style="margin:0 0 18px"><a href="/therapists/">← Back to results</a></p>' +
        '<div style="display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start">' +
        '<div style="flex:999 1 560px;min-width:0;display:flex;flex-direction:column;gap:20px">' +
        '<section class="card" style="display:flex;flex-wrap:wrap;gap:24px;padding:28px">' + avatar(t, 140) +
        '<div style="flex:1 1 300px;min-width:0;display:flex;flex-direction:column;gap:10px"><h1 style="font-size:36px">' + esc(t.name) + '</h1>' +
        '<p class="muted" style="margin:0">' + esc(t.designation) + ' · ' + where(t) + '</p>' +
        (t.supervised && t.supervisor ? '<p class="muted" style="margin:0">Supervised by ' + esc(t.supervisor) + '</p>' : '') +
        '<div class="chips" style="gap:8px"><span class="badge">Registration verified · ' + esc(t.college) + ' #' + esc(t.registration) + '</span>' +
        (t.lowCostSpots > 0 ? '<span class="badge">' + esc(t.lowCostSpots) + ' low-cost spots open</span>' : '') +
        (t.freeConsult ? '<span class="badge grey">Free consultation</span>' : '') + '</div></div></section>' +
        (t.bio ? '<section class="card" style="padding:28px"><h2 style="font-size:24px;margin-bottom:12px">About me</h2><div class="prose">' + esc(t.bio).split('\n').map(function (p) { return '<p>' + p + '</p>'; }).join('') + '</div></section>' : '') +
        '<section class="card grid" style="padding:28px">' +
        '<div><h3 style="font-size:17px;margin-bottom:8px">I can help with</h3><p class="muted" style="margin:0">' + list(t.concerns) + '</p></div>' +
        '<div><h3 style="font-size:17px;margin-bottom:8px">Approaches</h3><p class="muted" style="margin:0">' + list(t.approaches) + '</p></div>' +
        '<div><h3 style="font-size:17px;margin-bottom:8px">Details</h3><p class="muted" style="margin:0">Languages: ' + esc((t.languages || []).join(', ')) + '<br>Sessions: ' + esc((t.sessionTypes || []).join(', ')) + (t.hours ? '<br>Hours: ' + esc(t.hours) : '') + '</p></div></section>' +
        '<p class="tiny" style="margin:0">Cheap Therapy does not show reviews or testimonials, in line with the advertising rules for regulated health professionals in Ontario.</p></div>' +
        '<aside style="flex:1 1 320px;max-width:380px;min-width:0;display:flex;flex-direction:column;gap:16px">' +
        '<section class="card" style="border:2px solid #1B5FAD;display:flex;flex-direction:column;gap:10px"><h2 style="font-size:18px">Fees</h2>' +
        '<div style="display:flex;justify-content:space-between"><span class="muted">Reduced-fee session</span><strong>$' + esc(t.feeLow) + (t.feeHigh && t.feeHigh !== t.feeLow ? ' – $' + esc(t.feeHigh) : '') + '</strong></div>' +
        (t.standardFee ? '<div style="display:flex;justify-content:space-between"><span class="muted">Standard session</span><strong>$' + esc(t.standardFee) + '</strong></div>' : '') +
        '<p class="tiny" style="margin:0">Fees are set by the therapist. Check your benefits plan for coverage.</p></section>' +
        '<section class="card" style="display:flex;flex-direction:column;gap:12px"><h2 style="font-size:18px">Contact ' + esc(t.name.split(' ')[0]) + '</h2>' + contact.join('') +
        '<p class="tiny" style="margin:0">You contact the therapist directly. Please don\'t share detailed health information in a first message.</p></section>' +
        '<p class="small" style="margin:0;color:#6B3A00;background:#FFF4E5;padding:14px;border-radius:12px">In crisis? Call or text 9-8-8 any time, or 911 in an emergency.</p></aside></div>';
    });
  }
  return { search: search, profile: profile };
})();
