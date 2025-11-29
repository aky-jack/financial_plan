def forecast_savings(PV: float, PMT: float, r_annual: float, months: int, inflation_annual: float = 0):
    r_monthly = r_annual / 12
    i_monthly = inflation_annual / 12
    values_nominal, values_real = [], []
    balance = PV
    for m in range(1, months+1):
        balance = balance * (1 + r_monthly) + PMT
        values_nominal.append(balance)
        real_balance = balance / ((1 + i_monthly) ** m)
        values_real.append(real_balance)
    return {"nominal": values_nominal, "real": values_real}