# TestEcho checkout demo

[![Pytest with TestEcho](https://github.com/Shreshth114/testecho-checkout-demo/actions/workflows/testecho.yml/badge.svg?branch=main)](https://github.com/Shreshth114/testecho-checkout-demo/actions/workflows/testecho.yml)

An order of ₹500 ships free. What happens if a checkout change makes that order cost ₹40 more?

This repository uses four real pytest checks to show how [TestEcho](https://testecho-hhl9.onrender.com) tracks a bug across commits. All data is synthetic. No payments are processed.

| Order subtotal | Expected shipping |
| --- | --- |
| ₹499 | ₹40 |
| ₹500 | Free |
| ₹501 | Free |
| Negative | Reject the order |

## Run the experiment locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
```

1. Start with all four tests passing.
2. In `checkout.py`, replace `>=` with `>`. Run the suite again. Only `test_free_shipping_at_threshold` should fail.
3. Restore `>=` and rerun the tests. Repeat the mistake once, then restore the fix.

## Follow the hosted experiment

Open [GitHub Actions](https://github.com/Shreshth114/testecho-checkout-demo/actions/workflows/testecho.yml) to see the five runs. The two deliberate failures should stay red. The three other runs should pass. The test file stays unchanged throughout.

The workflow runs only after a push to the public default branch `main`. It sends results to the repository owner's TestEcho dashboard even when pytest fails. In **Failure groups**, the owner can inspect the two matching failures, open **Test history** and follow each result back to GitHub. A repeated error is evidence of recurrence. It does not by itself establish flakiness.

Local tests require no credentials. To connect a separate copy, register your own public repository in TestEcho and follow the setup instructions in **Repository settings**. Use your own upload secret.
