---
allowed-tools: Bash(python3 /Users/nguyenthinhatanh/claude-skills/currency-exchange/currency.py:*)
description: Convert currency, e.g. /exchange 100 usd to eur or /exchange usd to zar
---

Run the currency exchange script with the given arguments and display the result.

Input: $ARGUMENTS

Result: !`python3 /Users/nguyenthinhatanh/claude-skills/currency-exchange/currency.py $ARGUMENTS`

Show the exchange result clearly to the user. If there's an error, explain what currencies are supported.
