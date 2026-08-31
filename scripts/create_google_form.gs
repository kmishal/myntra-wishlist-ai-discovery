/**
 * Builds the Part 3 form from research/survey/form-spec.md.
 *
 * HOW TO RUN (about 2 minutes, no technical knowledge needed):
 *   1. Go to script.google.com and click "New project".
 *   2. Delete whatever is in the editor. Paste this whole file in.
 *   3. Click Save (the disk icon), then Run.
 *   4. Google will ask for permission the first time. Click through:
 *      Review permissions -> your account -> Advanced -> "Go to Untitled project
 *      (unsafe)" -> Allow. It says "unsafe" for every script that isn't published
 *      to the Google store; it is your own script running in your own account.
 *   5. Open View -> Logs (or the "Execution log" panel). It prints two links:
 *      the edit link (yours) and the share link (the one you send people).
 *
 * Running it twice creates a SECOND form. It never edits an existing one.
 *
 * TWO THINGS THIS SCRIPT CANNOT DO — both need 30 seconds by hand afterwards.
 * They are listed again in the log when the script finishes.
 */

function createPart3Form() {

  var form = FormApp.create('Clothes you saved but never bought');

  form.setDescription(
    'A few questions about shopping for clothes online. Takes about 4 minutes.\n\n' +
    'There are no right or wrong answers and nothing here is a test — I just want to ' +
    'know what you actually did, not what you think you should have done.\n\n' +
    'I’m not asking for your name. I might quote a line or two somewhere, without ' +
    'saying who said it.'
  );

  form.setCollectEmail(false);
  form.setLimitOneResponsePerUser(false);
  form.setProgressBar(true);
  form.setAllowResponseEdits(false);
  form.setShowLinkToRespondAgain(false);
  form.setConfirmationMessage('That’s it — thank you, genuinely. This helps a lot.');

  // ---------------------------------------------------------------
  // Q1 sits alone on the first page, with the intro.
  // It has to be alone: Google applies only the LAST branching rule
  // in a section, so Q1 and Q3 cannot share one.
  // ---------------------------------------------------------------
  var q1 = form.addMultipleChoiceItem()
    .setTitle('In the last 6 months, have you bought any clothes, shoes or accessories from an app or website?')
    .setRequired(true);

  // ---------------------------------------------------------------
  // Sections. All page breaks are created first so that the
  // branching questions further down have something to point at.
  // ---------------------------------------------------------------
  var secShopping = form.addPageBreakItem()
    .setTitle('About your online shopping');

  var q2 = form.addCheckboxItem()
    .setTitle('Which ones do you use? Tick all that apply.')
    .setChoiceValues([
      'Myntra', 'Ajio', 'Amazon', 'Flipkart', 'Nykaa Fashion', 'Meesho',
      'The brand’s own app or website', 'Something else'
    ])
    .setRequired(true);

  var q3 = form.addMultipleChoiceItem()
    .setTitle('Do you ever save things to your wishlist or cart and then not buy them?')
    .setRequired(true);

  // --- Section 3: the open box. The only unprompted evidence in the form. ---
  var secItem = form.addPageBreakItem()
    .setTitle('One thing you didn’t buy')
    .setHelpText(
      'Think of one particular thing you saved and didn’t buy — not shopping in ' +
      'general. One real example helps me far more than a general answer.'
    );

  form.addTextItem()
    .setTitle('What was it?')
    .setHelpText('e.g. a black kurta, running shoes, a denim jacket')
    .setRequired(true);

  var q5 = form.addParagraphTextItem()
    .setTitle('So — why didn’t you buy it?')
    .setHelpText('Tell me like you’d tell a friend.')
    .setRequired(true);

  // 40-character floor: long enough to stop one-word answers like "price",
  // short enough not to annoy. Falls back to a pattern if the length rule
  // is unavailable in this account's Apps Script version.
  try {
    q5.setValidation(
      FormApp.createParagraphTextValidation()
        .requireTextLengthGreaterThanOrEqualTo(40)
        .build()
    );
  } catch (e) {
    q5.setValidation(
      FormApp.createParagraphTextValidation()
        .requireTextMatchesPattern('[\\s\\S]{40,}')
        .build()
    );
  }

  form.addParagraphTextItem()
    .setTitle('What would have made you actually buy it?')
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Did you end up buying something similar somewhere else?')
    .setChoiceValues([
      'Yes, from a different app or website',
      'Yes, from an actual shop',
      'No, I didn’t buy anything like it',
      'I bought that same thing later'
    ])
    .setRequired(true);

  // --- Section 4: behaviour. Deliberately AFTER the open box. ---
  var secUsual = form.addPageBreakItem()
    .setTitle('What you usually do');

  form.addMultipleChoiceItem()
    .setTitle('When you save something and don’t buy it straight away, what usually happens?')
    .setChoiceValues([
      'I wait for it to go on sale',
      'I go looking for reviews, photos, or what other people said',
      'I try to see it in a shop first',
      'I’ve had a bad experience before, so I take my time',
      'I just stop wanting it',
      'None of these'
    ])
    .setRequired(true);

  form.addCheckboxItem()
    .setTitle('Has an online clothes order ever gone wrong for you? Tick all that apply.')
    .setChoiceValues([
      'The wrong item came',
      'It came damaged or looked used',
      'It looked nothing like the photos',
      'It felt fake, not the real brand',
      'The refund took forever, or never came',
      'Never had a problem'
    ])
    .setRequired(true);

  // --- Section 5: the prompted checklist. Everything here primes, by design. ---
  var CHECKLIST = [
    'I wasn’t sure it would fit',
    'I wasn’t sure how it would look on me',
    'I wasn’t sure about the quality or the fabric',
    'The photos or the description didn’t feel trustworthy',
    'I thought it might be a fake',
    'I wasn’t sure I could return it without a hassle',
    'Something had gone wrong with an order or a refund before',
    'I was waiting for a sale',
    'I couldn’t tell if it was worth the price',
    'My size or the colour I wanted was sold out',
    'I just stopped wanting it'
  ];

  form.addPageBreakItem()
    .setTitle('A few things people have told me')
    .setHelpText(
      'Here are some things other people have mentioned. Tick anything that’s been true ' +
      'for you — and if none of it is, that’s a perfectly good answer too.'
    );

  form.addCheckboxItem()
    .setTitle('Thinking of times you saved something and didn’t buy it — which of these were true? Tick all that apply.')
    .setChoiceValues(CHECKLIST.concat(['None of these']))
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Of the ones you ticked, which one mattered most?')
    .setChoiceValues(CHECKLIST.concat(['Honestly, all of them']))
    .setRequired(true);

  // --- Section 6: the sale question. Q12 sits alone so its branch is unambiguous. ---
  form.addPageBreakItem()
    .setTitle('Waiting for a sale');

  var q12 = form.addMultipleChoiceItem()
    .setTitle('Have you ever waited for a sale on something you’d saved?')
    .setRequired(true);

  var secWaited = form.addPageBreakItem()
    .setTitle('If you’ve waited before');

  form.addParagraphTextItem()
    .setTitle('That time you waited and didn’t buy — any idea why not?')
    .setRequired(false);

  form.addMultipleChoiceItem()
    .setTitle('Say an app let you pick a price for something you’d saved, and messaged you the moment it dropped to that price. Would you use it?')
    .setChoiceValues(['Yes', 'Maybe', 'No', 'I already use something like this'])
    .setRequired(true);

  // --- Section 7: workarounds. ---
  var secDo = form.addPageBreakItem()
    .setTitle('Things you might already do');

  form.addCheckboxItem()
    .setTitle('Which of these have you actually done? Tick all that apply.')
    .setChoiceValues([
      'Ordered two sizes, planning to return one',
      'Read the return policy BEFORE deciding to buy',
      'Looked for photos from real buyers instead of the brand’s photos',
      'Tried something on in a shop, then ordered it online',
      'Asked a friend or someone at home before buying',
      'Kept track of my size in different brands (M in one, L in another)',
      'Checked the price on another app',
      'Bought something else because the one I wanted was sold out',
      'None of these'
    ])
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('Anything else you do to make sure before you buy, that isn’t on that list?')
    .setRequired(false);

  // --- Section 8: close. ---
  form.addPageBreakItem()
    .setTitle('Last two questions');

  form.addParagraphTextItem()
    .setTitle('Anything about buying clothes online that I should have asked about and didn’t?')
    .setRequired(false);

  form.addTextItem()
    .setTitle('If you’re up for a 10-minute chat about this sometime, drop your number or email. Totally optional.')
    .setRequired(false);

  // ---------------------------------------------------------------
  // Branching, set last: a choice can only point at a section that
  // already exists.
  // ---------------------------------------------------------------
  q1.setChoices([
    q1.createChoice('Yes', secShopping),
    q1.createChoice('No', FormApp.PageNavigationType.SUBMIT)
  ]);

  // "No — if I save it, I buy it" skips the open box: nothing to describe.
  // These people are the control group. Tag them 'control' in the sheet.
  q3.setChoices([
    q3.createChoice('Yes, all the time', secItem),
    q3.createChoice('Yes, sometimes', secItem),
    q3.createChoice('Rarely', secItem),
    q3.createChoice('No — if I save it, I buy it', secUsual)
  ]);

  // Non-waiters skip both remaining sale questions.
  q12.setChoices([
    q12.createChoice('Yes — and I bought it when the sale came', secWaited),
    q12.createChoice('Yes — but I never got around to buying it', secWaited),
    q12.createChoice('Yes — but by then I’d bought something else', secWaited),
    q12.createChoice('No, I don’t really wait for sales', secDo)
  ]);

  Logger.log('DONE.\n');
  Logger.log('Edit it here (keep this private): ' + form.getEditUrl());
  Logger.log('Send people this one:            ' + form.getPublishedUrl());
  Logger.log('\nTWO THINGS TO DO BY HAND, both in the edit link above:');
  Logger.log('1. Question "So — why didn’t you buy it?" -> the three dots under the');
  Logger.log('   question -> Response validation is already set to 40 characters. Type this');
  Logger.log('   into the "Custom error text" box:');
  Logger.log('   A line or two more, please — the details are the useful bit!');
  Logger.log('   (Google’s default message reads like being told off by a machine, on the');
  Logger.log('   one question the whole form exists for.)');
  Logger.log('2. Responses tab -> the green Sheets icon -> Create a new spreadsheet.');
  Logger.log('   Add a column called "tag" for coding later.');
}
