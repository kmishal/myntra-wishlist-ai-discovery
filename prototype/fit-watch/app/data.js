/* ============================================================================
   data.js — every number, name and review below is INVENTED for the prototype,
   except the four product cards and the Rigo product detail, which are
   transcribed from two Myntra mobile screenshots taken 5 Sep 2026.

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
    stock: { S: true, M: true, L: true, XL: false },
    eligible: true            // has reliable size taxonomy + size-linked reviews
  },
  'beetel-polo': {
    id: 'beetel-polo', brand: 'THE BEETEL HOUSE', name: 'MENS TSHIRT',
    mrp: 2245, price: 381, off: 83, offerPrice: 342, fwd: true,
    art: 'tee-black', sizes: ['S','M','L','XL'], stock: {S:true,M:true,L:true,XL:true},
    eligible: true
  },
  'pronk-oversized': {
    id: 'pronk-oversized', brand: 'PRONK', name: 'Men Printed Oversized T-shirt',
    mrp: 1499, price: 570, off: 62, offerPrice: 513, fwd: true,
    rating: 4.4, ratingCount: '7.4k',
    art: 'tee-print', sizes: ['S','M','L','XL'], stock: {S:true,M:true,L:true,XL:true},
    eligible: true
  },
  'cahoot-polo': {
    id: 'cahoot-polo', brand: 'CAHOOT', name: 'Men Self Design Cotton T-shi...',
    mrp: 1699, price: 594, off: 65, rating: 4.4, ratingCount: '29.1k', ad: true,
    art: 'tee-white', sizes: ['S','M','L','XL'], stock: {S:true,M:true,L:true,XL:true},
    eligible: true
  },
  'bullmer-oversized': {
    id: 'bullmer-oversized', brand: 'BULLMER', name: 'Oversized Cotton T-shirt',
    mrp: 1499, price: 283, off: 81, rating: 3.9, ratingCount: '39.4k', bestseller: true,
    art: 'tee-graphic', sizes: ['S','M','L','XL'], stock: {S:true,M:true,L:true,XL:true},
    eligible: true
  }
};

const GRID_ORDER = ['beetel-polo', 'pronk-oversized', 'cahoot-polo', 'bullmer-oversized'];

/* The one shopper. No demographic attributes are stored, by design —
   see edgecases.md §2.1: nothing about a body is ever inferred or held. */
const SHOPPER = {
  maskedNumber: '•••• 4242',
  /* Flipped by the demo strip to show both consent paths. */
  existingConsent: {
    channel: 'whatsapp',
    purposeScope: 'marketing · product recommendations & wishlist updates',
    status: 'active',
    consentTs: '2026-04-11T09:22:00+05:30',
    source: 'checkout preference centre',
    copyVersion: 'wa-mkt-v3'
  }
};

/* --- Evidence that exists BEFORE the shopper ever arrives -------------------
   For size M there is only a rating-only review, which carries no fit
   information. So the size-M shopper sees the "no fit evidence yet" state —
   which is what makes the Follow offer honest rather than decorative. */
const BASE_EVIDENCE = [
  { id: 'ev-101', purchasedSize: 'L', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'as expected', hasPhoto: false, createdDay: -5, author: 'Verified buyer',
    text: 'Bought L, fits as expected. Collar sits well, sleeves a touch long on me.' },

  { id: 'ev-102', purchasedSize: 'M', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: null, hasPhoto: false, createdDay: -10, author: 'Verified buyer',
    ratingOnly: true, text: '' },

  { id: 'ev-103', purchasedSize: 'S', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'tighter than expected', hasPhoto: false, createdDay: -3, author: 'Verified buyer',
    text: 'Ordered S, came up tighter than expected across the chest. Would size up.' }
];

/* --- Things the demo strip can inject --------------------------------------
   Four of the seven are designed to FAIL. The failures are the proof that the
   rules exist — see edgecases.md §5.2. */
const INJECTABLE = [
  { key: 'good-photo', label: 'Size M review + photo', expect: 'qualifies',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: 'M', verifiedPurchase: true,
      moderationState: 'approved', fitOutcome: 'as expected', hasPhoto: true,
      author: 'Verified buyer', usualSize: 'M',
      text: 'I usually take M and this is true to size. Shoulders sit right, length is fine on 5’10".' }) },

  { key: 'good-text', label: 'Size M review, text only', expect: 'qualifies',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: 'M', verifiedPurchase: true,
      moderationState: 'approved', fitOutcome: 'looser than expected', hasPhoto: false,
      author: 'Verified buyer',
      text: 'M is roomier than I expected — boxy through the body. Fine if you like it relaxed.' }) },

  { key: 'wrong-size', label: 'Size L review', expect: 'blocked · size mismatch',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: 'L', verifiedPurchase: true,
      moderationState: 'approved', fitOutcome: 'as expected', hasPhoto: true,
      author: 'Verified buyer', text: 'L fits me perfectly, great fabric for the price.' }) },

  { key: 'rating-only', label: 'Rating-only, size M', expect: 'blocked · no fit information',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: 'M', verifiedPurchase: true,
      moderationState: 'approved', fitOutcome: null, hasPhoto: false, ratingOnly: true,
      author: 'Verified buyer', text: '' }) },

  { key: 'unmoderated', label: 'Size M, awaiting moderation', expect: 'blocked · not approved yet',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: 'M', verifiedPurchase: true,
      moderationState: 'pending', fitOutcome: 'as expected', hasPhoto: false,
      author: 'Verified buyer', text: 'True to size, happy with it.' }) },

  { key: 'merchant', label: 'Merchant lifestyle image', expect: 'blocked · not customer evidence',
    make: () => ({ id: 'ev-' + nextId(), purchasedSize: 'M', verifiedPurchase: false,
      merchantSeeded: true, moderationState: 'approved', fitOutcome: null, hasPhoto: true,
      author: 'Seller', text: 'Premium cotton polo, perfect fit for every occasion.' }) },

  { key: 'reindexed', label: 'Old review, re-indexed today', expect: 'blocked · not new',
    make: () => ({ id: 'ev-102-reindexed', reindexOf: 'ev-102', purchasedSize: 'M',
      verifiedPurchase: true, moderationState: 'approved', fitOutcome: 'as expected',
      hasPhoto: false, author: 'Verified buyer',
      text: 'Good fit, ordered M.' }) }
];

/* Four good size-M reviews, seeded on demand, to reach the state where the
   evidence is already sufficient and NO watch is offered — edgecases.md §3.1. */
const RICH_SEED = [
  { id: 'ev-201', purchasedSize: 'M', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'as expected', hasPhoto: true, createdDay: -8, author: 'Verified buyer',
    text: 'Usual M, true to size. Nothing surprising.' },
  { id: 'ev-202', purchasedSize: 'M', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'as expected', hasPhoto: false, createdDay: -6, author: 'Verified buyer',
    text: 'M fits as expected, sleeve length good.' },
  { id: 'ev-203', purchasedSize: 'M', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'tighter than expected', hasPhoto: false, createdDay: -4, author: 'Verified buyer',
    text: 'Slightly tight on the arms for me in M. Everything else fine.' },
  { id: 'ev-204', purchasedSize: 'M', verifiedPurchase: true, moderationState: 'approved',
    fitOutcome: 'as expected', hasPhoto: true, createdDay: -2, author: 'Verified buyer',
    text: 'Wearing M here, 5’8" and it sits well.' }
];

let _idc = 300;
function nextId() { return ++_idc; }
