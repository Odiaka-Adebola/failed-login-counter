

# Failed Login Counter

A small practice script that counts failed Windows logins (Event ID 4625) per account from a CSV file, and shows accounts with 2 or more failures.

## Run it
    python3 count_failed.py

## Data
`sample.csv` is made-up data for practice.

## Why it matters
Repeated failed logins can be a sign of password guessing, so they're worth a closer look.
