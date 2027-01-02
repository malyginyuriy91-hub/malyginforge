# Bar cutting with saw kerf: why 300 mm to spare can still leave you one part short

*Inside Malygin Dynamics · A worked example for fabrication and joinery shops*

You have two usable lengths of the same profile, **2,400 mm** and **3,000 mm**. A customer sends a cut list for three parts. Your spreadsheet shows 300 mm left over after allowing for the saw blade. Can you promise the order from stock?

Try these two fictional orders separately. Start each with the same two bars. Use one 3 mm kerf per part, with end trim already deducted. Each part must come from one bar.

| Order | Finished parts (mm) | Finished length | Kerf | Stock required in total |
|---|---|---:|---:|---:|
| A | 1,697 + 1,697 + 1,697 | 5,091 mm | 9 mm | 5,100 mm |
| B | 2,097 + 1,497 + 1,497 | 5,091 mm | 9 mm | 5,100 mm |

## Order A leaves one part unfilled

Each part uses 1,700 mm including the cut. Even the longer bar cannot hold two because that would take 3,400 mm. After one part from each bar, you have 700 mm and 1,300 mm left. Neither piece can supply the third part.

The 300 mm shown in the spreadsheet is a difference between totals. No actual 300 mm offcut exists for this unfinished job.

## Order B fits both bars

| Usable bar | Allocation including kerf | Left over |
|---|---|---:|
| 2,400 mm | 2,097 + 3 | 300 mm |
| 3,000 mm | (1,497 + 3) × 2 | 0 mm |

This time you have a single 300 mm offcut. Whether to keep it depends on your minimum reusable length. The two orders have different specifications. Never change a customer's dimensions to make a layout fit.

## Verify the result in Python

This independent check tries up to eight assignments per order. Bar 0 is the 2,400 mm length and bar 1 is the 3,000 mm length. It stops when it finds a fit. Use it for this small example only. The number of assignments doubles with each additional part when there are two bars.

```python
from itertools import product

stock = (2400, 3000)
kerf = 3

def fits(parts):
    for placement in product(range(len(stock)), repeat=len(parts)):
        left = list(stock)
        for bar, part in zip(placement, parts):
            left[bar] -= part + kerf
        if min(left) >= 0:
            return placement, left
    return None

for order in [(1697, 1697, 1697), (2097, 1497, 1497)]:
    print(order, fits(order))
```

Expected output

```text
(1697, 1697, 1697) None
(2097, 1497, 1497) ((0, 1, 1), [300, 0])
```

## Check your next order

[Watch how one extra millimetre changes a cutting plan](https://www.youtube.com/shorts/VLVoVhZs1Ts). The video shows a separate single-bar example. For a two-bar job, keep a separate row for every physical bar, even when the profile and length match.

[Bar Cut & Remnant 1.0.0 for desktop browsers · US$15](https://malyginyuriy.gumroad.com/l/fhmwlg?utm_source=github&utm_medium=guide&utm_campaign=bar_cut_stock&utm_content=two_bars_01) compares two ways to allocate stock offline, starting with remnants or with new bars. It supports CSV imports and reports the remaining length on each bar. Its heuristic comparison can miss a feasible layout. The small Python check above exhausts the possible assignments when it reports no fit.

Before releasing a job, verify the actual usable lengths, profile, kerf and machine constraints. Keep any unfilled pieces visible on the work order.

[Browse the Malygin Dynamics software guide](../PRODUCTS.md)
