# Validation set — 100 mentions to hand-label

**Label these before any Phase 4 output exists.** Labelling after seeing the
engine's answers is agreement, not validation, and there is no second chance at it.

Fill `driver`, `severity`, `confidence`, `category`, `segment` and `is_workaround`
in `analysis/validation-set.csv`. Work from `analysis/codebook.md` — the same file
the engine gets. If a mention is genuinely unclassifiable, write `other`; that is a
real answer and the engine is allowed to say it too.

Severity: only `delayed`/`diverted`/`dropped` when the text says what happened to
the purchase. Otherwise `not_stated`. Do not read an outcome out of someone's tone.

---

## 1. `apple-10055937007-m1`

*apple_app_store · 2023-06-20*

> The products are sent in a terrible, TERRIBLE condition - often used by customers, stinking of their sweat, horribly crumpled, defective, and/or arriving incomplete (eg: without belt).

**Restated:** products turn up used, stinking, crumpled, defective or missing a part

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 2. `apple-11294015434-m1`

*apple_app_store · 2024-05-22*

> Wrong product was delivered which did not match the image.

**Restated:** what arrived did not match the picture on the app

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 3. `apple-11665229392-m1`

*apple_app_store · 2024-08-29*

> I would request people to not use cash on delivery option, as there is no record of how much the customer is actually paying.

**Restated:** paying cash on delivery leaves no record of what you paid

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 4. `apple-12473712332-m1`

*apple_app_store · 2025-03-28*

> Recently bought a product with XL size. Exchanged it for XXL as fitting was tight. XXL was too loose.

**Restated:** XL came out tight, XXL came out loose, nothing sits between

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 5. `apple-12668955996-m1`

*apple_app_store · 2025-05-18*

> The website’s help center is a complete fraud — there’s absolutely no real assistance when you need it.

**Restated:** no real help available when something goes wrong

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 6. `apple-12668955996-m2`

*apple_app_store · 2025-05-18*

> I’ve faced repeated issues where I received damaged products, especially with their so-called luxury items

**Restated:** expensive items keep arriving damaged

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 7. `apple-14285835496-m1`

*apple_app_store · 2026-07-10*

> Since I don’t usually wear perfumes, I wasn’t sure if I had made the right choice.

**Restated:** not a perfume wearer, so could not tell if it would suit her

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 8. `apple-6507500046-m4`

*apple_app_store · 2020-10-06*

> The pick up guy immediately came and refused to take it as he said 1 tag is missing.

**Restated:** the pickup was refused because a tag was missing

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 9. `apple-6724481862-m1`

*apple_app_store · 2020-12-06*

> I bought few items which are faded and seemed substandard products.

**Restated:** the items arrived faded and poorly made

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 10. `apple-7896466385-m2`

*apple_app_store · 2021-10-09*

> I have to courier the product on my own, as my pin-code is not eligible for pick up

**Restated:** no pickup at her pincode, she has to courier it herself

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 11. `apple-9079796912-m3`

*apple_app_store · 2022-09-12*

> some are of ill fit

**Restated:** some of them do not fit

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 12. `apple-9418912877-m2`

*apple_app_store · 2022-12-21*

> I ordered a product but I got different product from same company

**Restated:** a different product arrived from the same company

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 13. `apple-9418912877-m3`

*apple_app_store · 2022-12-21*

> they are giving a date of reply which is beyond my return period

**Restated:** the promised reply date falls after the return window shuts

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 14. `apple-9814054261-m1`

*apple_app_store · 2023-04-12*

> the product I ordered was clearly used by another customer and dry cleaned and sent to me by Myntra

**Restated:** the item had already been worn by someone else and dry cleaned

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 15. `apple-9814054261-m4`

*apple_app_store · 2023-04-12*

> some part of the product would be missing. (Eg. dupatta in a chudidaar set)

**Restated:** part of the set is missing, like the dupatta

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 16. `play-064cf7c1-96a1-4cfe-8929-492fec89df82-m1`

*google_play · 2026-06-07*

> myntra now introduced a return fee, if the customer doesn't like it

**Restated:** now charged a fee just for sending back something he does not like

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 17. `play-0c6518e6-3431-491b-810a-d1b2d7ed2f6b-m2`

*google_play · 2026-06-02*

> most of the time there will be no tag ,some old clothes

**Restated:** things turn up with no tag or looking like old clothes

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 18. `play-3021b3e8-e12c-4c83-ae4c-b8d269b8f06c-m1`

*google_play · 2026-07-26*

> None of the cotton clothes from Myntra are of good quality.

**Restated:** the cotton clothes look worn out after a single wash

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 19. `play-366b17b1-0aad-4f09-9aec-ffecfcdb597f-m1`

*google_play · 2026-04-08*

> sometimes the quality of certain products differs from the pictures

**Restated:** what turns up sometimes differs from the pictures

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 20. `play-58a1bb15-d511-498f-9df5-bf872b700e2f-m1`

*google_play · 2026-06-08*

> i can't understand the reason for sudden price hike of shirt in my cart in 10 min

**Restated:** the shirt in his cart went up about 150 rupees within minutes

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 21. `play-5b4101c3-01f8-48d5-aa23-78b92cff7aed-m1`

*google_play · 2026-08-17*

> Now days myntra is selling fake products or low quality products.

**Restated:** what is sold is fake or cheaply made

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 22. `play-7b18e815-4013-4e75-8fd2-336c3f57ad55-m4`

*google_play · 2026-05-05*

> myntra considers you a failed customer who returns frequently n deducts xtra

**Restated:** extra fees charged for returning items too often

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 23. `play-8f6fcd69-7d7d-46d4-9daa-28fb551be2dc-m3`

*google_play · 2026-06-15*

> overly priced

**Restated:** priced too high for what it is

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 24. `play-a2246238-b7af-47bd-8edc-2a30436c5388-m1`

*google_play · 2026-07-31*

> I ordered 2 pair of shoes and received only one pair pair of shoes , he took the whole money saying it is the full order

**Restated:** paid for two pairs of shoes, only one arrived

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 25. `play-b2652b65-27b1-46b9-a85d-2ffad1b13d6d-m1`

*google_play · 2026-04-11*

> item i add to wishlist is always showing unable to deliver to the available pincode

**Restated:** wishlist items can't be delivered to their pincode

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 26. `play-c32f4d37-4a39-4eb5-b791-0d4c62ad6f12-m2`

*google_play · 2026-05-13*

> the photo was great until it delivered to me

**Restated:** the item didn't look like the photo

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 27. `play-ce59a931-e03e-46ec-8db5-b0565ba9a2fd-m2`

*google_play · 2019-09-16*

> sonetimes with such price you cannot have a very good quality

**Restated:** at these prices you can't expect very good quality

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 28. `play-e321356b-6c80-432d-95b7-d502292f44a5-m1`

*google_play · 2026-04-16*

> service quality can be inconsistent

**Restated:** service quality can't be relied on to be consistent

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 29. `play-fd6d861f-391c-4002-88fe-0efd1827af5e-m2`

*google_play · 2026-04-27*

> raised a return request, but it was still rejected

**Restated:** the return request was refused

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 30. `play-fedb3c0f-6731-4675-9cbe-6c3749d41cb2-m2`

*google_play · 2026-05-02*

> getting error - Exchange is no longer active. But the exchange period is still open

**Restated:** the exchange won't go through even though the window is open

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 31. `reddit-j2iiswb-m2`

*reddit · 2023-01-01*

> it looks 'brighter' in online swatches than it does on my skin

**Restated:** online swatches look brighter than the shade does on them

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 32. `reddit-j2j8v33-m1`

*reddit · 2023-01-01*

> most colors look different on different complexions with different undertones

**Restated:** a shade looks different depending on your complexion and undertone

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 33. `reddit-j2qvfuy-m1`

*reddit · 2023-01-03*

> Wait for the sale. It starts from jan 6th.

**Restated:** worth waiting for the sale rather than paying now

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 34. `reddit-j722l8z-m1`

*reddit · 2023-02-03*

> The SFR branded one I got seems to be out of stock

**Restated:** the palette she wants is out of stock

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 35. `reddit-jahon3s-m2`

*reddit · 2023-03-01*

> I’m asking a dupe for nykaa liquid lipstick since its slightly drying

**Restated:** the nykaa liquid lipstick is slightly drying

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 36. `reddit-jaio8z3-m1`

*reddit · 2023-03-01*

> Is the quality good?

**Restated:** does not know if the quality is good

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 37. `reddit-jak94j7-m1`

*reddit · 2023-03-02*

> I can’t seem to find them on the app now

**Restated:** can't find those hrx sneakers on the app any more

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 38. `reddit-jal91zu-m2`

*reddit · 2023-03-02*

> are those running shoes or sneakers? They have a separate category for each

**Restated:** can't tell if they are running shoes or sneakers

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 39. `reddit-jameto7-m2`

*reddit · 2023-03-02*

> Return shipping is the buyer’s responsibility

**Restated:** you pay the return shipping yourself

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 40. `reddit-jaqx5tu-m1`

*reddit · 2023-03-03*

> Arre listen don't buy now, if you can wait. Wait for offers

**Restated:** told not to buy now but to wait for offers

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 41. `reddit-jar7jns-m1`

*reddit · 2023-03-03*

> Will all of them look good together? Or should I skip borla? And what about the earrings! God m so confused!

**Restated:** can't tell if all the pieces will look good together

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 42. `reddit-jejr0nk-m1`

*reddit · 2023-04-01*

> Please check the length though, you might have to alter it them

**Restated:** the length may be off and need altering

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 43. `reddit-jier0wy-m1`

*reddit · 2023-05-01*

> Didn't find the exact one

**Restated:** could not find the exact top, only a close match

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 44. `reddit-jmkxlut-m1`

*reddit · 2023-06-02*

> Need to avoid the monopoly somehow

**Restated:** wants to avoid buying into nykaa's monopoly

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 45. `reddit-jq8hyp3-m1`

*reddit · 2023-07-01*

> The faces one isnt long lastjng at all just like nykaa

**Restated:** the faces one does not last, same as the nykaa one

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 46. `reddit-jub9aco-m1`

*reddit · 2023-08-01*

> it’s good but not worth 1k

**Restated:** good, but not worth 1k for what you get

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 47. `reddit-jubisdb-m2`

*reddit · 2023-08-01*

> not heard of this brand

**Restated:** had not heard of the brand

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 48. `reddit-jufhw0q-m1`

*reddit · 2023-08-02*

> almost always out of stock

**Restated:** the product is almost always out of stock

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 49. `reddit-jufpwbd-m1`

*reddit · 2023-08-02*

> if you still have doubts I’d suggest you to go to a nykaa offline store to see the swatches

**Restated:** unsure the shades will show up on their skin tone

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 50. `reddit-jugrbm0-m2`

*reddit · 2023-08-02*

> i tried checking for the expiry date whike ordering which was hidden under a long description of the product

**Restated:** expiry date buried in a long product description

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 51. `reddit-juhkmup-m1`

*reddit · 2023-08-02*

> I opened Nykaa and there is micro finish, midas touch and a few more

**Restated:** cannot tell which of several similar versions is the right one

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 52. `reddit-k7cf9cf-m1`

*reddit · 2023-11-01*

> The design of these shoes is kinda ugly

**Restated:** thinks the shoes look ugly

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 53. `reddit-kbiubbc-m1`

*reddit · 2023-12-01*

> Nykaa sale se khreed lungi

**Restated:** will only buy it in the sale

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 54. `reddit-kbou89f-m1`

*reddit · 2023-12-02*

> Happened to me in a Nykaa store

**Restated:** store staff would not give the shade name to buy it online

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 55. `reddit-kfyv1as-m1`

*reddit · 2024-01-02*

> From then onwards I've stopped buying lip products from cheaper brands

**Restated:** cheap-brand lip products gave a reaction, so they stopped buying them

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 56. `reddit-kof192c-m1`

*reddit · 2024-02-01*

> Does nykaa have a big applicator?

**Restated:** cannot tell if the applicator is the fat kind they want

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 57. `reddit-kofuzi6-m1`

*reddit · 2024-02-01*

> Yeah, but they go on discounts very often

**Restated:** the full price is steep for this brand

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 58. `reddit-kst79ao-m4`

*reddit · 2024-03-01*

> wasting a customers time when they are leaving is just wrong

**Restated:** staff crowd and pester customers at the counter

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 59. `reddit-kt3wicf-m1`

*reddit · 2024-03-03*

> not finding enough swatches on yellow olive skin tone

**Restated:** not enough swatches on her yellow olive skin tone

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 60. `reddit-kt9smd8-m2`

*reddit · 2024-03-04*

> Nykaa doesn't have all shades

**Restated:** not all shades of the recommended blush are available on Nykaa

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 61. `reddit-kxoents-m1`

*reddit · 2024-04-02*

> No foundation shades work without mixing

**Restated:** no foundation shade works without mixing, due to olive undertones

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 62. `reddit-l282ewn-m1`

*reddit · 2024-05-02*

> you can mix some with liquid lipstick to make a blurring lip mousse that is way less drying

**Restated:** liquid lipsticks feel drying, especially on chapped lips

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 63. `reddit-l6mjgbl-m2`

*reddit · 2024-06-01*

> And yes the Maybelline vinyl swatches on Nykaa are terrible, only when I see people swatching them I can see the real colour. On that note, MOST swatches on Nykaa are terrible. it's usually one swatch that's digitally altered

**Restated:** Nykaa swatches are often digitally altered and don't show the true shade color

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 64. `reddit-l6t2c46-m1`

*reddit · 2024-06-02*

> i dont think its available on nykaa or amazon

**Restated:** can't find this product available on Nykaa or Amazon

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 65. `reddit-l6v25wu-m2`

*reddit · 2024-06-03*

> the elf is way more pigmented, so save it for occasions

**Restated:** the elf blush is too pigmented for everyday use

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 66. `reddit-l6v25wu-m4`

*reddit · 2024-06-03*

> honestly blush fades so easily, need to reapply 3-4 hours

**Restated:** blush fades within 3-4 hours and needs reapplying

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 67. `reddit-lbfnmh4-m1`

*reddit · 2024-07-03*

> About product quality it depends. Some of my dresses/tops are nice some aren’t!

**Restated:** product quality is inconsistent, some items are nice, some aren't

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 68. `reddit-lbjll2l-m1`

*reddit · 2024-07-04*

> Why do these brands NEVER restock?! The WnW brow kit that used to be my holy grail product is also oos everywhere

**Restated:** favourite brow kit and other brand products are out of stock everywhere, brands don't restock

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 69. `reddit-lbjsfmg-m1`

*reddit · 2024-07-04*

> Shade range is tricky so I'll suggest go to an offline store for a shade match then order it online

**Restated:** shade range is hard to judge online, recommends matching shade in a store before ordering online

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 70. `reddit-lbkcydj-m2`

*reddit · 2024-07-04*

> Most reviews of the product shown in the image are from other countries

**Restated:** most reviews are from other countries, unclear if they apply to the product sold in India

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 71. `reddit-lg9j2xx-m1`

*reddit · 2024-08-03*

> it's not available now

**Restated:** item is no longer available on Nykaa

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 72. `reddit-lg9j2xx-m2`

*reddit · 2024-08-03*

> I'm unsure about this website

**Restated:** unsure whether the alternate website (boxofcolor.in) can be trusted

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 73. `reddit-lmblbwd-m1`

*reddit · 2024-09-09*

> Is revlon rum raisin & nykaa break a leg similar?

**Restated:** can't tell whether the two shades are the same

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 74. `reddit-lwk5avf-m3`

*reddit · 2024-11-11*

> hopefully there can be more discount in future

**Restated:** worth holding out for a bigger discount

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 75. `reddit-m0f8vr7-m1`

*reddit · 2024-12-04*

> they almost made me convinced that I'm a thief. And don't even dare to touch a bit higher priced items.

**Restated:** store staff treat me like a thief and won't let me touch pricier items to test them

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 76. `reddit-m5imsbs-m1`

*reddit · 2025-01-05*

> it's almost double the budget

**Restated:** smashbox costs almost double what's budgeted

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 77. `reddit-macgb21-m1`

*reddit · 2025-02-01*

> It’s out of stock everywhere, I got the last piece in XL size

**Restated:** it was out of stock everywhere except one place with the last piece left

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 78. `reddit-mgofksq-m2`

*reddit · 2025-03-08*

> nyx often goes on 40-50% discount on Myntra so I can get it under 520 or even lower

**Restated:** only buys it when it is 40-50% off

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 79. `reddit-mikghiw-m2`

*reddit · 2025-03-19*

> I was on a bit of a time crunch rn, planning for an event very soon. So let me see if I should wait or not

**Restated:** needed it soon for an event, unsure whether to wait for a sale

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 80. `reddit-ml3b894-m2`

*reddit · 2025-04-02*

> I haven't used Nykaa nailpaints so idk bout quality

**Restated:** no idea whether Nykaa nail paints hold up

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 81. `reddit-mlwqo8s-m1`

*reddit · 2025-04-07*

> Could u do a brief review of the shein tint in terms of longevity and wear(if it clings to dry patches)?

**Restated:** unsure how long the shein tint lasts or if it clings to dry patches, wants a review first

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 82. `reddit-mt4oj00-m1`

*reddit · 2025-05-19*

> I have to order them online and I don't want to waste a fortune on something that just won't work

**Restated:** has to order online without trying, doesn't want to waste money on a shade that won't work

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 83. `reddit-mvf48wo-m2`

*reddit · 2025-06-01*

> Theatre shoes can be hit or mit tho (comfort wise)

**Restated:** Theatre shoes are hit or miss on comfort

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 84. `reddit-mx9b2bz-m1`

*reddit · 2025-06-11*

> What’s your shade in other foundations? Mac or maybelline?

**Restated:** needs a Mac or Maybelline reference to work out the right shade

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 85. `reddit-n8hwj8b-m1`

*reddit · 2025-08-13*

> amazon/flipkart have duplicate products and they stop working after a while

**Restated:** worried Amazon/Flipkart versions are duplicates that stop working after a while

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 86. `reddit-ndijsl8-m1`

*reddit · 2025-09-10*

> It’s no longer available and as per the lady at the nykaa luxe store and the man at the Sephora store in Inorbit mall, Hyderabad, it’s been discontinued

**Restated:** the lipstick she wants has been discontinued and is no longer sold

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 87. `reddit-nfelye8-m1`

*reddit · 2025-09-21*

> I am not even sure if it’s the 213 model that i want

**Restated:** not sure the one she found is the exact model she wants

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 88. `reddit-nfelye8-m4`

*reddit · 2025-09-21*

> I anyway dont really do makeup and can make it work without w lash curler so m fine to wait

**Restated:** doesn't really do makeup, so can manage without it for now

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 89. `reddit-nj4yf4m-m3`

*reddit · 2025-10-12*

> The MRPs are higher but DO NOT buy them on that, wait for sales

**Restated:** the full prices are high, better to wait for a sale

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 90. `reddit-nj4yf4m-m4`

*reddit · 2025-10-12*

> idk if this color story will be useful for you

**Restated:** unsure the palette's colours will be useful for her

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 91. `reddit-nk4li2p-m1`

*reddit · 2025-10-18*

> current reformulation has an issue with 1-2(?) ingredient that has been said to cause irritation in ppl

**Restated:** an ingredient in the new formula is said to irritate lips

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 92. `reddit-ns7rsdo-m1`

*reddit · 2025-12-04*

> Am not sure if you'll get the same shade

**Restated:** the exact shade may not be available here

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 93. `reddit-ogpl548-m1`

*reddit · 2026-04-17*

> i tried a couple of sharpeners. nothing worked

**Restated:** no sharpener worked, so she switched to a different pencil

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 94. `reddit-oh9m3k2-m1`

*reddit · 2026-04-20*

> I think lip brush may not be necessary as u can use a smaller eyeshadow brush as well

**Restated:** a lip brush isn't needed, a small eyeshadow brush works

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 95. `reddit-oky11in-m1`

*reddit · 2026-05-10*

> not sure why they aren't putting it on their site anymore

**Restated:** the shade has stopped appearing on the Nykaa site

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 96. `reddit-op2abaz-m2`

*reddit · 2026-06-01*

> You'll often find a better deal

**Restated:** the same thing is often cheaper on another site

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 97. `reddit-oy2m2m6-m2`

*reddit · 2026-07-17*

> the fabric felt like plastic wrap

**Restated:** the fabric felt like plastic wrap

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 98. `reddit-oy2vf95-m1`

*reddit · 2026-07-17*

> What is the issue with their return policy?

**Restated:** doesn't know what the catch is in Myntra's return policy

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 99. `reddit-p10l1cm-m1`

*reddit · 2026-08-01*

> Couldn't find the design i was looking for

**Restated:** couldn't find the design she was looking for

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

## 100. `reddit-p10l1cm-m2`

*reddit · 2026-08-01*

> savana is known for it long delivery times..I dont have that much time

**Restated:** Savana's delivery takes too long for her timeline

driver = ___   severity = ___   confidence = ___   category = ___   segment = ___   workaround = ___

---

