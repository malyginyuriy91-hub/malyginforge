# Why stock on hand can overstate what you can deliver

Inside Malygin Dynamics · Three fictional checks for production and dispatch

A purchasing decision can change when one module is already built, a truck arrives a day later or a cut gets one millimetre longer. Try each example before changing the order quantity.

## Assembly Kit Capacity — should we order another clip?

Each kit takes two modules and one loose clip. Each module takes three clips. With 20 loose clips and no modules in stock, a three-kit order needs 21 clips. You are one short.

Now check the subassembly bin. One ready module brings the number of modules still to build down to five. Demand falls to 5 × 3 + 3 = 18 clips. You can ship three kits and retain two loose clips, assuming everything else is available.

[Watch the 30-second assembly demo](https://youtube.com/shorts/FFfTidrfJqs) to see the build limit change from two kits to three.

[Try one ready module](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/assembly-kit-capacity?utm_source=github&utm_medium=guide&utm_campaign=production_checks&utm_content=aarsqz). Count the clips inside the finished module only once.

## Shelf Life at Receipt — can a one-day delay erase the pick list?

A customer orders eight units and requires seven calendar days remaining on receipt. On January 10, a lot expiring January 16 misses the rule. Six units expiring January 17 qualify exactly. The warehouse has two units left to source.

[Watch the receipt-date demo](https://youtube.com/shorts/ee-47ara16w) and check which lot drops off the pick list when the truck arrives a day later.

[Move receipt to January 11](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/shelf-life-at-receipt?utm_source=github&utm_medium=guide&utm_campaign=production_checks&utm_content=gqfhqh). All eight units are now short. Verify the receiving site's date convention and check other lots before promising the order.

## Bar Cut & Remnant — does the second piece fit?

A 6,000 mm usable bar must yield two 2,997 mm pieces. With one 3 mm kerf per piece, the plan uses exactly 6,000 mm. Increase the piece length by 1 mm and the plan needs 6,002 mm.

[Change the cut length](https://malygin-dynamics-store.pale-amber-7944.chatgpt.site/bar-cut-kerf?utm_source=github&utm_medium=guide&utm_campaign=production_checks&utm_content=fhmwlg). Confirm the actual trim and cutting sequence before releasing the job.

## What to record in the handover

Write down the limiting input, who confirmed it and when it was last checked. A physical count, a confirmed arrival date and a measured kerf answer different questions. Recalculate only after updating the relevant input.

[Explore Malygin Dynamics software by task](../PRODUCTS.md)
