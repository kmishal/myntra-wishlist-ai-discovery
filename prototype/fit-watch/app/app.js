/* ============================================================================
   app.js — screens, routing, rendering.
   All product copy here is what would actually ship. The banned phrases in
   edgecases.md §8 appear nowhere in this file.

   The flow starts on the product page. There is no consent screen: WhatsApp is
   the shopper's standing notification channel, so Follow confirms the channel
   in one line rather than interrupting with a separate opt-in. What that
   assumes, and when it stops being safe, is written in edgecases.md §4.
   ========================================================================== */

const el = id => document.getElementById(id);

const ui = {
  screen: 's-pdp',
  pdpSize: null,
  evidenceCtx: 'pdp',
  suppression: null,
  sizePromptMode: 'saved-item',
  testFeedback: null
};

/* --- little bits ---------------------------------------------------------- */
function tee(kind){
  const fill = kind === 'tee-white' ? '#F2EFE9' : '#2A2D34';
  const stroke = kind === 'tee-white' ? '#C9C2B4' : 'rgba(255,255,255,.25)';
  return `<svg viewBox="0 0 100 112" aria-hidden="true">
    <path d="M32 6 L20 12 L6 26 L18 40 L26 33 L26 106 L74 106 L74 33 L82 40 L94 26 L80 12 L68 6
             C68 17 32 17 32 6 Z" fill="${fill}" stroke="${stroke}" stroke-width="1.5"/>
  </svg>`;
}
function art(p, overlay){
  return `<div class="art art-black">${tee(p.art)}${overlay || ''}</div>`;
}
const rupee = n => '₹' + n.toLocaleString('en-IN');
const P = () => PRODUCTS['rigo-polo'];

function mtopSimple(){
  return `<div class="mtop">
    <button class="back" data-go="s-pdp">←</button>
    <span class="mlogo"><span>M</span><span>M</span></span>
    <span class="mwordmark">MYNTRA</span>
    <span class="spacer"></span>
    <button class="micon">⌕</button>
    <button class="micon" data-go="s-collections">${heartIcon()}</button>
    <button class="micon">⌸</button>
  </div>`;
}
function mtopSearch(){
  return `<div class="mtop">
    <button class="back">←</button>
    <span class="msearch"><span class="mlogo" style="font-size:15px"><span>M</span><span>M</span></span> Search in Myntra <span class="spacer"></span>⌕</span>
    <button class="micon" data-go="s-collections">${heartIcon()}</button>
    <button class="micon">⌸</button>
  </div>`;
}
function heartIcon(){
  const dot = (state.watch && state.watch.qualifiedSinceFollow.length) ? '<span class="wl-dot"></span>' : '';
  return `♡${dot}`;
}

/* The demo's one forward control, in place of the hidden clock panel. It is
   labelled as a jump so nobody mistakes it for a thing the shopper would tap. */
function jumpBar(position){
  if (!state.watch || state.watch.state === 'stopped') return '';
  if (state.pendingAlert) return '';
  return `<button class="jump ${position === 'top' ? 'jump-top' : ''}" data-jump="6">
    <b>Demo</b> Jump ahead 6 days, to when a verified size-${state.watch.size} buyer posts a new review
  </button>`;
}

/* --- routing -------------------------------------------------------------- */
const RENDER = {
  's-pdp': renderPDP,
  's-sizeprompt': renderSizePrompt,
  's-evidence': renderEvidence,
  's-confirmed': renderConfirmed,
  's-whatsapp': renderWhatsApp,
  's-destination': renderDestination,
  's-bought': renderBought,
  's-collections': renderCollections
};

function show(id){
  ui.screen = id;
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  const node = el(id);
  node.innerHTML = RENDER[id]();
  node.classList.add('active');
  el('viewport').scrollTop = 0;
  renderTestPanel();
}
function refresh(){ show(ui.screen); }

/* ===========================================================================
   SCREEN 1 — the product page. Where the prototype starts.
   Note the ♡ sits in the row under the photo, ABOVE the size selector, exactly
   as it does on the real page — which is why a save can carry no size.
   =========================================================================== */
function renderPDP(){
  const p = P();
  const saved = !!currentSave();
  const sizes = p.sizes.map(s => {
    const out = p.stock[s] === false;
    const on = ui.pdpSize === s;
    return `<button class="size ${on?'on':''} ${out?'out':''}" ${out?'disabled':''} data-size="${s}">${s}</button>`;
  }).join('');

  return `${mtopSearch()}
    <div class="hero art art-hero">
      ${tee(p.art)}
      <div class="ribbon-30day">30Day BestPrice</div>
      <div class="ratechip right"><span>${p.rating}</span><span class="star">★</span><span class="cnt">${p.ratingCount}</span></div>
    </div>
    <div class="pdp-actions">
      <button title="360° view">◫</button>
      <button class="${saved?'on':''}" data-pdpheart="1"
        title="${saved ? 'Remove from wishlist' : 'Save to wishlist'}"
        aria-label="${saved ? 'Remove from wishlist' : 'Save to wishlist'}">${saved?'♥':'♡'}</button>
      <button title="Share">↗</button>
    </div>
    <div class="pdp-title">
      <h1><b>${p.brand}</b> <span>${p.name}</span></h1>
      <div class="pdp-price">
        <span class="mrp">MRP ${rupee(p.mrp)}</span>
        <span class="now">${rupee(p.price)}</span>
        <span class="off">${p.off}% OFF!</span>
      </div>
      <div class="pdp-bestprice">30Day BestPrice</div>
    </div>
    <div class="pdp-buttons">
      <button class="btn-buynow" data-bag="1">Buy Now</button>
      <button class="btn-bag" data-bag="1">Add to Bag</button>
    </div>
    <div class="sizeblock">
      <h3>Select size</h3>
      <div class="sizes">${sizes}</div>
      <div class="below-fold">
        <b>Each size tells a different story.</b> Pick one and tap ♡ above. Every size on this
        product has a different amount of fit evidence behind it. Follow remains available
        after you see what buyers of that size have already said.
      </div>
    </div>`;
}

/* ===========================================================================
   SCREEN 2 — size prompt. Only appears when the save carried no size.
   The wording asks what the shopper is CONSIDERING, never what size they are.
   =========================================================================== */
function renderSizePrompt(){
  const p = P();
  const tryingAnother = ui.sizePromptMode === 'try-another';
  const sizes = p.sizes.map(s =>
    `<button class="size ${p.stock[s]===false?'out':''}" data-picksize="${s}">${s}</button>`).join('');
  return `${crumbs(p)}
    <div class="sheet">
      <h2>Which size are you considering?</h2>
      <p>${tryingAnother
        ? 'Choose another size to see what buyers of that exact size said about the fit. The product is not saved while you decide.'
        : 'Saved to your wishlist. Tell us the size you have in mind and we’ll show you what buyers of that exact size said about the fit.'}</p>
      <div class="sizes" style="margin:6px 0 4px">${sizes}</div>
      <p style="font-size:12.5px;margin-top:14px">
         We don’t guess this from your past orders, your browsing or anything else about you.
         The only reason we ask is to know whose reviews to show you.</p>
      <div class="stack">
        <button class="btn btn-quiet" data-go="${tryingAnother ? 's-pdp' : 's-collections'}">${tryingAnother ? 'Back to product' : 'Not now'}</button>
      </div>
    </div>`;
}

function crumbs(p){
  const s = currentSave();
  return `<div class="crumbs">
    <button class="back" data-go="s-pdp">←</button>
    <div class="thumb">${art(p)}</div>
    <div><b>${p.brand}</b><small>${p.name}${s && s.size ? ' · size ' + s.size : ''}</small></div>
  </div>`;
}

/* ===========================================================================
   SCREEN 3 — the evidence module.
   Runs BEFORE Follow is offered, so the shopper sees what already exists first.
   =========================================================================== */
function renderEvidence(){
  const p = P();
  const save = currentSave();
  const size = (save && save.size) || ui.pdpSize || 'M';
  const list = evidenceForSize(size);
  const st = evidenceState(size);
  const w = state.watch;
  const newIds = w ? w.qualifiedSinceFollow : [];

  logEventOnce('fit_evidence_impression', {
    product_id: p.id, size, evidence_count: list.length,
    photo_available: list.some(e => e.hasPhoto), source_surface: ui.evidenceCtx
  });

  let body;
  if (st === 'none'){
    const others = state.evidence.filter(e => e.purchasedSize !== size && hasFitInformation(e)).length;
    body = `<div class="evempty">
      <strong>Nobody has reviewed size ${size} yet.</strong>
      <span>${others} people have written about the fit in other sizes. We’re not showing those
      here — how size ${otherSizesLabel(size)} runs tells you nothing reliable about size ${size}.</span>
    </div>`;
  } else {
    body = splitNote(size) + `<div class="evlist">${list.map(e => evCard(e, newIds.includes(e.id))).join('')}</div>`;
  }

  let enoughNote = '';
  if (st === 'sufficient'){
    enoughNote = `
      <div class="evempty" style="margin:0 0 14px">
        <strong>That’s probably enough to decide on.</strong>
        <span>${list.length} verified buyers of size ${size} have described the fit, and they
        broadly agree. You can still follow if you want to hear when another verified buyer adds fit feedback.</span>
      </div>`;
  }

  let offer;
  if (!w){
    logEventOnce('fit_watch_cta_viewed', {
      product_id: p.id, size, consent_eligible: true, source_surface: ui.evidenceCtx
    });
    offer = `<div class="sheet" style="padding-top:6px">
      ${enoughNote}
      <h2 style="font-size:16.5px">Want to know if that changes?</h2>
      <p>We’ll watch size ${size} on this product for 30 days. If a verified buyer of size ${size}
         posts new fit feedback, you’ll get one WhatsApp message on ${SHOPPER.maskedNumber} —
         and it’ll be here in your wishlist either way.</p>
      <div class="stack">
        ${st === 'sufficient'
          ? '<button class="btn btn-primary" data-bag="1">Add to Bag</button><button class="btn btn-ghost" data-follow="1">Follow fit updates</button>'
          : '<button class="btn btn-primary" data-follow="1">Follow fit updates</button>'}
        <button class="btn btn-ghost" data-try-size="1">Try another size</button>
        <button class="btn btn-quiet" data-go="${save ? 's-collections' : 's-pdp'}">Not now</button>
      </div></div>`;
  } else {
    offer = `<div class="sheet" style="padding-top:6px"><div class="stack">
      <button class="btn btn-ghost" disabled aria-pressed="true">Following fit updates</button>
      <button class="btn btn-primary" data-bag="1">Add to Bag</button>
      <button class="btn btn-ghost" data-go="s-collections">Back to wishlist</button>
      <button class="btn btn-quiet" data-try-size="1">Try another size</button>
    </div></div>`;
  }

  const total = state.evidence.filter(e => hasFitInformation(e)).length;
  return `${crumbs(p)}
    <div class="evhead">
      <h2>Fit reviews for size ${size}</h2>
      <span class="cnt">${list.length} of ${total} on this product</span>
    </div>
    ${body}
    <p class="disclaimer">Everyone here bought this exact product in size ${size}. Buying the same
      size doesn’t make someone the same shape as you — read this as what the garment did for
      them, not as a prediction about you.</p>
    ${offer}`;
}

function otherSizesLabel(size){
  const others = [...new Set(state.evidence.filter(e => e.purchasedSize !== size && hasFitInformation(e))
    .map(e => e.purchasedSize))];
  return others.join(' or ') || 'another size';
}

function splitNote(size){
  const b = fitBreakdown(size);
  const keys = Object.keys(b);
  if (keys.length < 2) return '';
  const parts = keys.map(k => `${b[k]} said ${k}`).join(', ');
  return `<div class="evsplit"><b>These reviews don’t agree.</b>
    Of ${evidenceForSize(size).length} verified size-${size} buyers: ${parts}. You’re seeing the
    split rather than an average, because the average would hide it.</div>`;
}

function evCard(e, isNew){
  const fitClass = !e.fitOutcome ? '' :
    e.fitOutcome.startsWith('tighter') ? 'fit-tight' :
    e.fitOutcome.startsWith('looser') ? 'fit-loose' : 'fit-as';
  return `<div class="evcard ${isNew?'new':''}">
    <div class="row1">
      <span class="vp">✓ Verified buyer · purchased size ${e.purchasedSize}</span>
      ${e.fitOutcome ? `<span class="fitpill ${fitClass}">${e.fitOutcome}</span>` : ''}
      ${isNew ? '<span class="newflag">NEW</span>' : ''}
    </div>
    <p>${e.text}</p>
    ${e.hasPhoto ? '<div class="evphoto">CUSTOMER-SUBMITTED PHOTOGRAPH</div>' : ''}
    <div class="evmeta">${e.usualSize ? `Usually wears ${e.usualSize} · ` : ''}${
      e.createdDay < 0 ? `Posted ${-e.createdDay} days before you saved this`
                       : `Posted on day ${e.createdDay}`}</div>
  </div>`;
}

/* ===========================================================================
   SCREEN 4 — watch confirmed. No separate consent step: the channel is stated
   in a line, with the way out next to it.
   =========================================================================== */
function renderConfirmed(){
  const p = P();
  const w = state.watch;
  const soldOut = p.stock[w.size] === false;
  return `${crumbs(p)}
    <div class="jump-wrap">${jumpBar('top')}</div>
    <div class="sheet">
    <h2>We’ll watch size ${w.size} for 30 days</h2>
    <p class="lead">If a verified buyer of size ${w.size} posts new fit feedback on this product,
       you’ll get one WhatsApp message. If nothing new arrives, you won’t hear from us at all.</p>
    <div class="consentbox">
      <div class="crow"><span>Watching</span><b>${p.brand} · size ${w.size}</b></div>
      <div class="crow"><span>Until</span><b>day ${w.expiryDay}</b></div>
      <div class="crow"><span>Messages</span><b>one, at most</b></div>
      <div class="crow"><span>On WhatsApp at</span><b>${SHOPPER.maskedNumber}</b></div>
      <div class="crow"><span>Reviews on file now</span><b>${w.snapshot.length}</b></div>
    </div>
    <p style="font-size:12.5px;margin-top:12px">Sent to the WhatsApp number on your account, because
       that’s where you already get updates about things you’ve saved.
       <a href="#" data-stop="confirm">Stop fit updates</a> whenever you like.</p>
    ${soldOut ? `<p style="margin-top:10px;font-size:13px">Size ${w.size} is out of stock right now.
      We’ll keep watching, but we won’t message you while it can’t be bought.</p>` : ''}
    <p style="font-size:12.5px;margin-top:12px">Anything new lands in your wishlist whether or not the
       message reaches you. Missing the WhatsApp costs you nothing.</p>
    <div class="stack">
      <button class="btn btn-ghost" data-go="s-collections">Go to my wishlist</button>
    </div>
  </div>`;
}

/* ===========================================================================
   SCREEN 5 — the wishlist
   =========================================================================== */
function renderCollections(){
  const save = currentSave();
  const p = P();
  const w = state.watch;

  let supp = '';
  if (ui.suppression && w){
    supp = `<div class="suppress">
      <b>New size-${w.size} fit review added — no message sent</b>
      <p>We didn’t send the WhatsApp because ${ui.suppression}. The review is here, in your wishlist,
         which is where it would have taken you anyway.</p></div>`;
  }

  if (!save || state.world.removed){
    return `${mtopSimple()}<div class="colhead"><h2>Wishlist</h2></div>
      <div class="emptywl">Nothing saved yet. Tap ♡ on a product to save it.</div>`;
  }

  let badge = '';
  if (w){
    if (state.world.purchased)                badge = `<div class="wbadge ended">Bought · watch closed</div>`;
    else if (w.qualifiedSinceFollow.length)   badge = `<div class="wbadge trig"><span class="dot"></span>
      ${w.qualifiedSinceFollow.length} new fit ${w.qualifiedSinceFollow.length===1?'review':'reviews'} for size ${w.size}</div>`;
    else if (w.state === 'expired')           badge = `<div class="wbadge ended">Watch ended · no new size-${w.size} reviews arrived</div>`;
    else if (w.state === 'stopped')           badge = `<div class="wbadge ended">Updates stopped</div>`;
    else                                      badge = `<div class="wbadge active">Watching size ${w.size} · ${daysLeft()} days left</div>`;
  }

  return `${mtopSimple()}
    <div class="colhead"><h2>Wishlist</h2><p>1 item${save.size ? ' · size ' + save.size : ''}</p></div>
    ${supp}
    <div class="grid">
      <div class="card wcard" data-card="rigo-polo" role="link" tabindex="0"
        aria-label="Open ${p.brand} ${p.name}">
        ${art(p)}
        <div class="card-body">
          <button class="card-heart on" data-unsave="1" aria-label="Remove from wishlist">♥</button>
          <div class="card-brand">${p.brand}</div>
          <div class="card-name">${p.name}</div>
          <div class="card-price"><span class="mrp">${rupee(p.mrp)}</span><span class="now">${rupee(p.price)}</span>
            <span class="off">${p.off}% OFF</span></div>
        </div>
        ${badge}
      </div>
    </div>
    <div style="padding:0 14px 14px">${jumpBar()}</div>`;
}

/* ===========================================================================
   SCREEN 6 — the message, as it arrives on the shopper's phone.
   THEATRE. Nothing is sent. Product thumbnail only: no customer photograph
   goes into the message in the MVP — edgecases.md §7.2.
   =========================================================================== */
function renderWhatsApp(){
  const w = state.watch;
  const ev = state.evidence.find(e => e.id === state.pendingAlert.evidenceId);
  const p = PRODUCTS[w.productId];
  const what = ev.hasPhoto ? 'added a new photo and fit review' : 'added new fit feedback';

  return `<div class="wa">
    <div class="wa-sim">SIMULATED — this message was not sent, and no number was used</div>
    <div class="wa-head">
      <button class="wa-back" data-go="s-collections">←</button>
      <div class="wa-av">M</div>
      <div><b>Myntra</b><small>business account</small></div>
      <span class="spacer"></span>
      <span class="wa-icons">⌕ ⋮</span>
    </div>
    <div class="wa-body">
      <div class="wa-day">TODAY</div>
      <div class="wa-msg">
        <div class="wa-thumb art art-black">${tee(p.art)}</div>
        <h4>New fit evidence for your saved T-shirt</h4>
        <p>A verified buyer who purchased <b>size ${w.size}</b> ${what} on the ${p.brand} ${p.name}.</p>
        <span class="wa-time">11:42</span>
        <button class="wa-cta" data-open="1">See the new review</button>
        <button class="wa-cta" data-stop="whatsapp">Stop fit updates</button>
      </div>
      <p class="wa-foot">One message per watched item, for the whole 30 days. No offer, no discount,
        no “only 2 left” — the only thing this message carries is the evidence you asked for.</p>
    </div>
    <div class="wa-input"><span>Message</span><span class="wa-send">➤</span></div>
  </div>`;
}

/* ===========================================================================
   SCREEN 7 — where the message lands. The exact review, size preselected, and
   the reviews that disagree still on the page — edgecases.md §7.
   =========================================================================== */
function renderDestination(){
  const w = state.watch;
  const p = PRODUCTS[w.productId];
  const ev = state.evidence.find(e => e.id === state.pendingAlert.evidenceId);
  const rest = evidenceForSize(w.size).filter(e => e.id !== ev.id);
  const soldOut = p.stock[w.size] === false;

  logEventOnce('fit_evidence_opened', {
    watch_id: w.watchId, evidence_id: ev.id, product_id: p.id, size: w.size,
    deep_link_success: true, day: state.day
  });

  return `${crumbs(p)}
    <div class="evhead"><h2>New · size ${w.size}</h2><span class="cnt">arrived day ${ev.createdDay}</span></div>
    <div class="evlist">${evCard(ev, true)}</div>
    ${soldOut ? `<div class="suppress"><b>Size ${w.size} is out of stock right now</b>
       <p>We’ve still shown you the review you came for, and we’re not sending you to a different product.</p></div>` : ''}
    ${rest.length ? `<div class="evhead" style="padding-top:4px">
        <h2 style="font-size:15px">Everything else for size ${w.size}</h2></div>
      <div class="evlist">${rest.map(e => evCard(e, false)).join('')}</div>` + splitNote(w.size) : ''}
    <p class="disclaimer">Nothing is hidden here to make the update look worthwhile. Where the
      reviews disagree, you see all of them.</p>
    <div class="sheet" style="padding-top:4px"><div class="stack">
      <button class="btn btn-primary" data-bag="1" ${soldOut?'disabled style="opacity:.45"':''}>Add to Bag</button>
      <button class="btn btn-ghost" data-go="s-collections">Keep it saved</button>
      <button class="btn btn-quiet" data-stop="destination">Stop fit updates for this item</button>
    </div></div>`;
}

/* SCREEN 8 — bought */
function renderBought(){
  const p = P();
  const save = currentSave();
  return `${mtopSimple()}<div class="sheet" style="padding-top:30px;text-align:center">
    <div class="tick">✓</div>
    <h2>Added to bag</h2>
    <p class="lead">${p.brand} ${p.name}${save && save.size ? ', size ' + save.size : ''}.</p>
    <div class="consentbox" style="text-align:left">
      <div class="crow"><span>Saved on</span><b>day ${save ? save.saveDay : 0}</b></div>
      <div class="crow"><span>Bought on</span><b>day ${state.day}</b></div>
      <div class="crow"><span>Inside 30 days?</span><b style="color:var(--green)">yes</b></div>
    </div>
    <p style="font-size:12.5px;margin-top:14px">This is the event the whole feature is judged on — and
       it counts at the level of the <b>person</b>, not the item. One purchase from anything this
       shopper saved, inside 30 days of saving it, is a success however many other items sit unbought.</p>
    <div class="stack"><button class="btn btn-ghost" data-go="s-collections">Back to wishlist</button></div>
  </div>`;
}

/* --- event log ------------------------------------------------------------ */
const _once = new Set();
function logEventOnce(name, props){
  const key = name + JSON.stringify(props);
  if (_once.has(key)) return;
  _once.add(key);
  logEvent(name, props);
}
function renderLog(){
  const b = el('logbody');
  if (!b) return;
  if (!state.events.length){ b.innerHTML = '<p class="logempty">Nothing yet. Save an item.</p>'; return; }
  b.innerHTML = state.events.map(e => {
    const cls = e.name === 'fit_alert_sent' ? 'sent' : e.name === 'fit_alert_suppressed' ? 'supp' : '';
    const dl = Object.entries(e.props).map(([k,v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('');
    return `<div class="logrow ${cls}"><span class="day">day ${e.day}</span>
      <code>${e.name}</code><dl>${dl}</dl></div>`;
  }).join('');
}

/* ===========================================================================
   Compact reviewer panel. The deeper rule checks remain in the engine but are
   deliberately hidden from this interface.
   =========================================================================== */
function renderTestPanel(){
  const status = el('test-status');
  const feedback = el('test-feedback');
  if (!status || !feedback) return;

  const w = state.watch;
  const ready = !!w && w.state !== 'stopped' && !state.pendingAlert &&
    !state.world.purchased && !state.world.consentWithdrawn;

  if (!w) status.textContent = 'Not watching yet';
  else if (state.world.purchased) status.textContent = `Size ${w.size} · purchased`;
  else if (state.world.consentWithdrawn) status.textContent = `Size ${w.size} · consent withdrawn`;
  else if (state.pendingAlert) status.textContent = `Size ${w.size} · WhatsApp ready`;
  else status.textContent = `Watching size ${w.size} · day ${state.day}`;

  document.querySelectorAll('[data-test-needs-watch]').forEach(button => {
    button.disabled = !ready;
  });
  feedback.textContent = ui.testFeedback ||
    (ready ? 'Choose one scenario.' : 'Follow an item to unlock these tests.');
}

function handleResult(r, injected){
  if (injected){
    const check = (r.checked || []).find(c => c.ev.id === injected.id);
    if (check && !check.q.ok){
      /* Not in the brief's fifteen events. Added because the brief asks for a
         size-linkage accuracy metric, and a rejection rate cannot be computed
         without recording rejections. */
      logEvent('fit_evidence_rejected', {
        evidence_id: injected.id, purchased_size: injected.purchasedSize,
        watched_size: state.watch ? state.watch.size : '—',
        reason: check.q.reason, day: state.day
      });
      ui.testFeedback = `Ignored — ${check.q.reason}.`;
    }
  }
  if (r.outcome === 'sent'){
    ui.suppression = null;
    ui.testFeedback = 'Matched the watched size — WhatsApp opened.';
    return show('s-whatsapp');
  }
  if (r.outcome === 'suppressed'){
    ui.suppression = r.suppression;
    ui.testFeedback = `No WhatsApp — ${r.suppression}.`;
    return show('s-collections');
  }
  refresh();
}

/* --- one delegated click handler ------------------------------------------ */
document.addEventListener('click', e => {
  const t = e.target.closest('button, a, [data-card]');
  if (!t) return;
  const d = t.dataset;
  if (t.tagName === 'A') e.preventDefault();

  if (d.go) return show(d.go);

  if (d.trySize){
    removeSavedItem('rigo-polo', 'shopper chose another size');
    ui.pdpSize = null;
    ui.sizePromptMode = 'try-another';
    ui.evidenceCtx = 'try_another_size';
    return show('s-sizeprompt');
  }

  if (d.card === 'rigo-polo'){
    const s = currentSave();
    ui.pdpSize = s && s.size ? s.size : null;
    ui.evidenceCtx = 'wishlist';
    return show('s-pdp');
  }

  if (d.pdpheart){
    if (currentSave()) {
      removeSavedItem('rigo-polo', 'item removed from product page');
      ui.suppression = null;
      return show('s-pdp');
    }
    saveItem('rigo-polo', ui.pdpSize);
    ui.evidenceCtx = 'pdp';
    ui.sizePromptMode = 'saved-item';
    return show(ui.pdpSize ? 's-evidence' : 's-sizeprompt');
  }

  if (d.size){ ui.pdpSize = d.size; return refresh(); }

  if (d.picksize){
    const save = currentSave();
    ui.pdpSize = d.picksize;
    if (save) save.size = d.picksize;
    ui.evidenceCtx = ui.sizePromptMode === 'try-another' ? 'try_another_size' : 'size_prompt';
    return show('s-evidence');
  }

  /* Follow. No consent screen — WhatsApp is the standing channel, so the
     record is written against the existing permission and the confirm screen
     names the channel and the way out. edgecases.md §4 covers when this
     assumption stops holding. */
  if (d.follow){
    const size = (currentSave() && currentSave().size) || ui.pdpSize;
    if (!currentSave()) saveItem('rigo-polo', size);
    recordConsent('reuse', 'accepted');
    createWatch('rigo-polo', size, 'existing-whatsapp-preference');
    return show('s-confirmed');
  }

  if (d.jump) return handleResult(jumpToNewEvidence(+d.jump));

  if (d.bag){
    state.world.purchased = true;
    const s = currentSave() || saveItem('rigo-polo', ui.pdpSize || 'M');
    logEvent('saved_item_add_to_bag', { product_id:'rigo-polo', size: s.size || '—',
      watch_id_if_any: state.watch ? state.watch.watchId : '—', day: state.day });
    logEvent('saved_item_purchased', { product_id:'rigo-polo', size: s.size || '—',
      save_day: s.saveDay, purchase_day: state.day, within_30_days: true });
    if (state.watch) logEvent('fit_watch_stopped',
      { watch_id: state.watch.watchId, reason: 'item purchased', day: state.day });
    return show('s-bought');
  }

  if (d.unsave){
    removeSavedItem('rigo-polo', 'item removed from wishlist');
    ui.suppression = null;
    return refresh();
  }

  if (d.open){
    logEvent('fit_alert_clicked', { notification_id:'n-' + state.pendingAlert.evidenceId,
      watch_id: state.watch.watchId, evidence_id: state.pendingAlert.evidenceId, day: state.day });
    return show('s-destination');
  }

  if (d.stop){
    stopWatch(d.stop === 'whatsapp' ? 'stopped from the WhatsApp message'
                                    : 'stopped inside the app');
    return show('s-collections');
  }

  if (d.adv !== undefined) return handleResult(advanceDays(+d.adv));

  if (d.inject){
    const { ev, result } = injectEvidence(d.inject);
    return handleResult(result, ev);
  }

  if (d.scenario){
    if (!state.watch){
      ui.testFeedback = 'Choose a size and Follow first.';
      return renderTestPanel();
    }
    if (d.scenario === 'purchased') state.world.purchased = true;
    if (d.scenario === 'consent') state.world.consentWithdrawn = true;
    const { ev, result } = injectEvidence('good-photo');
    return handleResult(result, ev);
  }

  if (d.world){
    state.world[d.world] = !state.world[d.world];
    if (d.world === 'sizeSoldOut' && state.watch)
      P().stock[state.watch.size] = !state.world.sizeSoldOut;
    return refresh();
  }
});

document.addEventListener('keydown', e => {
  if ((e.key === 'Enter' || e.key === ' ') && e.target.matches('[data-card]')) {
    e.preventDefault();
    e.target.click();
  }
});

/* --- chrome --------------------------------------------------------------- */
el('btn-help').onclick = () => el('helpmodal').hidden = false;
el('btn-help-close').onclick = () => el('helpmodal').hidden = true;
el('btn-reset').onclick = () => {
  resetState(); _once.clear();
  ui.pdpSize = null; ui.suppression = null;
  ui.sizePromptMode = 'saved-item';
  ui.testFeedback = null;
  P().stock = { S:true, M:true, L:true, XL:true };
  show('s-pdp');
};

/* --- boot ----------------------------------------------------------------- */
resetState();
show('s-pdp');
