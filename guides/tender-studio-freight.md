# Tender Studio supplier comparison: when does a $9,800 quote lose?

Inside Malygin Dynamics • Procurement • Fictional exercise

A buyer receives three offers for the same parts. Offer A starts $600 below B. Freight adds $850 to A, so B ends up **$250 cheaper**. C has the lowest visible total, but its supplier has yet to confirm the scope.

| Vendor | Base USD | Freight USD | Total USD | Scope |
|---|---:|---:|---:|---|
| A | 9,800 | 850 | 10,650 | Complete |
| B | 10,400 | 0 | 10,400 | Complete |
| C | 9,000 | 200 | 9,200 | Not confirmed |

[Watch the supplier comparison in Tender Studio · 30 seconds](https://youtube.com/shorts/lhZOcC36O60)

[Open the supplier calculator and select “Load the $850 freight example”](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/supplier-quote-comparison?utm_source=github&utm_medium=guide&utm_campaign=tender-studio-freight)

## Reproduce it in Supplier comparison

Use one package called Parts, USD, seven days of lead time and the same tax basis for all offers. Leave discounts and scope allowances at zero. Set C to Not confirmed. The register shows three records, but the complete-offer ranking contains only B and A in that order.

## What question should the buyer send to C?

“Can you confirm that the quoted price covers every item in the attached parts list, including packing and delivery? Please identify any exclusions and their additional cost.”

C has $1,200 of headroom before it ties B. If the missing work costs $1,400, the total reaches $10,600 and B remains cheaper. Recheck the supplier’s written response before marking the scope complete. Price ranking alone does not approve an award.

The accompanying demonstration uses an RC3 preview. The store lists its available version separately.

[Review Tender Studio on Gumroad](https://malyginyuriy.gumroad.com/l/atvvu?utm_source=github&utm_medium=article&utm_campaign=freight_scope) · [Explore the product guide](../PRODUCTS.md)
