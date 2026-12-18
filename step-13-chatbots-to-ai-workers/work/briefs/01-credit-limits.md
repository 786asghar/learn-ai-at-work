# Brief 1: the total of all customers' credit limits

## The brief

> From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.

## The result

**198,500.**

`copperleaf/customers.csv` has 30 rows, one per credit customer. Adding the 30 values in its `credit_limit` column gives **198,500** (the smallest limit is 2,500 and the largest is 25,000).

## The check prompt

> Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

## The check's answer

- **Only the files named:** yes. The only file read was `copperleaf/customers.csv`; the policy and the other files were not used for this answer.
- **Each figure's source:** 198,500 is the sum of `credit_limit` over the 30 rows of `copperleaf/customers.csv`. 30 is the number of rows in that file. 2,500 and 25,000 are its smallest and largest `credit_limit` values.
- **Anything a guess?** No. Every figure comes from adding the column, not from an estimate.
- **Any file changed?** No. `customers.csv` was read only; this file is the only thing written.
