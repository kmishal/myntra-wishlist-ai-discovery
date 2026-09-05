/* ============================================================================
   app.js — screens, routing, rendering, and the demo controls.
   All product copy here is what would actually ship. The banned phrases in
   edgecases.md §8 appear nowhere in this file.
   ========================================================================== */

const $ = s => document.querySelector(s);
const el = id => document.getElementById(id);

const ui = {
  screen: 's-listing',
  pdpSize: null,
  evidenceCtx: 'pdp',
  note: null,
  suppression: null,
  savedOther: {}
};

/* --- little bits ---------------------------------------------------------- */
const TEE = {
  'tee-black':  '#2A2D34',
  'tee-white':  '#F2EFE9',
  'tee-print':  '#33363D',
  'tee-graphic':'#2E2F34'
};
function tee(kind){
  const fill = TEE[kind] || '#2A2D34';
  const stroke = kind === 'tee-white' ? '#C9C2B4' : 'rgba(255,255,255,.25)';
  return `<svg viewBox="0 0 100 112" aria-hidden="true">
    <path d="M32 6 L20 12 L6 26 L18 40 L26 33 L26 106 L74 106 L74 33 L82 40 L94 26 L80 12 L68 6
             C68 17 32 17 32 6 Z" fill="${fill}" stroke="${stroke}" stroke-width="1.5"/>
  </svg>`;
}
function artClass(kind){
  return kind === 'tee-white' ? 'art-white'
       : kind === 'tee-print' ? 'art-print'
       : kind === 'tee-graphic' ? 'art-graphic' : 'art-black';
}
function art(p, overlay){
  return `<div class="art ${artClass(p.art)}">${tee(p.art)}${overlay || ''}</div>`;
}
const rupee = n => '₹' + n.toLocaleString('en-IN');

function mtopSimple(){
  return `<div class="mtop">
    <button class="back" data-go="s-listing">←</button>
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
    <button class="back" data-go="s-listing">←</button>
    <span class="msearch"><span class="mlogo" style="font-size:15px"><span>M</span><span>M</span></span> Search in Myntra <span class="spacer"></span>⌕</span>
    <button class="micon" data-go="s-collections">${heartIcon()}</button>
    <button class="micon">⌸</button>
  </div>`;
}
function heartIcon(){
  const n = state.saves.length + Object.keys(ui.savedOther).length;
  const dot = (state.watch && state.watch.qualifiedSinceFollow.length) ? '<span class="wl-dot"></span>' : '';
  return `♡${n ? dot : ''}`;
}

/* --- routing -------------------------------------------------------------- */
const RENDER = {
  's-listing': renderListing,
  's-pdp': renderPDP,
  's-sizeprompt': renderSizePrompt,
  's-evidence': renderEvidence,
  's-declined': renderDeclined,
  's-consent': renderConsent,
  's-confirmed': renderConfirmed,
  's-collections': renderCollections,
  's-whatsapp': renderWhatsApp,
  's-destination': renderDestination,
  's-bought': renderBought
};

function show(id){
  ui.screen = id;
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  const node = el(id);
  node.innerHTML = RENDER[id]();
  node.classList.add('active');
  el('viewport').scrollTop = 0;
  renderSidecar();
  renderDev();
}
function refresh(){ show(ui.screen); }

/* ===========================================================================
   SCREEN 1 — listing grid  (transcribed from the observed screenshot)
   A save from here carries no size at all. That is the whole reason this
   screen is in the prototype — architecture.md §3.1.
   =========================================================================== */
function renderListing(){
  const rigo = PRODUCTS['rigo-polo'];
  const cards = [cardFor(rigo, true)].concat(GRID_ORDER.map(id => cardFor(PRODUCTS[id], false)));
  return `${mtopSimple()}
    <div class="grid">${cards.join('')}</div>
    <div class="filterbar">
      <div><em>⇅</em>Sort</div><div><em>◠◡</em>Men</div><div><em>◷</em>Brand</div>
      <div><em>▣</em>Occasion</div><div><em>≡</em>Filters</div>
    </div>`;
}
function cardFor(p, isHero){
  const saved = isHero ? !!currentSave() : !!ui.savedOther[p.id];
  const rate = p.rating ? `<div class="ratechip"><span>${p.rating}</span><span class="star">★</span><span class="cnt">${p.ratingCount}</span></div>` : '';
  const ad = p.ad ? '<span class="badge-ad">AD</span>' : '';
  const bs = p.bestseller ? '<span class="ribbon-bestseller">BESTSELLER</span>' : '';
  const fwd = p.fwd ? '<span class="badge-fwd">fwd</span>' : '';
  const offer = p.offerPrice ? `<div class="card-offer">Best Price ${rupee(p.offerPrice)} <span style="font-weight:400">with offer</span></div>` : '';
  return `<div class="card" data-card="${p.id}">
    ${art(p, rate + ad + bs)}
    <div class="card-body">
      <button class="card-heart ${saved?'on':''}" data-heart="${p.id}" aria-label="Save">${saved?'♥':'♡'}</button>
      <div class="card-brand">${fwd}${p.brand}</div>
      <div class="card-name">${p.name}</div>
      <div class="card-price">
        <span class="mrp">${rupee(p.mrp)}</span><span class="now">${rupee(p.price)}</span>
        <span class="off">${p.off}% OFF</span>
      </div>
      ${offer}
    </div>
  </div>`;
}

/* ===========================================================================
   SCREEN 2 — PDP  (transcribed; note the heart sits ABOVE the size selector)
   =========================================================================== */
function renderPDP(){
  const p = PRODUCTS['rigo-polo'];
  const saved = !!currentSave();
  const sizes = p.sizes.map(s => {
    const out = p.stock[s] === false || (state.world.sizeSoldOut && s === 'M');
    const on = ui.pdpSize === s;
    return `<button class="size ${on?'on':''} ${out?'out':''}" ${out?'disabled':''} data-size="${s}">${s}</button>`;
  }).join('');

  return `${mtopSearch()}
    <div class="hero art ${artClass(p.art)} art-hero">
      ${tee(p.art)}
      <div class="ribbon-30day">30Day BestPrice</div>
      <div class="ratechip right"><span>${p.rating}</span><span class="star">★</span><span class="cnt">${p.ratingCount}</span></div>
    </div>
    <div class="pdp-actions">
      <button title="360° view">◫</button>
      <button class="${saved?'on':''}" data-pdpheart="1" title="Save">${saved?'♥':'♡'}</button>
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
      <button class="btn-buynow" data-buy="1">Buy Now</button>
      <button class="btn-bag" data-bag="1">Add to Bag</button>
    </div>
    <div class="sizeblock">
      <h3>Select size</h3>
      <div class="sizes">${sizes}</div>
      <div class="below-fold">
        <b>Where the heart is.</b> On the real page the ♡ sits in the row under the photo —
        above this size selector. So a shopper can save without ever choosing a size,
        which is why the next screen has to ask.
      </div>
    </div>`;
}

/* ===========================================================================
   SCREEN 3 — size prompt
   Wording is fixed: it asks what the shopper is CONSIDERING, never what size
   they are. Nothing is inferred from anything — edgecases.md §2.1.
   =========================================================================== */
function renderSizePrompt(){
  const p = PRODUCTS['rigo-polo'];
  const sizes = p.sizes.map(s => {
    const out = p.stock[s] === false;
    return `<button class="size ${out?'out':''}" data-picksize="${s}">${s}</button>`;
  }).join('');
  return `${crumbs(p)}
    <div class="sheet">
      <h2>Which size are you considering?</h2>
      <p>Saved to your wishlist. Tell us the size you have in mind and we’ll show you
         what buyers of that exact size said about the fit.</p>
      <div class="sizes" style="margin:6px 0 4px">${sizes}</div>
      <p style="font-size:12.5px;margin-top:14px">
         We don’t guess this from your past orders, your browsing or anything else about you.
         The only reason we ask is to know whose reviews to show you.</p>
      <div class="stack">
        <button class="btn btn-quiet" data-go="s-collections">Not now</button>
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
   SCREEN 4 — the evidence module
   Runs BEFORE anything is offered. Its job is to make the watch unnecessary
   whenever it can — edgecases.md §3.
   =========================================================================== */
function renderEvidence(){
  const p = PRODUCTS['rigo-polo'];
  const save = currentSave();
  const size = save ? save.size : 'M';
  const list = evidenceForSize(size);
  const st = evidenceState(size);
  const w = state.watch;
  const newIds = w ? w.qualifiedSinceFollow : [];

  logEventOnce('fit_evidence_impression', {
    product_id: p.id, size, evidence_count: list.length,
    photo_available: list.some(e => e.hasPhoto), source_surface: ui.evidenceCtx
  });

  let body = '';
  if (st === 'none'){
    const others = state.evidence.filter(e => e.purchasedSize !== size && hasFitInformation(e)).length;
    body = `<div class="evempty">
      <strong>No fit reviews yet for size ${size}.</strong>
      <span>${others ? `There are ${others} fit reviews for other sizes. We’re not showing them here — a review of size ${state.evidence.find(e=>e.purchasedSize!==size&&hasFitInformation(e)).purchasedSize} can’t tell you how size ${size} runs.` : 'This product has no fit reviews yet in any size.'}</span>
    </div>`;
  } else {
    body = splitNote(size) + `<div class="evlist">${list.map(e => evCard(e, newIds.includes(e.id))).join('')}</div>`;
  }

  /* The offer is made only when the evidence is thin or absent. */
  let offer = '';
  if (st === 'sufficient'){
    offer = `<div class="sheet" style="padding-top:6px">
      <div class="evempty" style="margin:0 0 14px">
        <strong>You’ve got enough to decide.</strong>
        <span>${list.length} verified buyers of size ${size} have described the fit. We’re not
        offering to watch this one — there’s nothing left to wait for.</span>
      </div>
      <div class="stack">
        <button class="btn btn-primary" data-bag="1">Add to Bag</button>
        <button class="btn btn-ghost" data-go="s-collections">Keep it saved</button>
      </div></div>`;
  } else if (!w){
    offer = `<div class="sheet" style="padding-top:6px">
      <h2 style="font-size:16.5px">Want to know if that changes?</h2>
      <p>We’ll watch size ${size} on this product for 30 days. If a verified buyer of size ${size}
         posts new fit feedback, we’ll tell you once — and it’ll be here in your wishlist either way.</p>
      <div class="stack">
        <button class="btn btn-primary" data-follow="1">Follow fit updates</button>
        <button class="btn btn-quiet" data-go="s-collections">Not now</button>
      </div></div>`;
    logEventOnce('fit_watch_cta_viewed', {
      product_id: p.id, size, consent_eligible: state.world.hasExistingConsent, source_surface: ui.evidenceCtx
    });
  } else {
    offer = `<div class="sheet" style="padding-top:6px"><div class="stack">
      <button class="btn btn-primary" data-bag="1">Add to Bag</button>
      <button class="btn btn-ghost" data-go="s-collections">Back to wishlist</button>
    </div></div>`;
  }

  return `${crumbs(p)}
    <div class="evhead">
      <h2>Fit reviews for size ${size}</h2>
      <span class="cnt">${list.length} of ${state.evidence.filter(e=>hasFitInformation(e)).length} on this product</span>
    </div>
    ${body}
    <p class="disclaimer">Every review here is from someone who bought this exact product in size ${size}.
      Buying the same size doesn’t make someone the same shape as you — treat this as what the
      garment did for them, not a prediction about you.</p>
    ${offer}`;
}

function splitNote(size){
  const b = fitBreakdown(size);
  const keys = Object.keys(b);
  if (keys.length < 2) return '';
  const parts = keys.map(k => `${b[k]} said ${k}`).join(', ');
  return `<div class="evsplit"><b>These reviews don’t agree.</b>
    Of ${evidenceForSize(size).length} verified size-${size} buyers: ${parts}. We’re showing you the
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
      e.createdDay < 0 ? `Posted ${-e.createdDay} days before you saved this` : `Posted on day ${e.createdDay}`}</div>
  </div>`;
}

/* ===========================================================================
   SCREEN 5 — consent.  Two variants, and which one you get depends only on
   whether an auditable record exists — edgecases.md §4.
   =========================================================================== */
function renderConsent(){
  const p = PRODUCTS['rigo-polo'];
  const size = currentSave().size;
  const reuse = state.world.hasExistingConsent;

  const receipt = `<div class="receipt"><b>What gets recorded</b>
    <div><span>Channel</span><span>WhatsApp</span></div>
    <div><span>Purpose</span><span>Fit updates · this product &amp; size</span></div>
    <div><span>Destination</span><span>${SHOPPER.maskedNumber}</span></div>
    <div><span>Copy version</span><span>${reuse ? SHOPPER.existingConsent.copyVersion : 'fitwatch-optin-v1'}</span></div>
    <div><span>Source</span><span>${reuse ? 'reused · preference centre, 11 Apr 2026' : 'one-tap opt-in at Follow'}</span></div>
    <div><span>Withdraw</span><span>Stop, any time</span></div>
  </div>`;

  if (reuse){
    return `${crumbs(p)}<div class="sheet">
      <h2>Follow fit updates for size ${size}</h2>
      <p class="lead">We’ll send <b>one</b> WhatsApp update to <b>${SHOPPER.maskedNumber}</b> if a
        verified buyer of size ${size} posts new fit evidence in the next 30 days.</p>
      <div class="consentbox">
        You already allow Myntra to message you on WhatsApp about products you’ve saved
        (set on 11 Apr 2026). We’re confirming rather than assuming.
        <div style="margin-top:8px" class="num">${SHOPPER.maskedNumber}</div>
      </div>
      ${receipt}
      <div class="stack">
        <button class="btn btn-primary" data-consent="reuse">Follow on WhatsApp</button>
        <button class="btn btn-ghost" data-change="1">Change number</button>
        <button class="btn btn-quiet" data-consent-no="1">Not now</button>
      </div></div>`;
  }
  return `${crumbs(p)}<div class="sheet">
    <h2>Get new size-${size} fit reviews on WhatsApp</h2>
    <p class="lead">We’ll send <b>at most one</b> update during the next 30 days, and only if a
       verified buyer of size ${size} posts new fit feedback on this exact product. Stop any time.</p>
    <div class="consentbox">
      We don’t have a WhatsApp permission on file for this. Accepting general terms or giving a
      delivery number isn’t the same thing, so we’re asking properly.
      <div style="margin-top:8px" class="num">${SHOPPER.maskedNumber}</div>
    </div>
    ${receipt}
    <div class="stack">
      <button class="btn btn-wa" data-consent="optin">Send on WhatsApp</button>
      <button class="btn btn-quiet" data-consent-no="1">Not now</button>
    </div></div>`;
}

/* SCREEN 6 — declined. No watch is created: WhatsApp is the only channel in
   this test, so a watch would be a promise we can't keep — edgecases.md §4.4. */
function renderDeclined(){
  const p = PRODUCTS['rigo-polo'];
  return `${crumbs(p)}<div class="sheet">
    <h2>Kept in your wishlist</h2>
    <p class="lead">We won’t send fit updates. WhatsApp is the only way we can deliver them right
       now, so rather than start a watch we can’t finish, we’ve left the item saved.</p>
    <p>New size-${currentSave().size} reviews will still show up here whenever you come back to it.</p>
    <div class="stack"><button class="btn btn-ghost" data-go="s-collections">Go to wishlist</button></div>
  </div>`;
}

/* SCREEN 7 — watch confirmed */
function renderConfirmed(){
  const p = PRODUCTS['rigo-polo'];
  const w = state.watch;
  const sizeOut = PRODUCTS['rigo-polo'].stock[w.size] === false || state.world.sizeSoldOut;
  return `${crumbs(p)}<div class="sheet">
    <h2>We’ll watch size ${w.size} for 30 days</h2>
    <p class="lead">If a verified buyer of size ${w.size} posts new fit feedback on this product,
       we’ll message you once on WhatsApp. If nothing new arrives, you won’t hear from us at all.</p>
    <div class="consentbox">
      <div style="display:flex;justify-content:space-between"><span>Watching</span><b style="color:var(--ink)">${p.brand} · size ${w.size}</b></div>
      <div style="display:flex;justify-content:space-between;margin-top:5px"><span>Until</span><b style="color:var(--ink)">day ${w.expiryDay}</b></div>
      <div style="display:flex;justify-content:space-between;margin-top:5px"><span>Messages</span><b style="color:var(--ink)">one, at most</b></div>
      <div style="display:flex;justify-content:space-between;margin-top:5px"><span>Reviews on file now</span><b style="color:var(--ink)">${w.snapshot.length}</b></div>
    </div>
    ${sizeOut ? `<p style="margin-top:12px;font-size:13px">Size ${w.size} is out of stock at the moment.
      We’ll keep watching, but we won’t message you while it can’t be bought.</p>` : ''}
    <p style="font-size:12.5px;margin-top:14px">Anything new lands in your wishlist whether or not the
       message reaches you. Missing the WhatsApp costs you nothing.</p>
    <div class="stack"><button class="btn btn-primary" data-go="s-collections">Go to my wishlist</button></div>
  </div>`;
}

/* ===========================================================================
   SCREEN 8 — Collections (reconstructed, not observed — context.md §7.2)
   =========================================================================== */
function renderCollections(){
  const save = currentSave();
  const p = PRODUCTS['rigo-polo'];
  const others = Object.keys(ui.savedOther);
  const w = state.watch;

  let supp = '';
  if (ui.suppression && w){
    supp = `<div class="suppress">
      <b>New size-${w.size} fit review added — no message sent</b>
      <p>We didn’t send the WhatsApp because ${ui.suppression}. The review is here, in your wishlist,
         which is where it would have taken you anyway.</p></div>`;
  }

  if (!save && !others.length && !state.world.removed) {
    return `${mtopSimple()}<div class="colhead"><h2>Wishlist</h2></div>
      <div class="emptywl">Nothing saved yet. Tap ♡ on an item to save it.</div>`;
  }

  let badge = '';
  if (w && !state.world.removed){
    if (state.world.purchased){
      badge = `<div class="wbadge ended">Bought · watch closed</div>`;
    } else if (w.qualifiedSinceFollow.length){
      badge = `<div class="wbadge trig"><span class="dot"></span>
        ${w.qualifiedSinceFollow.length} new fit ${w.qualifiedSinceFollow.length===1?'review':'reviews'} for size ${w.size}</div>`;
    } else if (w.state === 'active'){
      badge = `<div class="wbadge active">Watching size ${w.size} · ${daysLeft()} days left</div>`;
    } else if (w.state === 'expired'){
      badge = `<div class="wbadge ended">Watch ended · no new size-${w.size} reviews arrived</div>`;
    } else if (w.state === 'stopped'){
      badge = `<div class="wbadge ended">Updates stopped</div>`;
    }
  }

  const main = (state.world.removed || !save) ? '' : `<div class="card wcard" data-card="rigo-polo">
    ${art(p)}
    <div class="card-body">
      <button class="card-heart on" data-unsave="1" aria-label="Remove">♥</button>
      <div class="card-brand">${p.brand}</div>
      <div class="card-name">${p.name}</div>
      <div class="card-price"><span class="mrp">${rupee(p.mrp)}</span><span class="now">${rupee(p.price)}</span>
        <span class="off">${p.off}% OFF</span></div>
    </div>
    ${badge}
  </div>`;

  const rest = others.map(id => cardFor(PRODUCTS[id], false)).join('');
  const empty = (!main && !rest) ? '<div class="emptywl">Nothing saved.</div>' : '';

  return `${mtopSimple()}
    <div class="colhead"><h2>Wishlist</h2><p>All items${save && save.size ? ' · watching size ' + save.size : ''}</p></div>
    ${supp}
    <div class="grid">${main}${rest}</div>${empty}`;
}

/* ===========================================================================
   SCREEN 9 — the WhatsApp message. THEATRE. Nothing is sent.
   Product thumbnail only: no customer photograph goes into the message in the
   MVP — edgecases.md §7.2.
   =========================================================================== */
function renderWhatsApp(){
  const w = state.watch;
  const ev = state.evidence.find(e => e.id === state.pendingAlert.evidenceId);
  const p = PRODUCTS[w.productId];
  const what = ev.hasPhoto ? 'added a new photo and fit review' : 'added new fit feedback';

  return `<div class="wa">
    <div class="wa-sim">SIMULATED — this message was not sent, and no number was used</div>
    <div class="wa-head">
      <div class="wa-av">M</div>
      <div><b>Myntra</b><small>business account</small></div>
    </div>
    <div class="wa-body">
      <div class="wa-msg">
        <div class="wa-thumb art ${artClass(p.art)}">${tee(p.art)}</div>
        <h4>New fit evidence for your saved T-shirt</h4>
        <p>A verified buyer who purchased <b>size ${w.size}</b> ${what} on the ${p.brand} ${p.name}.</p>
        <span class="wa-time">11:42 ✓✓</span>
        <button class="wa-cta" data-open="1">See the new review</button>
        <button class="wa-cta" data-stop="whatsapp">Stop fit updates</button>
      </div>
      <p class="wa-foot">One message per watched item. No offer, no discount, no countdown —
        the only thing this message carries is the evidence you asked for.</p>
    </div>
  </div>`;
}

/* ===========================================================================
   SCREEN 10 — the destination.  The exact review, size preselected, and the
   reviews that disagree still on the page — edgecases.md §7.
   =========================================================================== */
function renderDestination(){
  const w = state.watch;
  const p = PRODUCTS[w.productId];
  const ev = state.evidence.find(e => e.id === state.pendingAlert.evidenceId);
  const rest = evidenceForSize(w.size).filter(e => e.id !== ev.id);
  const soldOut = p.stock[w.size] === false || state.world.sizeSoldOut;

  logEventOnce('fit_evidence_opened', {
    watch_id: w.watchId, evidence_id: ev.id, product_id: p.id, size: w.size,
    deep_link_success: true, day: state.day
  });

  return `${crumbs(p)}
    <div class="evhead"><h2>New · size ${w.size}</h2><span class="cnt">arrived day ${ev.createdDay}</span></div>
    <div class="evlist">${evCard(ev, true)}</div>
    ${soldOut ? `<div class="suppress"><b>Size ${w.size} is out of stock right now</b>
       <p>We’ve still shown you the review you came for. We’re not sending you to a different product.</p></div>` : ''}
    ${rest.length ? `<div class="evhead" style="padding-top:4px"><h2 style="font-size:15px">Everything else for size ${w.size}</h2></div>
      <div class="evlist">${rest.map(e => evCard(e, false)).join('')}</div>` + splitNote(w.size) : ''}
    <p class="disclaimer">Nothing here is hidden to make this update look worthwhile. If the reviews
      disagree, you see all of them.</p>
    <div class="sheet" style="padding-top:4px"><div class="stack">
      <button class="btn btn-primary" data-bag="1" ${soldOut?'disabled style="opacity:.45"':''}>Add to Bag</button>
      <button class="btn btn-ghost" data-go="s-collections">Keep it saved</button>
      <button class="btn btn-quiet" data-stop="destination">Stop fit updates for this item</button>
    </div></div>`;
}

/* SCREEN 11 — bought */
function renderBought(){
  const p = PRODUCTS['rigo-polo'];
  const save = currentSave();
  return `${mtopSimple()}<div class="sheet" style="padding-top:34px;text-align:center">
    <div style="font-size:40px">✓</div>
    <h2>Added to bag</h2>
    <p class="lead">${p.brand} ${p.name}, size ${save ? save.size : ''}.</p>
    <div class="consentbox" style="text-align:left">
      <div style="display:flex;justify-content:space-between"><span>Saved on</span><b style="color:var(--ink)">day ${save ? save.saveDay : 0}</b></div>
      <div style="display:flex;justify-content:space-between;margin-top:5px"><span>Bought on</span><b style="color:var(--ink)">day ${state.day}</b></div>
      <div style="display:flex;justify-content:space-between;margin-top:5px"><span>Inside 30 days?</span><b style="color:var(--green)">yes</b></div>
    </div>
    <p style="font-size:12.5px;margin-top:14px">This is the event the whole feature is judged on — and it counts
       at the level of the <b>person</b>, not the item. One purchase from anything this shopper saved,
       inside 30 days of saving it, is a success for the month however many other items sit unbought.</p>
    <div class="stack"><button class="btn btn-ghost" data-go="s-collections">Back to wishlist</button></div>
  </div>`;
}

/* ===========================================================================
   Sidecar — the watch's real state, so a reviewer can see the machinery
   =========================================================================== */
function renderSidecar(){
  const w = state.watch;
  const c = state.consentRecord;
  let rows;
  if (!w){
    rows = `<div class="kv"><span>Watch</span><b>none yet</b></div>
      <div class="kv"><span>Saved item</span><b>${currentSave() ? 'yes, size ' + (currentSave().size || '—') : 'no'}</b></div>
      <div class="kv"><span>Consent on file</span><b>${state.world.hasExistingConsent ? 'auditable' : 'none'}</b></div>`;
  } else {
    const supp = suppressionReason(w);
    rows = `<div class="kv"><span>State</span><b>${w.state}</b></div>
      <div class="kv"><span>Watching</span><b>size ${w.size}</b></div>
      <div class="kv"><span>Day</span><b>${state.day} of ${w.expiryDay}</b></div>
      <div class="kv"><span>Snapshot at Follow</span><b>${w.snapshot.length} reviews</b></div>
      <div class="kv"><span>Qualified since</span><b>${w.qualifiedSinceFollow.length}</b></div>
      <div class="kv"><span>Alerts sent</span><b>${w.alertsSent} of 1</b></div>
      <div class="kv"><span>Consent</span><b>${c && c.status === 'active' && !state.world.consentWithdrawn ? 'active' : 'not current'}</b></div>
      <div class="kv"><span>Would send now?</span><b class="${supp?'pill-no':'pill-ok'}">${supp ? 'no' : 'yes'}</b></div>
      ${supp ? `<div class="kv"><span>Blocked by</span><b style="font-weight:400;font-size:12px">${supp}</b></div>` : ''}`;
  }
  el('watchcard').innerHTML = `<h3>Watch state</h3>${rows}`;

  const note = ui.note || {
    title: 'Where to start',
    body: 'Tap the ♡ on the first card. It saves with no size — which is exactly what the real page does, because the heart sits above the size selector.'
  };
  el('notecard').innerHTML = `<h3>${note.title}</h3><p>${note.body}</p>`;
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
   Demo controls
   =========================================================================== */
const WORLD_BUTTONS = [
  { key:'hasExistingConsent', on:'Consent on file: yes', off:'Consent on file: none' },
  { key:'purchased',          on:'Purchased ✓',          off:'Mark purchased' },
  { key:'removed',            on:'Unsaved ✓',            off:'Remove from wishlist' },
  { key:'sizeSoldOut',        on:'Size M sold out ✓',    off:'Sell out size M' },
  { key:'consentWithdrawn',   on:'Consent withdrawn ✓',  off:'Withdraw consent' },
  { key:'blockedOnWhatsApp',  on:'Blocked Myntra ✓',     off:'Block on WhatsApp' },
  { key:'quietHours',         on:'Quiet hours ✓',        off:'Quiet hours' }
];

function renderDev(){
  el('daycount').textContent = `Day ${state.day} of 30`;

  el('dev-inject').innerHTML = INJECTABLE.map(i =>
    `<button data-inject="${i.key}" title="${i.expect}">${i.label}</button>`).join('');

  el('dev-world').innerHTML = WORLD_BUTTONS.map(b => {
    const on = state.world[b.key];
    return `<button data-world="${b.key}" class="${on?'armed':''}">${on ? b.on : b.off}</button>`;
  }).join('');
}

function handleResult(r, injected){
  if (injected){
    const check = (r.checked || []).find(c => c.ev.id === injected.id);
    if (check && !check.q.ok){
      /* Not in the brief's fifteen events. Added because the brief asks for a
         size-linkage accuracy metric, and you cannot compute a rejection rate
         without recording rejections. */
      logEvent('fit_evidence_rejected', {
        evidence_id: injected.id, purchased_size: injected.purchasedSize,
        watched_size: state.watch ? state.watch.size : '—',
        reason: check.q.reason, day: state.day
      });
      ui.note = { title: 'Blocked, and here is why',
        body: `<b style="color:#F2A93B">${check.q.reason}.</b><br><br>The review is on the product page. It just isn’t grounds to interrupt anybody.` };
    } else if (check && check.q.ok && r.outcome === 'sent'){
      ui.note = { title: 'Qualified · one message',
        body: 'Verified buyer of the watched size, new since the watch started, with real fit information. That is all nine conditions, so the one message this watch is allowed goes out.' };
    }
  }
  if (r.outcome === 'sent'){
    ui.suppression = null;
    show('s-whatsapp');
  } else if (r.outcome === 'suppressed'){
    ui.suppression = r.suppression;
    ui.note = { title: 'Qualified · suppressed',
      body: `The evidence passed every rule. The message did not go out because <b style="color:#F2A93B">${r.suppression}</b>.<br><br>Note what still happened: the wishlist updated. Missing the WhatsApp costs the shopper nothing.` };
    show('s-collections');
  } else {
    refresh();
  }
}

/* --- one delegated click handler for the whole prototype ------------------ */
document.addEventListener('click', e => {
  const t = e.target.closest('button, [data-card]');
  if (!t) return;
  const d = t.dataset;

  if (d.go) return show(d.go);

  if (d.heart !== undefined){
    e.stopPropagation();
    if (d.heart === 'rigo-polo'){
      if (currentSave()) return;
      saveItem('rigo-polo', null);
      ui.note = { title: 'Saved with no size',
        body: 'The listing grid has no size selector at all, so this save carries none. The brief needs one for every watch — so the next screen asks, neutrally.' };
      return show('s-sizeprompt');
    }
    ui.savedOther[d.heart] = !ui.savedOther[d.heart];
    if (!ui.savedOther[d.heart]) delete ui.savedOther[d.heart];
    logEvent('wishlist_item_saved', { product_id: d.heart, selected_size: '(none)', save_day: state.day });
    return refresh();
  }

  if (d.card){
    if (d.card === 'rigo-polo'){
      if (currentSave() && currentSave().size){ ui.evidenceCtx = 'wishlist'; return show('s-evidence'); }
      return show('s-pdp');
    }
    ui.note = { title: 'Only one product is wired up',
      body: 'The Rigo polo is the item with invented reviews behind it. The other four cards are here because they are what the real listing grid looks like.' };
    return renderSidecar();
  }

  if (d.pdpheart){
    if (currentSave()) return;
    saveItem('rigo-polo', ui.pdpSize);
    if (ui.pdpSize){
      ui.note = { title: 'Saved with a size',
        body: 'A size was already selected, so nothing extra is asked. This is the only friction-free path and it should feel like it.' };
      ui.evidenceCtx = 'pdp';
      return show('s-evidence');
    }
    ui.note = { title: 'Saved with no size',
      body: 'The ♡ sits above the size selector on the real page, so this is the common case, not an edge case.' };
    return show('s-sizeprompt');
  }

  if (d.size){ ui.pdpSize = d.size; return refresh(); }

  if (d.picksize){
    currentSave().size = d.picksize;
    ui.evidenceCtx = 'size_prompt';
    ui.note = { title: 'Evidence before anything else',
      body: 'Nothing is offered until the shopper has seen what already exists for their size. If that is enough, no watch gets sold to them.' };
    return show('s-evidence');
  }

  if (d.follow) return show('s-consent');

  if (d.change){
    ui.note = { title: 'Out of scope', body: 'Changing the number would run the full opt-in again. Not built — noted in edgecases.md §4.7.' };
    return renderSidecar();
  }

  if (d.consent){
    recordConsent(d.consent, 'accepted');
    createWatch('rigo-polo', currentSave().size, d.consent);
    ui.note = { title: 'Snapshot taken',
      body: `The ${state.watch.snapshot.length} reviews that exist right now are recorded. From here, "new" can only mean "not on that list" — which is what stops the feature re-announcing old reviews as news.` };
    return show('s-confirmed');
  }

  if (d.consentNo){
    recordConsent(state.world.hasExistingConsent ? 'reuse' : 'optin', 'declined');
    ui.note = { title: 'Declined · no watch created',
      body: 'WhatsApp is the only channel in this test. A watch with no way to deliver would be a promise the feature cannot keep, so none is created.' };
    return show('s-declined');
  }

  if (d.bag){
    state.world.purchased = true;
    const s = currentSave();
    logEvent('saved_item_add_to_bag', { product_id:'rigo-polo', size: s ? s.size : '—',
      watch_id_if_any: state.watch ? state.watch.watchId : '—', day: state.day });
    logEvent('saved_item_purchased', { product_id:'rigo-polo', size: s ? s.size : '—',
      save_day: s ? s.saveDay : 0, purchase_day: state.day, within_30_days: true });
    if (state.watch) logEvent('fit_watch_stopped', { watch_id: state.watch.watchId, reason: 'item purchased', day: state.day });
    ui.note = { title: 'The watch ends here',
      body: 'Purchase closes the watch. Post a new size-M review now: it still <i>qualifies</i>, and is still added to the wishlist — but the message is suppressed, and the log names the reason.' };
    return show('s-bought');
  }

  if (d.buy){ return show('s-pdp'); }

  if (d.unsave){
    state.world.removed = true;
    if (state.watch) logEvent('fit_watch_stopped', { watch_id: state.watch.watchId, reason: 'item removed from wishlist', day: state.day });
    ui.note = { title: 'Removed', body: 'Removing the item ends the watch. No further message can be sent for it.' };
    return refresh();
  }

  if (d.open){
    logEvent('fit_alert_clicked', { notification_id:'n-' + state.pendingAlert.evidenceId,
      watch_id: state.watch.watchId, evidence_id: state.pendingAlert.evidenceId, day: state.day });
    ui.note = { title: 'The exact review, not the top of the page',
      body: 'Size is already selected and the new review is highlighted. The feature gets one interruption — landing the shopper at the top of the product page would waste it.' };
    return show('s-destination');
  }

  if (d.stop){
    stopWatch(d.stop === 'whatsapp' ? 'stopped from the WhatsApp message' : 'stopped on the product page');
    ui.note = { title: 'Stopped',
      body: 'Recorded as a stop for <b>this watch</b>. Whether the shopper meant "not this shirt", "no fit updates at all" or "never message me" are three different things, and collapsing them loses the difference.' };
    return show('s-collections');
  }

  if (d.adv !== undefined){
    const before = state.watch && state.watch.state;
    const r = advanceDays(+d.adv);
    if (state.watch && before === 'active' && state.watch.state === 'expired'){
      ui.note = { title: '30 days, nothing arrived',
        body: 'No qualifying size-M review appeared, so the shopper was never contacted. That is the feature working — most watches will end this way, and the brief says to audit how many before choosing categories.' };
    }
    return handleResult(r);
  }

  if (d.inject){
    const { ev, result } = injectEvidence(d.inject);
    return handleResult(result, ev);
  }

  if (d.world){
    const k = d.world;
    state.world[k] = !state.world[k];
    if (k === 'sizeSoldOut') PRODUCTS['rigo-polo'].stock.M = !state.world.sizeSoldOut;
    if (k === 'consentWithdrawn' && state.consentRecord)
      state.consentRecord.status = state.world[k] ? 'withdrawn' : 'active';
    const labels = {
      hasExistingConsent: 'Which consent screen appears is now switched. With a record on file the shopper gets a lightweight confirm; without one, a full one-tap opt-in.',
      purchased: 'The item is bought. Every future qualifying review is now suppressed — and the wishlist still updates.',
      removed: 'The item is gone from the wishlist. Nothing can be sent for it.',
      sizeSoldOut: 'Size M cannot be bought. A fit update about something unbuyable is an annoyance, so it is suppressed.',
      consentWithdrawn: 'Consent is no longer current. The watch keeps running and the wishlist keeps updating — only the outside interruption stops.',
      blockedOnWhatsApp: 'A block is a channel-level trust event, not a per-item one. It stops everything.',
      quietHours: 'Global contact rules apply to this feature too. Fit Watch does not get to bypass them.'
    };
    ui.note = { title: state.world[k] ? 'Condition on' : 'Condition off', body: labels[k] };
    return refresh();
  }
});

/* --- chrome buttons ------------------------------------------------------- */
el('btn-log').onclick = () => { el('logpanel').hidden = !el('logpanel').hidden; renderLog(); };
el('btn-log-close').onclick = () => el('logpanel').hidden = true;
el('btn-help').onclick = () => el('helpmodal').hidden = false;
el('btn-help-close').onclick = () => el('helpmodal').hidden = true;
el('btn-rich').onclick = () => {
  seedRichEvidence();
  ui.note = { title: 'Four good size-M reviews seeded',
    body: 'Now save the item and look at the evidence module: it shows the reviews, shows that they disagree, and offers <b>no watch at all</b>. The question is already answered — selling a 30-day subscription to a solved problem would be the wrong move.' };
  refresh();
};
el('btn-reset').onclick = () => {
  resetState(); _once.clear(); ui.pdpSize = null; ui.note = null;
  ui.suppression = null; ui.savedOther = {};
  show('s-listing'); renderLog();
};

/* --- boot ----------------------------------------------------------------- */
resetState();
show('s-listing');
renderLog();
