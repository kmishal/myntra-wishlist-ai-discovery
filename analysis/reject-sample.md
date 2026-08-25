# Reject sample — Phase 2 step 8

30 items the filter threw out, drawn at random (seed 2026) in proportion to where the rejects came from: 18 Google Play, 7 Apple, 5 Reddit.

**What you are checking:** is any of these actually someone hesitating before buying? Mark each one **OK** (rightly rejected) or **MISS** (real hesitation, wrongly binned).

**The rule:** 4 or more MISSes means the filter is too harsh — we loosen the written rule and re-run all 116 batches. 1–3 borderline is normal.

Same 30 rows are in `analysis/reject-sample.csv` if you'd rather mark them in a spreadsheet.

---

### 1. google_play · 2026-06-02

> "Very disappointing experience with Myntra. I canceled my order, but my refund was not received on time. Customer support was not helpful in resolving the issue. Customers should not have to struggle to get their own money back after an order cancellation. I hope Myntra improves its refund process and customer service.""Poor service. After canceling my order, I did not receive my refund as expected. The refund process is slow and frustrating, and getting proper support is difficult. This is not

**Machine said:** refund delay after order cancellation complaint

**Your verdict:** ⬜ OK  ⬜ MISS

`play-e4e7682c-992d-446c-a02f-ed175ecfb05f` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=e4e7682c-992d-446c-a02f-ed175ecfb05f)

---

### 2. apple_app_store · 2025-10-06

> Good selection of clothes. bought good clothes from site and jewellary too. whenever i want to order clothes online, Myntra comes to the rescue. 🤗

**Machine said:** generic praise about clothes and jewellery selection

**Your verdict:** ⬜ OK  ⬜ MISS

`apple-13231711569` · [source](https://itunes.apple.com/ae/reviews/id588968180)

---

### 3. google_play · 2026-03-23

> I've been using the Myntra app for a while now and honestly, it's one of the best online shopping apps out there. The user interface is very smooth and easy to navigate. I really like how the app suggests products based on my preferences and browsing history-it makes shopping much faster and more convenient. The variety of brands and products is amazing, and I often find good discounts and deals. The delivery is usually on time, and the packaging is neat. Returns and exchanges are also hassle-f

**Machine said:** Long generic app praise no specific item or hesitation

**Your verdict:** ⬜ OK  ⬜ MISS

`play-9676ae9d-5f5a-4c66-add5-22853c191bff` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=9676ae9d-5f5a-4c66-add5-22853c191bff)

---

### 4. google_play · 2026-07-14

> The worst experience there is price discrepancy and also i didn't get myntra cash after my purchases.so bad that there is no way to contact them and don't even reply to emails

**Machine said:** Price discrepancy and missing Myntra cash; billing complaint, not hesitation.

**Your verdict:** ⬜ OK  ⬜ MISS

`play-d6104500-2e47-440a-9672-7a9148f47dfa` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=d6104500-2e47-440a-9672-7a9148f47dfa)

---

### 5. google_play · 2026-06-04

> Myntra is my absolute go-to platform for all fashion and beauty needs. They have an amazing collection of authentic brands and the latest trends. The user interface is very smooth, delivery is always on time, and returns are completely hassle-free. Highly recommended for a premium shopping experience!. Shopping on Myntra is always a great experience because they offer genuine, high-quality products. Their discounts and seasonal sales are unbeatable. The packaging is always secure, and customer .

**Machine said:** Generic praise, no specific item named

**Your verdict:** ⬜ OK  ⬜ MISS

`play-4bdce3ae-256d-4ed0-8985-4f633c28c8aa` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=4bdce3ae-256d-4ed0-8985-4f633c28c8aa)

---

### 6. apple_app_store · 2023-08-24

> Title: Extremely Disappointed After Years of Use. I've been a loyal user of Myntra for over 7 years, but my recent experience has left me extremely disappointed and frustrated. I ordered a product that not only arrived significantly delayed but was also defective upon arrival. This would have been manageable if the customer service had been remotely helpful. I made numerous calls to both the customer care and the delivery agent in hopes of resolving the issue. However, instead of assistance, I was met with unhelpful responses and a rude attitude from the delivery agent. It's disheartening to see the quality of service deteriorate so drastically after years of being a dedicated user. The whol …[truncated]

**Machine said:** Delayed delivery and rude support

**Your verdict:** ⬜ OK  ⬜ MISS

`apple-10296201671` · [source](https://itunes.apple.com/in/reviews/id558079711)

---

### 7. apple_app_store · 2026-08-16

> FaceTime Myntra huge Kia order Kia project Ake, Baad, Bata, Hoon, Kaisa, Hai. My project receipt note

**Machine said:** Garbled, incoherent text; meaning cannot be determined.

**Your verdict:** ⬜ OK  ⬜ MISS

`apple-14433976970` · [source](https://itunes.apple.com/in/reviews/id1877048162)

---

### 8. reddit · 2023-11-01

> bruh all the fasr fashion stores like H&M Zara has them. Some MYNTRA brands will have them too

**Machine said:** confirms quarter zips are stocked; no hesitation described

**Your verdict:** ⬜ OK  ⬜ MISS

`reddit-k7c4a4q` · [source](https://reddit.com/r/IndianFashionAddicts/comments/17l59n7/what_type_of_hoodie_looks_good_on_men_pullover_or/k7c4a4q/)

---

### 9. google_play · 2026-06-02

> received a fake product of Azzaro sports perfume. also the packaging was compromised,it was open. before buying it was showing 14 days hassle free return and now it is not showing the option to return. don't buy the product from myntra.

**Machine said:** Fake perfume received return option vanished; post-purchase complaint

**Your verdict:** ⬜ OK  ⬜ MISS

`play-aa4d7c36-3744-44f7-9688-91089ba47e7c` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=aa4d7c36-3744-44f7-9688-91089ba47e7c)

---

### 10. google_play · 2026-04-08

> the first order offer is so much good I can't explain I am so happy with my order and I have order more item I love myntra app

**Machine said:** generic praise, first order offer excitement

**Your verdict:** ⬜ OK  ⬜ MISS

`play-26ddfeca-b79d-4ec4-99d9-4e6adbdb6cbe` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=26ddfeca-b79d-4ec4-99d9-4e6adbdb6cbe)

---

### 11. google_play · 2026-07-08

> myntra arbitrarily delays order pickup, which leads to cancellations from their end and then they don't even have the courtesy to inform you about the same. the customer chat is the slowest mode of mechanism and over call, the agents need a lot of time to process your issue. Never buy from here

**Machine said:** delayed order pickup causing cancellations

**Your verdict:** ⬜ OK  ⬜ MISS

`play-a103509b-9e86-4a40-bc8c-4af953b1bfb6` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=a103509b-9e86-4a40-bc8c-4af953b1bfb6)

---

### 12. apple_app_store · 2023-01-27

> A pleasant experience. Always great experience shopping with Myntra.. great deals and selection of clothing for all genders and age groups.

**Machine said:** generic praise, no item

**Your verdict:** ⬜ OK  ⬜ MISS

`apple-9553888812` · [source](https://itunes.apple.com/ca/reviews/id1206916665)

---

### 13. google_play · 2026-05-06

> Very disappointing experience with Myntra. My order was delayed and the delivery process was very unprofessional. Customer support was not helpful and I did not get proper updates regarding my order. The overall experience was frustrating and inconvenient. I expected much better service and reliability. Would not recommend based on this experience.

**Machine said:** Delivery delay and unprofessional service complaint

**Your verdict:** ⬜ OK  ⬜ MISS

`play-6c3dcfad-a010-48f1-88d5-f5c1e498181a` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=6c3dcfad-a010-48f1-88d5-f5c1e498181a)

---

### 14. reddit · 2024-05-02

> It’s on 50% off in myntra rn

**Machine said:** notes item on sale no hesitation described

**Your verdict:** ⬜ OK  ⬜ MISS

`reddit-l29ejid` · [source](https://reddit.com/r/IndianMakeupAddicts/comments/1choyz0/lip_colour_dupe/l29ejid/)

---

### 15. apple_app_store · 2022-09-28

> Myntra gives good discounts, fast transactions, quick refund on cancellation Just a bit slow in delivery.

**Machine said:** Praise and delivery complaint, no specific item or hesitation.

**Your verdict:** ⬜ OK  ⬜ MISS

`apple-9132095801` · [source](https://itunes.apple.com/ae/reviews/id1015971929)

---

### 16. google_play · 2026-08-01

> It's my favourite shopping app . It's very very good .

**Machine said:** Generic praise, no item mentioned

**Your verdict:** ⬜ OK  ⬜ MISS

`play-2b33534a-3c71-45c5-a5b8-ff99146b41bc` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=2b33534a-3c71-45c5-a5b8-ff99146b41bc)

---

### 17. apple_app_store · 2024-06-03

> Worst worst worst customer care service. I meant worst means worst this customer care people don’t care about the customer problems.. I have ordered 4 night suits when I received and open 2 suits are missing and I called customer care they talked so sweet that we will take care of them but after 6 days of continuous approach they finally said that we can’t refund the money I lost my money and I never and ever buy anything from Myntra

**Machine said:** missing items in order, refund denied, customer service complaint

**Your verdict:** ⬜ OK  ⬜ MISS

`apple-11337852469` · [source](https://itunes.apple.com/us/reviews/id1268943298)

---

### 18. google_play · 2026-07-25

> Myntra never disappoints! The quality of every brand is top-notch and totally worth the price. The sizing chart was accurate, and the delivery executive was very polite.

**Machine said:** Generic praise

**Your verdict:** ⬜ OK  ⬜ MISS

`play-f5db0fd0-3610-4e01-90c8-06fbc8a94ffc` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=f5db0fd0-3610-4e01-90c8-06fbc8a94ffc)

---

### 19. google_play · 2026-06-11

> Extremely poor customer service. The product was delivered, but Myntra's system kept showing "Out for Delivery," preventing me from initiating a return. Despite multiple complaints, the issue remained unresolved. Customers should not suffer because of system errors. Very disappointing experience. Worst experience

**Machine said:** System error blocked return

**Your verdict:** ⬜ OK  ⬜ MISS

`play-b77a1229-8ed3-48a1-ab28-f7ca7227a62c` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=b77a1229-8ed3-48a1-ab28-f7ca7227a62c)

---

### 20. google_play · 2026-07-24

> quality is too good . must buy. Thank you Myntra.

**Machine said:** Generic 'quality is good, must buy' praise, no item named.

**Your verdict:** ⬜ OK  ⬜ MISS

`play-f8ec2d0e-9070-48d6-8a81-dd1962598330` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=f8ec2d0e-9070-48d6-8a81-dd1962598330)

---

### 21. google_play · 2026-07-20

> amazing app for shopping and also the delivery boys are very good in behaviour many times i won rewards and its very beneficial for me. The quality of clothes and other product as it that shows on it.I love shopping from Myntra.

**Machine said:** Generic praise, no item mentioned.

**Your verdict:** ⬜ OK  ⬜ MISS

`play-0800762a-c8eb-4b06-b506-df0d8ea3acd3` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=0800762a-c8eb-4b06-b506-df0d8ea3acd3)

---

### 22. google_play · 2026-08-11

> myntra has always been my go to app for online shopping 🛍️ best products at reasonable prices with good quality 😀

**Machine said:** Generic praise about prices and quality

**Your verdict:** ⬜ OK  ⬜ MISS

`play-328ab6de-0228-4791-afd9-1e19b710a88d` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=328ab6de-0228-4791-afd9-1e19b710a88d)

---

### 23. google_play · 2026-04-13

> Myntra is honestly one of my favorite apps for shopping. It has a great collection of trendy clothes, shoes, and accessories from many popular brands. The app is very easy to use, and I like how quickly I can find what I need. The products are good in quality, and there are always nice discounts which make shopping more fun. Delivery is usually fast, and the whole experience feels smooth and reliable. Overall, I really enjoy shopping on Myntra and would definitely recommend it to others.

**Machine said:** Generic praise, no specific item.

**Your verdict:** ⬜ OK  ⬜ MISS

`play-808231b5-dc9f-4135-b3c0-901cdfcffc63` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=808231b5-dc9f-4135-b3c0-901cdfcffc63)

---

### 24. apple_app_store · 2023-11-23

> Poor service and poor customer support. Have been using Myntra since long but now have to say will have stop using it because the service quality has become poor. Firstly they deliver wrong product then when we request return it’s gets failed again and again. Since 2 weeks have been raising the complaint Each time new ticket is issued but no resolution yet. It’s a waste of money and most importantly time . We cannot daily open app and time in that help centre option. No option to call executive. They have lowered their standard of service and customer satisfaction. They delivery chain is also poor. Even the information mentioned in ticket raised by me on my app is of some other customer. The …[truncated]

**Machine said:** Wrong product delivered

**Your verdict:** ⬜ OK  ⬜ MISS

`apple-10615497224` · [source](https://itunes.apple.com/in/reviews/id1375400701)

---

### 25. google_play · 2026-07-20

> Extremely disappointed with Myntra. I faced two serious issues—a cancelled prepaid order for which I never received my refund, and another prepaid order that was falsely marked as delivered even though I never received it. Despite **10+ follow-ups** with customer support (ved, Javed, Ashish, sweta, Mohammed) I received nothing but false assurances and no resolution. Poor accountability, poor service, and a complete waste of the customer's time. I've lost both my money and my trust in Myntra.

**Machine said:** refund and delivery status dispute customer service complaint

**Your verdict:** ⬜ OK  ⬜ MISS

`play-1ac3ceef-6008-4883-b12e-05f29a0d3f18` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=1ac3ceef-6008-4883-b12e-05f29a0d3f18)

---

### 26. reddit · 2023-12-01

> Thanks. Got the coat from here https://www.myntra.com/topwear/dlanxa/dlanxa-double-breasted-wool-overcoat/25410734/buy Got it for around 3700 with some coupons. I'm 5'9 and got an S size.

**Machine said:** shares coat purchase link and price no hesitation

**Your verdict:** ⬜ OK  ⬜ MISS

`reddit-kbicyhv` · [source](https://reddit.com/r/IndianFashionAddicts/comments/186tgfe/tucked_or_untucked_any_other_suggestions/kbicyhv/)

---

### 27. google_play · 2026-08-17

> Poor customer support from Myntra.I had ordered for a t shirt on 08.08.2026 and done the payment.Delivery date was showing 16 -18 Aug.The seller cancelled the order by themselves on 16th August citing some technical issues.Cancelletion after waiting for 8 days is unbearable.They were showing the status as packed from the second day itself.Eventhough I got the refund,how can we order things from myntra for a pre-planned function.

**Machine said:** Seller cancelled the order

**Your verdict:** ⬜ OK  ⬜ MISS

`play-8f5efec4-4ffd-4f4b-a82d-7ddd31c5556a` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=8f5efec4-4ffd-4f4b-a82d-7ddd31c5556a)

---

### 28. google_play · 2026-06-12

> worst delivery, the app shows delivered but we didn't get any delivery and we loss our money by purchasing in myntra. Atleast they didn't confirm the order was either delivered or not. one of the worst experience

**Machine said:** marked delivered but not received; post-purchase delivery complaint

**Your verdict:** ⬜ OK  ⬜ MISS

`play-444244c1-d045-4bee-b1ad-9caad162d554` · [source](https://play.google.com/store/apps/details?id=com.myntra.android&reviewId=444244c1-d045-4bee-b1ad-9caad162d554)

---

### 29. reddit · 2024-10-25

> Where are you guys finding boots for girls 😭 I can't seem to find one. I bought one from Myntra and that shit broke the sole in my 3rd wear 🤡

**Machine said:** One-off boot sole failure, no repetition or hedging stated

**Your verdict:** ⬜ OK  ⬜ MISS

`reddit-ltpe4n7` · [source](https://reddit.com/r/IndianFashion/comments/1gbrlno/help_i_cant_decide_if_i_should_buy_this_or_not/ltpe4n7/)

---

### 30. reddit · 2025-05-14

> Found some bratty Y2K gems—Paris would approve Was hunting for some bold Y2K-style pieces that aren’t the same recycled Shein stuff and found a few that totally gave me Simple Life x festival season energy. Highlights: Sheer mesh long sleeves with tattoo prints Baby tees with the sassiest slogans Loads of Wildfox + The Ragged Priest + indie brands Pretty affordable too (bless) Sharing in case anyone else is building their main character summer wardrobe. I found them at [SpoiledBrat.co.uk](http://SpoiledBrat.co.uk) and it’s kinda a goldmine if you’re into early-2000s chaos energy. Would love to know your fave underrated fashion sites too—always on the hunt!

**Machine said:** Shares Y2K fashion shopping sources

**Your verdict:** ⬜ OK  ⬜ MISS

`reddit-msbpjnl` · [source](https://reddit.com/r/OnlineShopping/comments/1kh3b9h/where_to_buy_clothesshoesaccessories_now_ireland/msbpjnl/)

---
