# Which client pays faster when invoices are paid in instalments?

*Inside Malygin Dynamics · 31 December 2026 · Fictional example in AED*

Both clients received a 4,800 invoice on 10 December, due on 28 December. Client A paid in full on day 17. Client B finished on day 23. Yet Client B delivered cash slightly sooner on average. The difference comes from the size of the first payment.

| Client | Receipt date | Amount | Days since issue | Amount × days |
|---|---|---:|---:|---:|
| A | 27 Dec 2026 | 4,800 | 17 | 81,600 |
| B | 24 Dec 2026 | 3,300 | 14 | 46,200 |
| B | 2 Jan 2027 | 1,500 | 23 | 34,500 |

**For collections**, A settled first. On 31 December, B still owed 1,500, three days overdue. B settled five days after the due date.

**For cash timing**, divide the sum of amount × days by the amount received. A averaged 17 days. B averaged 80,700 ÷ 4,800 = **16.81 days**. Averaging B’s two dates equally gives 18.5 days and reverses the ranking.

## Try the comparison in Excel

Paste this tab-separated example into A1 of a blank sheet. The day counts use elapsed calendar days from the issue date. Use a semicolon instead of a comma in formulas if your Excel locale requires it.

```text
Client	Amount	Days
A	4800	17
B	3300	14
B	1500	23
```

| Test | Excel formula | Expected |
|---|---|---:|
| A’s average | `=C2` | 17 |
| B’s weighted average | `=SUMPRODUCT(B3:B4,C3:C4)/SUM(B3:B4)` | 16.8125 |
| B’s unpaid balance on 31 December, day 21 | `=4800-SUMIF(C3:C4,"<=21",B3:B4)` | 1,500 |

Change B’s final payment from day 23 to day 24. The December balance stays at 1,500, but the weighted average rises to 17.125 days. A now wins both comparisons.

For a real client review, compare settled invoices on the same terms and report unpaid invoices separately. A client who pays a small deposit promptly and leaves the rest outstanding can look unusually fast if you average only receipts.

## Check the underlying records

[Watch the second-payment demonstration on YouTube](https://www.youtube.com/shorts/mdmRIGVfqt0). In Malygin Dynamics Freelancer Invoice & Payment Tracker, record the invoice once, add each payment separately and compare the balances on 31 December and 2 January. The weighted timing calculation above is a separate Excel exercise.

[Review Freelancer Invoice & Payment Tracker on Gumroad · $15](https://malyginyuriy.gumroad.com/l/dqlvjj?utm_source=github&utm_medium=organic&utm_campaign=payment_timing&utm_content=two_clients_31dec) · Early release v0.1 for desktop browsers. Use one currency and keep a JSON backup of local records.
