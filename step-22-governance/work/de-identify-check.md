# De-identification check: customers-for-analysis.csv

Made from `copperleaf/customers.csv` for Rosa's payment-behaviour analysis. The original is unchanged; this is a separate copy in `work/de-identified/`.

## What was removed, and why

The analysis needs the customer's account number and its factors, not who the customer is.

| Column | Kept or removed | Why |
| --- | --- | --- |
| `customer_id` | Kept | The customer's account number. It is what invoices carry, so it joins the data without naming anyone. |
| `type` | Kept | A factor in the analysis: payment behaviour by kind of customer. |
| `credit_limit` | Kept | A factor: behaviour against the limit. |
| `payment_terms_days` | Kept | A factor: behaviour against the terms. |
| `account_status` | Kept | A factor: active, or under review. |
| `name` | Removed | A company name points to exactly one business. The analysis does not need it, and `customer_id` stands for it. |
| `contact_role` | Removed | A contact detail, not needed to study payment behaviour. |
| `contact_email` | Removed | A contact detail. Policy 10.2 says contact names are removed or replaced with the customer's account number before data is shared with an AI tool, unless the tool is one the Owner approved for that data - and this project is not approved for it. |

Policy 10.2 also says bank details are never uploaded to an AI tool. `customers.csv` holds none; if it ever did, they would not be copied here at all.

## Can the analysis still be done with customer_id alone?

Yes, for everything joined on the invoices. `invoices.csv` carries `customer_id`, so days late, the aging, exposure against the limit, and behaviour by type, terms and status all still work - the file keeps those three factors next to the id.

One caveat: `payments-week-44.csv` identifies a customer only by `payer_name`, with no `customer_id`. If the analysis needs the raw payments, match them to customers inside Copperleaf's own files first, and bring in only the matched, id-level result. Do not add the names back to this file to make the join easier.

What is lost is reading one row and knowing who it is. That is the point: a question about one customer is answered by a person at Copperleaf, from the original list.

## Is it anonymous? No

It is de-identified, not anonymous (10.2). `customer_id` points back to one customer through the original list, and the remaining columns can single one out: C001 is the only "Hotel group" with a 25,000 limit and "Active - under review". So it stays confidential - it goes only into the approved project, and the linking list stays outside the AI tool.

## How it was checked

- 30 rows in, 30 rows out; the same `customer_id`s, C001 to C030, in the same order.
- The new file has exactly five columns, and its content equals the original with the three columns cut, compared by code, not by eye.
- Searches (the Ctrl+F check) for `@`, `Harbourline` and `Westgate` find none of them in the new file, and both names are still in `customers.csv`. Git shows no change to the original.
