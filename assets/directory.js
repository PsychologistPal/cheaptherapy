/* Cheap Therapy directory v2: search results and profile pages, driven by /data/therapists.json */
var CT = (function () {
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function arr(a) { return Array.isArray(a) ? a : (a ? [a] : []); }
  function lc(s) { return String(s || '').toLowerCase(); }
  function load() {
    return fetch('/data/therapists.json', { cache: 'no-cache' })
      .then(function (r) { return r.ok ? r.json() : []; })
      .then(function (d) { return (d || []).filter(function (t) { return t.active !== false; }); })
      .catch(function () { return []; });
  }
  function online(t) { return arr(t.formats).some(function (f) { return f !== 'In person'; }); }
  function inPerson(t) { return arr(t.formats).indexOf('In person') >= 0; }
  function hay(t) {
    return lc([t.name, t.designation, t.summary, t.bio, arr(t.issues).join(' '), arr(t.specialties).join(' '), arr(t.approaches).join(' ')].join(' '));
  }
  function where(t) {
    var p = [];
    if (inPerson(t) && t.city) p.push(esc(t.city));
    if (online(t)) p.push(p.length ? 'online' : 'Online across Ontario');
    return p.join(' & ');
  }
  function fee(t) {
    return '$' + esc(t.feeLow) + (t.feeHigh && t.feeHigh != t.feeLow ? ' – $' + esc(t.feeHigh) : '');
  }
  function avatar(t, s) {
    s = s || 92;
    if (t.sample) return '<img class="avatar" style="width:' + s + 'px;height:' + s + 'px" src="/assets/img/sample-' + ((parseInt(String(t.id).replace(/\D/g, ''), 10) || 0) % 6) + '.svg" alt="">';
    if (t.photo) return '<img class="avatar" style="width:' + s + 'px;height:' + s + 'px" src="' + esc(t.photo) + '" alt="">';
    var ini = t.sample ? '' : esc((t.name || '').split(' ').map(function (w) { return w[0]; }).join('').slice(0, 2));
    return '<div class="avatar" style="width:' + s + 'px;height:' + s + 'px;font:600 ' + Math.round(s / 3) + 'px var(--display)" aria-hidden="true">' +
      (ini || '<svg width="40%" height="40%" viewBox="0 0 24 24" fill="none" stroke="#1F5FD6" stroke-width="1.6"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>') + '</div>';
  }


  function card(t, i) {
    var url = '/therapist/' + encodeURIComponent(t.id) + '/';
    var quick = t.sample ? '' : (t.email ? '<a class="btn ghost" style="min-height:40px;padding:8px 14px" href="mailto:' + esc(t.email) + '">Email</a>' : '') +
      (t.phone ? '<a class="btn ghost" style="min-height:40px;padding:8px 14px" href="tel:' + esc(String(t.phone).replace(/[^0-9+]/g, '')) + '">Call</a>' : '');
    return '<article class="card tcard" style="animation-delay:' + Math.min(i || 0, 10) * 60 + 'ms">' + avatar(t) +
      '<div style="flex:999 1 300px;min-width:0;display:flex;flex-direction:column;gap:7px">' +
      '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center"><h2 style="font-size:23px"><a href="' + url + '" style="color:#0F2A52;text-decoration:none">' + esc(t.name) + '</a></h2>' +
      (t.sample ? '<span class="badge sand">Sample profile</span>' : '<span class="badge">Verified</span>') + '</div>' +
      '<p class="tiny" style="margin:0">' + esc(t.designation) + (t.yearsInPractice ? ' · ' + esc(t.yearsInPractice) + (t.yearsInPractice == 1 ? ' yr' : ' yrs') + ' in practice' : '') + ' · ' + where(t) + '</p>' +
      '<p class="muted" style="margin:0">' + esc(t.summary || '') + '</p>' +
      '<div class="chips" style="gap:6px">' + arr(t.issues).slice(0, 4).map(function (x) { return '<span class="badge grey">' + esc(x) + '</span>'; }).join('') + '</div></div>' +
      '<div class="fee"><p class="pricetag">' + fee(t) + '</p><p class="tiny" style="margin:0">per ' + esc(t.sessionLength || 50) + '-min session · no HST</p>' +
      (t.lowCostSpots > 0 ? '<p style="margin:0;font-weight:600;color:#1F5FD6;font-size:14px">' + esc(t.lowCostSpots) + ' low-cost spot' + (t.lowCostSpots > 1 ? 's' : '') + ' open</p>' : '<p class="tiny" style="margin:0">Reduced-fee spots full</p>') +
      '<a class="btn" href="' + url + '">View profile</a>' + (quick ? '<div style="display:flex;gap:8px">' + quick + '</div>' : '') + '</div></article>';
  }

  // Short list of matching therapists for concern and city pages.
  function embed(opts) {
    var box = document.getElementById(opts.target);
    if (!box) return;
    load().then(function (all) {
      var list = all.filter(function (t) {
        if (opts.issue && arr(t.issues).indexOf(opts.issue) < 0 && hay(t).indexOf(lc(opts.issue)) < 0) return false;
        if (opts.type && arr(t.sessionTypes).indexOf(opts.type) < 0) return false;
        if (opts.online && !online(t)) return false;
        if (opts.city && lc(t.city).indexOf(lc(opts.city)) < 0 && !online(t)) return false;
        return true;
      }).sort(function (a, b) { return a.feeLow - b.feeLow; });
      var real = all.some(function (t) { return !t.sample; });
      var note = real ? '' : '<p class="sample" style="margin:0">We\'re onboarding our first therapists. These are sample profiles showing how listings will look.</p>';
      box.innerHTML = note + (list.length ? list.slice(0, opts.limit || 5).map(card).join('') :
        '<div class="card" style="text-align:center;border-style:dashed">No matching therapists yet. <a href="/therapists/">See everyone</a> or try online sessions.</div>') +
        '<p style="margin:6px 0 0"><a class="btn ghost" href="' + esc(opts.more || '/therapists/') + '">See all matching therapists</a></p>';
    });
  }

  function search() {
    var form = document.getElementById('filters');
    var params = new URLSearchParams(location.search);
    var state = { max: Number(params.get('max') || 0) };
    ['q', 'city', 'issue', 'approach', 'type', 'age', 'lang', 'gender', 'community', 'faith', 'designation'].forEach(function (k) {
      if (params.get(k) && form[k]) form[k].value = params.get(k);
    });
    ['online', 'inperson', 'open', 'consult', 'billing', 'supervised'].forEach(function (k) { if (params.get(k) && form[k]) form[k].checked = true; });
    var pills = document.querySelectorAll('#fees .pill');
    function setPills() { pills.forEach(function (p) { p.setAttribute('aria-pressed', Number(p.dataset.fee) === state.max ? 'true' : 'false'); }); }
    pills.forEach(function (p) { p.addEventListener('click', function () { state.max = Number(p.dataset.fee); setPills(); render(); }); });
    setPills();
    var all = [];
    load().then(function (d) {
      all = d;
      form.addEventListener('input', render);
      form.addEventListener('change', render);
      form.addEventListener('reset', function () { setTimeout(function () { state.max = 0; setPills(); render(); }, 0); });
      document.getElementById('sort').addEventListener('change', render);
      form.addEventListener('submit', function (e) { e.preventDefault(); });
      render();
    });

    function crisis() {
      var b = document.getElementById('help988');
      if (b) b.hidden = ['Suicidal thoughts', 'Self-harm'].indexOf(form.issue.value) < 0;
    }
    function has(list, v) { return !v || arr(list).indexOf(v) >= 0; }
    function render() {
      crisis();
      var q = lc(form.q.value).trim(), city = lc(form.city.value).trim();
      var list = all.filter(function (t) {
        if (state.max && Number(t.feeLow) > state.max) return false;
        if (q && hay(t).indexOf(q) < 0) return false;
        if (city && lc(t.city).indexOf(city) < 0 && !online(t)) return false;
        if (form.online.checked && !online(t)) return false;
        if (form.inperson.checked && !inPerson(t)) return false;
        if (form.open.checked && !(t.lowCostSpots > 0)) return false;
        if (form.consult.checked && !t.freeConsult) return false;
        if (form.billing.checked && arr(t.payment).indexOf('Direct billing to insurance') < 0) return false;
        if (form.supervised.checked && !t.supervised) return false;
        if (!has(t.issues, form.issue.value) || !has(t.approaches, form.approach.value) || !has(t.sessionTypes, form.type.value)) return false;
        if (!has(t.ages, form.age.value) || !has(t.languages, form.lang.value) || !has(t.communities, form.community.value)) return false;
        if (form.gender.value && t.gender !== form.gender.value) return false;
        if (form.faith.value && t.faith !== form.faith.value) return false;
        if (form.designation.value && t.designation !== form.designation.value) return false;
        return true;
      });
      var sort = document.getElementById('sort').value;
      list.sort(function (a, b) {
        if (sort === 'open') return ((b.lowCostSpots > 0) - (a.lowCostSpots > 0)) || a.feeLow - b.feeLow;
        return a.feeLow - b.feeLow;
      });
      var real = all.filter(function (t) { return !t.sample; }).length;
      document.getElementById('count').textContent = !list.length ? 'Find a therapist' : list.length + (list.length === 1 ? ' therapist' : ' therapists') + (form.issue.value ? ' for ' + form.issue.value.toLowerCase() : '');
      document.getElementById('summary').innerHTML = real ? 'Showing registered therapists with reduced-fee spots.' :
        '<strong>We\'re onboarding our first therapists.</strong> These are sample profiles showing how listings will look. <a href="/for-therapists/">Therapists: list your practice</a>';
      var box = document.getElementById('list');
      if (!list.length) {
        box.innerHTML = '<div class="card" style="text-align:center;border-style:dashed"><h2 style="font-size:23px;margin-bottom:6px">No one fits all of those filters yet</h2><p class="muted" style="margin:0 0 14px">Try a higher price, online sessions or fewer filters. Free help may also fit.</p><a class="btn ghost" href="/find-help/">Get a free help plan</a></div>';
        return;
      }
      box.innerHTML = list.map(card).join('');
    }
  }

  function profile() {
    var id = new URLSearchParams(location.search).get('id') || decodeURIComponent((location.pathname.match(/\/therapist\/([^\/]+)\/?$/) || [])[1] || '');
    var box = document.getElementById('profile');
    load().then(function (all) {
      var t = all.filter(function (x) { return x.id === id; })[0];
      if (!t) {
        box.innerHTML = '<div class="card" style="text-align:center;padding:40px"><h1 style="font-size:30px;margin-bottom:10px">Profile not found</h1><p class="muted">This therapist may no longer be listed.</p><a class="btn" href="/therapists/">Back to search</a></div>';
        return;
      }
      document.title = t.name + ', ' + t.designation + (t.city ? ' in ' + t.city : '') + ' | Cheap Therapy';
      var first = t.sample ? 'this therapist' : esc((t.name || '').split(' ')[0]);
      function list(a) { return arr(a).length ? '<ul class="plist">' + arr(a).map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '<p class="muted" style="margin:0">Not specified</p>'; }
      function sec(title, inner) { return '<section class="card" style="padding:28px"><h2 style="font-size:22px;margin-bottom:12px">' + title + '</h2>' + inner + '</section>'; }
      function row(k, v) { return v ? '<div class="prow"><span class="muted">' + k + '</span><strong>' + v + '</strong></div>' : ''; }
      var contact = [];
      if (t.sample) {
        contact.push('<p class="sample" style="margin:0">This is a sample profile. Real therapists are being added now.</p><a class="btn" href="/for-therapists/">Therapists: create your profile</a>');
      } else {
        if (t.bookingUrl) contact.push('<a class="btn" href="' + esc(t.bookingUrl) + '" rel="noopener" target="_blank">' + (t.freeConsult ? 'Book a free consultation' : 'Book a session') + '</a>');
        if (t.email) contact.push('<a class="btn' + (t.bookingUrl ? ' ghost' : '') + '" href="mailto:' + esc(t.email) + '?subject=' + encodeURIComponent('Therapy inquiry from Cheap Therapy') + '">Email ' + first + '</a>');
        if (t.phone) contact.push('<a class="btn ghost" href="tel:' + esc(String(t.phone).replace(/[^0-9+]/g, '')) + '">Call ' + esc(t.phone) + '</a>');
        if (t.website) contact.push('<a href="' + esc(t.website) + '" rel="noopener" target="_blank">Visit website</a>');
      }
      var specs = arr(t.specialties);
      var other = arr(t.issues).filter(function (x) { return specs.indexOf(x) < 0; });
      box.innerHTML =
        (t.sample ? '<p class="sample" style="margin:0 0 16px">Sample profile: this shows how listings look. The details are illustrative, not a real therapist.</p>' : '') +
        '<div style="display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start">' +
        '<div style="flex:999 1 560px;min-width:0;display:flex;flex-direction:column;gap:18px">' +
        '<section class="card" style="display:flex;flex-wrap:wrap;gap:26px;padding:30px">' + avatar(t, 150) +
        '<div style="flex:1 1 300px;min-width:0;display:flex;flex-direction:column;gap:10px"><h1 style="font-size:40px">' + esc(t.name) + (t.pronouns ? ' <span class="muted" style="font:500 18px var(--body)">(' + esc(t.pronouns) + ')</span>' : '') + '</h1>' +
        '<p class="muted" style="margin:0">' + esc(t.designation) + ' · ' + where(t) + '</p>' +
        '<div class="chips" style="gap:8px">' + (t.sample ? '<span class="badge sand">Sample profile</span>' : '<span class="badge">Registration verified</span>') +
        (t.lowCostSpots > 0 ? '<span class="badge">' + esc(t.lowCostSpots) + ' low-cost spots open</span>' : '') +
        (t.freeConsult ? '<span class="badge grey">Free 15-min consultation</span>' : '') + (online(t) ? '<span class="badge grey">Offers online sessions</span>' : '') + '</div>' +
        (t.summary ? '<p style="margin:4px 0 0;font:500 20px/1.45 var(--display);color:#0F2A52">' + esc(t.summary) + '</p>' : '') + '</div></section>' +
        sec('About ' + first, '<div class="prose">' + esc(t.bio || '').split('\n').filter(Boolean).map(function (p) { return '<p>' + p + '</p>'; }).join('') + '</div>') +
        sec('Specialties and expertise', (specs.length ? '<p class="tiny" style="margin:0 0 8px">Top specialties</p><div class="chips" style="margin-bottom:16px">' + specs.map(function (x) { return '<span class="badge" style="font-size:15px;padding:8px 14px">' + esc(x) + '</span>'; }).join('') + '</div>' : '') +
          (other.length ? '<p class="tiny" style="margin:0 0 6px">Also works with</p>' + list(other) : '')) +
        '<div class="grid">' +
        sec('Client focus', '<p class="tiny" style="margin:0 0 4px">Ages</p>' + list(t.ages) + (arr(t.communities).length ? '<p class="tiny" style="margin:12px 0 4px">Communities</p>' + list(t.communities) : '') +
          '<p class="tiny" style="margin:12px 0 4px">Languages</p>' + list(t.languages) + (t.faith ? '<p class="tiny" style="margin:12px 0 4px">Faith-informed</p>' + list([t.faith]) : '')) +
        sec('Treatment approach', '<p class="tiny" style="margin:0 0 4px">Types of therapy</p>' + list(t.approaches) +
          '<p class="tiny" style="margin:12px 0 4px">Modality</p>' + list(t.sessionTypes) + '<p class="tiny" style="margin:12px 0 4px">Formats</p>' + list(t.formats)) +
        '</div>' +
        sec('Qualifications', row('Designation', esc(t.designation)) + row('Regulatory college', t.sample ? '' : esc(t.college)) + row('Registration #', t.sample ? '' : esc(t.registration)) +
          row('Years in practice', esc(t.yearsInPractice || '')) + row('Education', esc(t.education || '')) + row('Clinical supervisor', t.supervised ? esc(t.supervisor || '') : '')) +
        '<p class="tiny" style="margin:0">Cheap Therapy does not show reviews or testimonials, in line with the advertising rules for regulated health professionals in Ontario. Bookings and cancellations are arranged directly with the therapist.</p></div>' +
        '<aside style="flex:1 1 320px;max-width:390px;min-width:0;display:flex;flex-direction:column;gap:16px;position:sticky;top:84px">' +
        '<section class="card" style="border:3px solid #FFCF4A;display:flex;flex-direction:column;gap:10px"><h2 style="font-size:20px">Finances</h2>' +
        row('Reduced fee', fee(t)) + row('Standard session', t.standardFee ? '$' + esc(t.standardFee) : '') + row('Couples session', t.couplesFee ? '$' + esc(t.couplesFee) : '') +
        row('Session length', esc(t.sessionLength || 50) + ' min') +
        (arr(t.payment).length ? '<p class="tiny" style="margin:0">Payment: ' + esc(arr(t.payment).join(', ')) + '</p>' : '') +
        (arr(t.insurers).length ? '<p class="tiny" style="margin:0">Direct billing: ' + esc(arr(t.insurers).join(', ')) + '</p>' : '') +
        '<p class="tiny" style="margin:0">Set by the therapist. Psychotherapy from regulated professionals is HST-exempt in Ontario. Check your benefits plan for coverage.</p></section>' +
        '<section class="card" style="display:flex;flex-direction:column;gap:12px"><h2 style="font-size:20px">Contact ' + first + '</h2>' + contact.join('') +
        '<p class="tiny" style="margin:0">You contact the therapist directly; we never see your messages. Please don\'t share detailed health information in a first message.</p></section>' +
        (t.city || t.address ? '<section class="card"><h2 style="font-size:20px;margin-bottom:8px">Location</h2><p class="muted" style="margin:0">' + esc(t.address || '') + (t.address ? '<br>' : '') + esc(t.city || '') + (t.city ? ', ON' : '') + (online(t) ? '<br>Also available online across Ontario' : '') + '</p></section>' : '') +
        '<p class="small" style="margin:0;color:#4A3800;background:#FFF1C4;padding:14px;border-radius:10px">In crisis? Call or text 9-8-8 any time, or 911 in an emergency.</p></aside></div>';
    });
  }
  return { search: search, profile: profile, embed: embed };
})();
