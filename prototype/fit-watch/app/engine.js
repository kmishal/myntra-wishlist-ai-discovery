/* ============================================================================
   engine.js — the part that has to be honest.

   Everything in this file is real logic, genuinely computed:
     · the evidence snapshot, so "new" means new
     · the size-match rule, so a size-L review cannot trigger a size-M watch
     · the seven qualification checks
     · the eight suppression checks
     · the watch state machine and the 30-day expiry

   Mocked (a field, not a system): verified-purchase status, moderation state.
   Theatre: WhatsApp delivery. Nothing leaves the browser.
   ========================================================================== */

const WATCH_DAYS = 30;

const state = {
  day: 0,
  saves: [],            // { productId, size, saveDay }
  watch: null,          // one watch at a time in the prototype
  evidence: [],         // everything currently visible to the system
  consentRecord: null,  // written when the shopper opts in or confirms
  world: {
    hasExistingConsent: true,
    purchased: false,
    removed: false,
    sizeSoldOut: false,
    consentWithdrawn: false,
    blockedOnWhatsApp: false,
    quietHours: false
  },
  pendingAlert: null,   // the alert waiting to be opened
  events: []
};

function resetState() {
  state.day = 0;
  state.saves = [];
  state.watch = null;
  state.evidence = BASE_EVIDENCE.map(e => ({ ...e }));
  state.consentRecord = null;
  state.world = {
    hasExistingConsent: state.world.hasExistingConsent,
    purchased: false, removed: false, sizeSoldOut: false,
    consentWithdrawn: false, blockedOnWhatsApp: false, quietHours: false
  };
  state.pendingAlert = null;
  state.events = [];
  PRODUCTS['rigo-polo'].stock = { S: true, M: true, L: true, XL: false };
}

/* --- events ---------------------------------------------------------------
   The brief lists fifteen. These are the ones a prototype can honestly emit. */
function logEvent(name, props) {
  state.events.unshift({ name, props: props || {}, day: state.day, at: Date.now() });
  if (typeof renderLog === 'function') renderLog();
}

/* --- saving --------------------------------------------------------------- */
function saveItem(productId, size) {
  state.saves = state.saves.filter(s => s.productId !== productId);
  state.world.removed = false;
  const save = { productId, size: size || null, saveDay: state.day };
  state.saves.push(save);
  logEvent('wishlist_item_saved', {
    product_id: productId, selected_size: size || '(none)', save_day: state.day
  });
  return save;
}

function removeSavedItem(productId, reason) {
  const wasSaved = state.saves.some(s => s.productId === productId);
  state.saves = state.saves.filter(s => s.productId !== productId);
  state.world.removed = true;

  if (state.watch && state.watch.productId === productId) {
    state.watch.state = 'stopped';
    logEvent('fit_watch_stopped', {
      watch_id: state.watch.watchId,
      reason: reason || 'item removed from wishlist',
      day: state.day
    });
    state.watch = null;
    state.pendingAlert = null;
  }
  return wasSaved;
}

function currentSave() {
  return state.saves.find(s => s.productId === 'rigo-polo') || null;
}

/* --- the evidence a given size actually has --------------------------------
   A rating-only review is not fit evidence. Neither is a review for another
   size. Neither, for this purpose, is unmoderated content. */
function evidenceForSize(size) {
  return state.evidence.filter(e =>
    e.purchasedSize === size &&
    e.verifiedPurchase &&
    !e.merchantSeeded &&
    e.moderationState === 'approved' &&
    hasFitInformation(e)
  );
}

function hasFitInformation(e) {
  if (e.ratingOnly) return false;
  if (e.fitOutcome) return true;
  if (e.hasPhoto) return true;
  return !!(e.text && e.text.trim().length > 25);
}

/* Three states, and which one we are in decides whether Follow is offered
   at all — edgecases.md §3. */
function evidenceState(size) {
  const n = evidenceForSize(size).length;
  if (n >= 3) return 'sufficient';
  if (n >= 1) return 'thin';
  return 'none';
}

/* Disagreement is shown, never averaged away — edgecases.md §3.4. */
function fitBreakdown(size) {
  const out = {};
  evidenceForSize(size).forEach(e => {
    const k = e.fitOutcome || 'no fit outcome given';
    out[k] = (out[k] || 0) + 1;
  });
  return out;
}

/* --- creating the watch ----------------------------------------------------
   The snapshot is three lines and does most of the ethical work: after this
   moment, "new" can only mean "not on this list". */
function createWatch(productId, size, consentPath) {
  const snapshot = state.evidence.map(e => e.id);
  state.watch = {
    watchId: 'w-' + Date.now().toString().slice(-6),
    productId, size,
    saveDay: (currentSave() || {}).saveDay ?? state.day,
    followDay: state.day,
    expiryDay: state.day + WATCH_DAYS,
    state: 'active',
    alertsSent: 0,
    snapshot,
    qualifiedSinceFollow: []
  };
  logEvent('fit_watch_started', {
    watch_id: state.watch.watchId, product_id: productId, size,
    consent_path: consentPath, follow_day: state.day, expiry_day: state.watch.expiryDay,
    evidence_in_snapshot: snapshot.length
  });
  return state.watch;
}

function recordConsent(path, decision) {
  if (decision === 'accepted') {
    state.consentRecord = {
      channel: 'whatsapp',
      purposeScope: 'fit updates for a watched product and size',
      destinationMasked: SHOPPER.maskedNumber,
      status: 'active',
      consentDay: state.day,
      source: path === 'reuse' ? 'reused — preference centre, 11 Apr 2026' : 'one-tap opt-in at Follow',
      copyVersion: path === 'reuse' ? SHOPPER.existingConsent.copyVersion : 'fitwatch-optin-v1'
    };
  }
  logEvent('whatsapp_consent_decision', {
    decision, source: path, copy_version: state.consentRecord?.copyVersion || '—',
    destination_hash: 'sha256(•••• 4242)'
  });
}

/* --- does this evidence qualify? ------------------------------------------
   Returns a reason either way. A rule you cannot watch fail is a rule nobody
   believes in, so the reason is displayed, not swallowed.

   Note the division of labour: qualification asks only about the EVIDENCE.
   Whether the watch is still alive, and whether the world has changed under
   it, is suppression's job — which is why marking the item purchased still
   lets a review qualify and then get suppressed with a named reason. */
function qualifies(ev, watch) {
  if (!watch) return { ok: false, reason: 'there is no watch' };

  if (ev.merchantSeeded || !ev.verifiedPurchase)
    return { ok: false, reason: 'not customer evidence from a verified purchase' };

  if (ev.purchasedSize !== watch.size)
    return { ok: false, reason: `size mismatch — this review is for size ${ev.purchasedSize}, the watch is on size ${watch.size}` };

  const already = watch.snapshot.includes(ev.id) || (ev.reindexOf && watch.snapshot.includes(ev.reindexOf));
  if (already)
    return { ok: false, reason: 'not new — this review already existed when the watch started' };

  if (ev.moderationState !== 'approved')
    return { ok: false, reason: 'still awaiting moderation' };

  if (!hasFitInformation(ev))
    return { ok: false, reason: 'no fit information — a rating on its own cannot help a size decision' };

  const dupe = state.evidence.some(o =>
    o.id !== ev.id && o.purchasedSize === ev.purchasedSize && o.text && ev.text &&
    o.text.trim().toLowerCase() === ev.text.trim().toLowerCase());
  if (dupe) return { ok: false, reason: 'duplicate of a review already on the product' };

  return { ok: true, reason: 'verified buyer of size ' + ev.purchasedSize + ', new since the watch started, with fit information' };
}

/* --- should we still send? -------------------------------------------------
   Checked at send time, not at qualify time. In every case below the wishlist
   still updates; only the outside interruption is cancelled. */
function suppressionReason(watch) {
  const w = state.world;
  if (w.purchased)            return 'the item was already purchased';
  if (w.removed)              return 'the item was removed from the wishlist';
  if (watch.state === 'expired') return 'the watch expired';
  if (watch.state === 'stopped') return 'the shopper stopped this watch';
  if (w.sizeSoldOut || PRODUCTS[watch.productId].stock[watch.size] === false)
                              return `size ${watch.size} is not currently available`;
  if (w.consentWithdrawn || !state.consentRecord || state.consentRecord.status !== 'active')
                              return 'WhatsApp consent is not current';
  if (w.blockedOnWhatsApp)    return 'this account blocked or reported Myntra on WhatsApp';
  if (w.quietHours)           return 'quiet hours — global contact rules apply to this feature too';
  if (watch.alertsSent >= 1)  return 'the one-message cap for this watch is already spent';
  return null;
}

/* --- the trigger pass ------------------------------------------------------
   Run after any injection and after any advance of the clock. */
function runTriggers() {
  const w = state.watch;
  if (!w) return { outcome: 'no-watch' };

  const fresh = state.evidence.filter(e => !w.snapshot.includes(e.id) && !w.qualifiedSinceFollow.includes(e.id));
  let result = { outcome: 'nothing', checked: [] };

  for (const ev of fresh) {
    const q = qualifies(ev, w);
    result.checked.push({ ev, q });
    if (!q.ok) continue;

    w.qualifiedSinceFollow.push(ev.id);
    logEvent('fit_evidence_qualified', {
      evidence_id: ev.id, product_id: w.productId, purchased_size: ev.purchasedSize,
      content_type: ev.hasPhoto ? 'photo + text' : 'text', day: state.day
    });

    const supp = suppressionReason(w);
    if (supp) {
      logEvent('fit_alert_suppressed', {
        watch_id: w.watchId, evidence_id: ev.id, suppression_reason: supp, day: state.day
      });
      result.outcome = 'suppressed';
      result.suppression = supp;
      result.evidence = ev;
    } else {
      w.alertsSent += 1;
      w.state = 'triggered';
      state.pendingAlert = { evidenceId: ev.id, sentDay: state.day };
      logEvent('fit_alert_sent', {
        notification_id: 'n-' + ev.id, watch_id: w.watchId, evidence_id: ev.id,
        template_id: 'fit_update_v1', category: 'marketing', send_day: state.day
      });
      result.outcome = 'sent';
      result.evidence = ev;
    }
  }
  return result;
}

/* --- the clock ------------------------------------------------------------- */
function advanceDays(n) {
  state.day += n;
  const w = state.watch;
  if (w && w.state !== 'stopped' && state.day >= w.expiryDay) {
    if (w.state !== 'expired') {
      w.state = 'expired';
      logEvent('fit_watch_stopped', { watch_id: w.watchId, reason: 'expired after 30 days', day: state.day });
    }
  }
  return runTriggers();
}

function injectEvidence(key) {
  const spec = INJECTABLE.find(i => i.key === key);
  const ev = spec.make();
  ev.createdDay = state.day;
  state.evidence.push(ev);
  return { ev, result: runTriggers() };
}

/* The review that arrives during a watch, matched to the size being watched. */
function newReviewFor(size) {
  return Object.assign({
    id: 'ev-new-' + size, purchasedSize: size, verifiedPurchase: true,
    moderationState: 'approved', createdDay: state.day
  }, NEW_REVIEW[size]);
}

/* Used by the main flow and compact reviewer panel: jump to the day the new
   review lands, add it, and run the rules over it. */
function jumpToNewEvidence(days) {
  state.day += days;
  const size = state.watch.size;
  if (!state.evidence.find(e => e.id === 'ev-new-' + size)) {
    state.evidence.push(newReviewFor(size));
  }
  return runTriggers();
}

function stopWatch(reason) {
  if (!state.watch) return;
  state.watch.state = 'stopped';
  logEvent('fit_watch_stopped', { watch_id: state.watch.watchId, reason, day: state.day });
}

function daysLeft() {
  if (!state.watch) return 0;
  return Math.max(0, state.watch.expiryDay - state.day);
}

/* Everything qualified since Follow lands in the wishlist whether or not a
   message went out. This is the "one source of truth" principle: miss the
   WhatsApp, lose nothing. */
function wishlistUpdates() {
  if (!state.watch) return [];
  return state.watch.qualifiedSinceFollow
    .map(id => state.evidence.find(e => e.id === id))
    .filter(Boolean);
}
