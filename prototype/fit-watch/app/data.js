/* ============================================================================
   data.js — every review, name and rating below is INVENTED for the prototype.
   The product itself (Rigo Polo Collar Cotton T-shirt, ₹454 from MRP ₹1,299,
   65% off, 3.6★ from 932 ratings) is transcribed from a Myntra mobile
   screenshot taken 5 Sep 2026.

   Nothing here talks to Myntra, to WhatsApp, or to any network.
   ========================================================================== */

const PRODUCTS = {
  'rigo-polo': {
    id: 'rigo-polo',
    brand: 'Rigo',
    name: 'Polo Collar Cotton T-shirt',
    mrp: 1299,
    price: 454,
    off: 65,
    rating: 3.6,
    ratingCount: '932',
    bestPrice: true,
    art: 'tee-black',
    sizes: ['S', 'M', 'L', 'XL'],
    stock: { S: true, M: true, L: true, XL: true },
    eligible: true
  }
};

/* No demographic attribute is stored about the shopper, by design —
   edgecases.md §2.1: nothing about a body is ever inferred or held. */
const SHOPPER = {
  maskedNumber: '•••• 4242',
  existingConsent: {
    channel: 'whatsapp',
    purposeScope: 'marketing · product recommendations & wishlist updates',
    status: 'active',
    consentTs: '2026-04-11T09:22:00+05:30',
    source: 'checkout preference centre',
    copyVersion: 'wa-mkt-v3'
  }
};

/* --- Evidence that already exists, before the shopper arrives --------------
   Each size deliberately tells a different story, because the interesting
   question is what the module does when the evidence is thin, contradictory,
   sufficient, or absent — not what it does in the one happy case.

     S   one review, and it is a warning         → thin
     M   two reviews that contradict each other  → thin
     L   four reviews, consistent enough         → sufficient
     XL  nobody has reviewed it                  → empty

   Follow remains available in every state; the evidence changes the context,
   not whether the shopper can ask for future updates.
*/
const BASE_EVIDENCE = [
  { id: 'ev-s1', purchasedSize: 'S', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'tighter than expected', hasPhoto: false, createdDay: -12, usualSize: 'S',
    text: 'Ordered my usual S and it pulls across the chest. Fabric is good, but I would size up.' },

  { id: 'ev-m1', purchasedSize: 'M', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'as expected', hasPhoto: true, createdDay: -9, usualSize: 'M',
    text: 'True to size for me. Collar holds its shape after a wash and the sleeves end mid-bicep.' },

  { id: 'ev-m2', purchasedSize: 'M', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'looser than expected', hasPhoto: false, createdDay: -4, usualSize: 'L',
    text: 'I normally wear L and took M on a friend’s advice. Roomier through the body than I expected.' },

  { id: 'ev-l1', purchasedSize: 'L', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'as expected', hasPhoto: true, createdDay: -20, usualSize: 'L',
    text: 'Bought L at 6ft. Sits right on the shoulders and does not ride up when I move.' },

  { id: 'ev-l2', purchasedSize: 'L', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'as expected', hasPhoto: false, createdDay: -15, usualSize: 'L',
    text: 'L is spot on. Length is good if you wear it untucked.' },

  { id: 'ev-l3', purchasedSize: 'L', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'looser than expected', hasPhoto: true, createdDay: -11, usualSize: 'M',
    text: 'Slightly boxy on me in L — I usually take M. Not a problem, just not a slim cut.' },

  { id: 'ev-l4', purchasedSize: 'L', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'as expected', hasPhoto: false, createdDay: -6, usualSize: 'L',
    text: 'Second one I have bought in L. Consistent between the two, which is the main thing.' },

  /* Carries a star rating and nothing else. Counts as no fit evidence at all,
     which is why size M reads as two reviews and not three. */
  { id: 'ev-r1', purchasedSize: 'M', verifiedPurchase: true, moderationState: 'approved',
    ratingOnly: true, fitOutcome: null, hasPhoto: false, createdDay: -2, text: '' }
];

/* --- The review that arrives during the watch ------------------------------
   One per size, so whichever size is being watched gets an update that
   actually speaks to it. */
const NEW_REVIEW = {
  S:  { fitOutcome: 'as expected', hasPhoto: true, usualSize: 'XS',
        text: 'I take XS normally and S fits me well — not tight anywhere. Photo is me at 5’4".' },
  M:  { fitOutcome: 'as expected', hasPhoto: true, usualSize: 'M',
        text: 'Wearing M here at 5’10". Shoulders sit right and the length is fine untucked.' },
  L:  { fitOutcome: 'as expected', hasPhoto: false, usualSize: 'L',
        text: 'L runs true. No complaints after a few washes.' },
  XL: { fitOutcome: 'tighter than expected', hasPhoto: true, usualSize: 'XL',
        text: 'First one to review XL — a touch snug across the back on me. Photo attached.' }
};

/* --- Deeper test machinery hidden from the reviewer-facing panel -----------
   Four of the six are designed to FAIL. The failures are the proof that the
   rules exist — edgecases.md §5.2. */
const INJECTABLE = [
  { key: 'good-photo', label: 'Matching size, + photo', expect: 'qualifies',
    make: () => Object.assign({}, newReviewFor(watchedSize()), { id: 'ev-' + nextId() }) },

  { key: 'wrong-size', label: 'Wrong size', expect: 'blocked · size mismatch',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: otherSize(), verifiedPurchase: true,
      moderationState: 'approved', fitOutcome: 'as expected', hasPhoto: true,
      text: 'Fits me perfectly, great fabric for the price.' }) },

  { key: 'rating-only', label: 'Rating only', expect: 'blocked · no fit information',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: watchedSize(), verifiedPurchase: true,
      moderationState: 'approved', fitOutcome: null, hasPhoto: false, ratingOnly: true, text: '' }) },

  { key: 'unmoderated', label: 'Awaiting moderation', expect: 'blocked · not approved yet',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: watchedSize(), verifiedPurchase: true,
      moderationState: 'pending', fitOutcome: 'as expected', hasPhoto: false,
      text: 'True to size, happy with it.' }) },

  { key: 'merchant', label: 'Merchant image', expect: 'blocked · not customer evidence',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: watchedSize(), verifiedPurchase: false,
      merchantSeeded: true, moderationState: 'approved', fitOutcome: null, hasPhoto: true,
      text: 'Premium cotton polo for every occasion.' }) },

  { key: 'reindexed', label: 'Old review, re-indexed', expect: 'blocked · not new',
    make: () => {
      const first = state.evidence.find(e => e.purchasedSize === watchedSize() && !e.ratingOnly);
      return { id: 'ev-reindex-' + nextId(), reindexOf: first ? first.id : 'ev-m1',
        purchasedSize: watchedSize(), verifiedPurchase: true, moderationState: 'approved',
        fitOutcome: 'as expected', hasPhoto: false, text: first ? first.text : 'Good fit.' };
    } }
];

let _idc = 300;
function nextId() { return ++_idc; }
function watchedSize() { return state.watch ? state.watch.size : 'M'; }
function otherSize() { return watchedSize() === 'L' ? 'M' : 'L'; }
