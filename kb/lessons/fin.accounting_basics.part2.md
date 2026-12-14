---
id: lesson.fin_accounting_basics.part2
topic: fin.accounting_basics
part: 2
title: "Double-entry bookkeeping: debits, credits and the trial balance"
est_minutes: 40
sources:
  - https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements
---

## Learn
In part 1 every transaction changed the equation in two places, and it always balanced. **Double-entry
bookkeeping** is just the formal way of writing that down: every transaction is recorded in at least two
**accounts**, and the two sides are always equal.

### Accounts and T-accounts
An **account** is one running list for one item: Cash, Equipment, Loan, Revenue, Rent expense. On paper
each is drawn as a **T-account**: a big letter T with the account name on top, the left side called
**debit** (Dr) and the right side called **credit** (Cr).

Forget the everyday meanings. Here **debit just means left** and **credit just means right**. Your bank
says it "credits" your account when it adds money because, on *the bank's* books, your deposit is money
it owes you, a liability.

### Which side increases which account
| Account type | Increase with a | Decrease with a | Normal balance |
| --- | --- | --- | --- |
| Assets | Debit | Credit | Debit |
| Expenses | Debit | Credit | Debit |
| Liabilities | Credit | Debit | Credit |
| Equity (owner's capital) | Credit | Debit | Credit |
| Revenue | Credit | Debit | Credit |

A memory aid: **DEA-LER**. **D**ividends (owner withdrawals), **E**xpenses and **A**ssets go up on the
debit side; **L**iabilities, **E**quity and **R**evenue go up on the credit side.

Why expenses are debits: they reduce equity, and equity's decrease side is the debit side. Revenue
increases equity, so it sits on the credit side.

### Journal entries
A transaction is first written in the **journal**, in date order: the debited account(s) first, then the
credited account(s), indented. **Total debits must equal total credits** in every entry. Then each line is
copied (**posted**) to its account.

### The trial balance
At the end of a period you list every account's balance in a debit column or a credit column. If the
two columns are equal, the books are mechanically in balance. It won't catch everything: an entry posted
to the wrong account, or left out entirely, still balances.

**Analogy (security):** double entry is an integrity check built into the data. Every event is logged
twice, from both sides, and the two logs must reconcile, like matching the firewall log to the server
log for the same connection. When the totals don't tie, you have an error or tampering to investigate.
The journal is the append-only audit log: you don't erase a mistake, you post a correcting entry.

## Example: Sam's March, in debits and credits
The same seven transactions from part 1, as journal entries:

| # | Debit | Credit | Amount |
| --- | --- | --- | --- |
| 1 | Cash | Owner's capital | $5,000 |
| 2 | Cash | Loan payable | $2,000 |
| 3 | Equipment | Cash | $3,000 |
| 4 | Supplies | Accounts payable | $400 |
| 5 | Cash | Service revenue | $1,500 |
| 6 | Accounts receivable | Service revenue | $800 |
| 7 | Rent expense | Cash | $600 |

**Cash T-account:** debits 5,000 + 2,000 + 1,500 = 8,500; credits 3,000 + 600 = 3,600; balance
**$4,900 debit** (matches part 1).

**Trial balance, March 31:**

| Account | Debit | Credit |
| --- | --- | --- |
| Cash | 4,900 | |
| Accounts receivable | 800 | |
| Supplies | 400 | |
| Equipment | 3,000 | |
| Rent expense | 600 | |
| Loan payable | | 2,000 |
| Accounts payable | | 400 |
| Owner's capital | | 5,000 |
| Service revenue | | 2,300 |
| **Totals** | **9,700** | **9,700** |

The totals match. Notice the total is $9,700, not the $9,100 of assets: the trial balance lists revenue and
expense accounts separately, before they're closed into equity. Revenue $2,300 − rent $600 = the $1,700
net income from part 1.

## Practice
1. Which side increases a liability account?
2. Write the entry when a business pays $400 of accounts payable in cash.
3. A client pays $800 they owed on an invoice. Which account is debited and which is credited?
4. Is Rent expense normally a debit or a credit balance?
5. A trial balance shows debits of $15,200 and credits of $14,800. What's the difference, and what does it tell you?
6. A $250 sale was never recorded at all. Will the trial balance catch it?

*Answers:* credit · debit Accounts payable $400, credit Cash $400 · debit Cash, credit Accounts receivable · debit · $400; an error somewhere, because debits and credits must be equal · no, leaving out a whole entry keeps both sides equal.

## Apply it
Make a spreadsheet with columns Date, Account, Debit, Credit. Record five real transactions from your own
last month as if your household were a business (pay deposit: debit Cash, credit Salary revenue; grocery
run: debit Food expense, credit Cash or credit Card payable). Add a SUM under Debit and under Credit and
confirm they match. Then make a second sheet that totals each account: that's your trial balance.

## Bridges
The cash flow statement in the SEC's beginners' guide is built from these same accounts, sorted into
operating, investing and financing cash. Payment systems (fin.payments_rails) are double-entry ledgers at
huge scale, and reconciling ledgers is one of the core controls auditors test in fin.compliance.

## Summary
- Every transaction hits at least two accounts with equal debits and credits.
- Debit = left, credit = right. Assets and expenses rise with debits; liabilities, equity and revenue rise with credits (DEA-LER).
- The journal records entries in date order; posting copies them into each account.
- A trial balance checks that total debits equal total credits, but can't catch omissions or wrong-account postings.
- Mistakes are fixed with correcting entries, never by erasing, like an append-only log.
