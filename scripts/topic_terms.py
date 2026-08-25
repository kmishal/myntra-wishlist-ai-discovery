"""The topic screen's vocabulary - one canonical copy.

WHAT THIS IS
  Two lists of words. An item survives the screen if its text matches either.
  That is the entire screen: no AI, no scoring, no judgement.

THE ONE RULE THAT MATTERS
  These terms name the DOMAIN - a retailer, or the act of shopping online.
  They select what a comment is ABOUT.

  They must NEVER name a blocker. No "size", no "fit", no "price", no
  "quality", no "delivery". Screening on blocker words and then reporting that
  those blockers dominate is handing the search list back as a finding - the
  drivers have to be discovered by reading (spec §1, architecture decision 2).

  If you are tempted to add a term, ask: does this name a PLACE or an ACT of
  shopping, or does it name a REASON someone didn't buy? Only the first kind
  goes in this file.

WHY THE TERMS LIVE HERE AND NOT IN THE SCRIPTS
  The Phase 2 bake-off (analysis/bakeoff/review.md) measured its pass rates
  against a sample drawn through these exact terms. If the full pass screens on
  a different vocabulary, the bake-off's numbers no longer describe the run
  they were meant to justify. One copy, imported everywhere, is what keeps that
  claim true.

KNOWN DUPLICATES - debt, flagged deliberately
  scripts/filter_reddit.py and scripts/make_sample.py each hold their own
  copy of these patterns. As of 20 Aug 2026 all three are byte-identical
  (verified). Both scripts have already run and their outputs are published,
  so they are left untouched rather than refactored under them. Point them at
  this module the next time either is edited for another reason.
"""
import re

# Fashion and general e-commerce retailers operating in India.
RETAILER = re.compile(r"\b(myntra|ajio|nykaa|flipkart|meesho|tatacliq|snapdeal|"
                      r"urbanic|shein|amazon fashion|newme|savana|libas|fabindia)\b", re.I)

# The act of shopping online, described without naming a retailer.
SHOPPING = re.compile(r"\b(online shopping|shopping app|ordered online|bought online|"
                      r"order(ed)? (it|them|from)|add(ed)? to cart|wish ?list|"
                      r"saved? for later|shopping online|buy online)\b", re.I)


def tier(text):
    """Which tier an item falls in, or None if the screen drops it.

    Two tiers rather than one yes/no, because they are different strengths of
    evidence and the deck should be able to say so: 'retailer_named' is a
    comment about a specific shop, 'online_shopping' is someone describing
    buying online without naming where.
    """
    if RETAILER.search(text):
        return "retailer_named"
    if SHOPPING.search(text):
        return "online_shopping"
    return None


# --- Machine-written text that is not a person talking ---------------------
#
# 7.1% of the Reddit pull is AutoModerator and moderator boilerplate: removal
# notices, verification prompts, account-age warnings. It is not evidence and
# it is not a shopper - but it sits in the denominator of every percentage the
# project publishes, which makes "X% of items" quietly wrong.
#
# None of it survives the topic screen anyway (bot text names no retailer), so
# removing it changes no finding. It changes the denominator, and that is the
# whole point: this project's credibility rests on every percentage naming what
# it is a percentage OF.
#
# Deliberately narrow. These phrases are near-impossible for a real commenter
# to write by accident. A looser rule here would start deleting people.
BOILERPLATE = re.compile(
    r"i am a bot|performed automatically|contact the moderators|"
    r"your (post|comment|submission) (is|has been) removed|"
    r"has been removed because|goes through a manual review|"
    r"not a verified user|minimum account age|"
    r"this action was performed", re.I)


def is_boilerplate(text):
    """True if this row is a bot or moderator notice rather than a person."""
    return bool(BOILERPLATE.search(text or ""))
