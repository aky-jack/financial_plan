def amortization_schedule(balance: float, apr: float, payment: float, months: int = 120):
    """Return monthly balances until debt is paid off or months exhausted."""
    r_monthly = apr / 12
    schedule = []
    for m in range(1, months+1):
        interest = balance * r_monthly
        balance = balance + interest - payment
        if balance < 0:
            balance = 0
        schedule.append({"month": m, "balance": round(balance, 2)})
        if balance == 0:
            break
    return schedule

def simulate_snowball(debts: list, extra_payment: float = 0):
    """Pay smallest balance first, then roll freed payments into next debt."""
    debts = sorted(debts, key=lambda d: d["balance"])
    results = {}
    for debt in debts:
        schedule = amortization_schedule(debt["balance"], debt["apr"], debt["min_payment"] + extra_payment)
        results[debt["name"]] = schedule
    return results

def simulate_avalanche(debts: list, extra_payment: float = 0):
    """Pay highest APR first, then roll freed payments into next debt."""
    debts = sorted(debts, key=lambda d: d["apr"], reverse=True)
    results = {}
    for debt in debts:
        schedule = amortization_schedule(debt["balance"], debt["apr"], debt["min_payment"] + extra_payment)
        results[debt["name"]] = schedule
    return results