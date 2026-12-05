# LinkedIn drafts

Two versions: the short one is the post. Both are written to be published by Yazan, in the first
person, and every number matches `report/key_figures.json`.

---

## Short version (post as is, 165 words)

Everything in the Egyptian kitchen doubled. Some of it nearly tripled.

I rebuilt a household food basket from 68 months of official retail prices (CAPMAS data, published
by the WFP price database) and compared 2021 with 2025.

- A fixed 9-item monthly basket went from 480 to 1,276 EGP, +166%. Headline CPI rose 123% over the
  same window, so food ran about 19% ahead of general inflation in real terms.
- All 14 items at least doubled: processed cheese +274%, eggs +229%, lentils +222%, rice +215%.
  Fresh tomatoes rose least (+106%) but swing hardest month to month.
- Chicken alone is 29% of the increase. Chicken, eggs and milk together are 57%.

Then I pushed the same prices through three recipes. A koshary plate went from 3.3 to 9.6 EGP of
ingredients, a chicken-and-rice plate from 8.3 to 23.4.

Method: fixed basket and fixed recipes, full calendar years on both sides so seasonality cancels,
every price traceable to the source file. Code, data and charts are on GitHub.

What is the item you have quietly stopped buying?

---

## Long version (if you want the full write-up)

Everything in the Egyptian kitchen doubled. Some of it nearly tripled.

Most inflation coverage stops at one number. I wanted to know what that number does to a specific
kitchen, so I rebuilt a food basket from scratch: 68 months of official retail prices (CAPMAS data,
published through the WFP price database), 14 items with a complete series from January 2021 to
September 2026.

What came out:

- **The basket tripled, then eased.** A fixed 9-item monthly basket cost 480 EGP in 2021 and 1,276
  EGP in 2025, +166%. Over the same window headline CPI rose 123%, so in real terms food ran about
  19% ahead of general inflation.
- **It was not a few outliers.** The median item rose +199%. All 14 at least doubled, and 12 of 14
  beat headline inflation.
- **Packaged staples led.** Processed cheese +274%, eggs +229%, lentils +222%, pasta +220%, rice
  +215%. Fresh tomatoes rose the least (+106%) and are by far the most volatile series in the sample.
- **Three items carry the bill.** Chicken is 29% of the extra monthly spend on its own; chicken,
  eggs and milk together are 57%.
- **The plate follows the shelf.** Pricing three everyday plates from the same series: koshary 3.3 to
  9.6 EGP of ingredients (+195%), chicken and rice 8.3 to 23.4 (+184%), foul medames 6.4 to 16.1
  (+153%).
- **Where it stands now.** Basket cost is +9% year on year as of September 2026, against a peak of
  +87% in February 2023, and 10% below its May 2026 peak. Still nearly three times the 2021 level.

The honest caveats: quantities in the basket and the recipes are my assumptions, held constant, so
the index measures a price path rather than household spending; April 2026 is missing from the
source; onions, garlic, potatoes and beef stop in October 2022 in the source and are left out rather
than guessed. Nothing here claims a cause, only prices.

Code, data, six charts and the two-page report are on GitHub.

What is the item you have quietly stopped buying?
