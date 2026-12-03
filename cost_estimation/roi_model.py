"""ROI model (client perspective) and provider economics. Pricing decided on 3 Dec 2026.
Entry offer: first file free + 30-min call; per file EUR 10; 10-file bundle EUR 85; Plan Despacho EUR 89/month
(20 files, EUR 5 extra); Plan Volumen EUR 249/month (60 files, EUR 4 extra). Personal support included
(1.5 h/month Despacho, 3 h Volumen; EUR 35/h beyond). The service is hosted by the consultant (EU servers)."""
RATE, CASES, REALISATION, INTERNAL = 90, 21, 0.5, 30 * 90
SAVED_H = {"conservative": 1.3, "central": 1.85, "optimistic": 2.4}
PLAN, INCLUDED, EXTRA = 89, 20, 5
VAR = 0.25            # EUR per file: AI (~USD 0.10 per run at 2027 Flash prices, run twice) + OCR margin
FIX_Y1, FIX_Y2 = 224, 365   # flat-rate self-employed fee + server/tools + accountant + liability insurance (estimates)

def fee(cases):
    return PLAN + max(0, cases - INCLUDED) * EXTRA

def firm(saved_h, cases=CASES, realisation=REALISATION):
    """Month 1 = first free file + set-up (no fee); savings from month 3 (shadow pilot first)."""
    ben, f = saved_h * cases * RATE * realisation, fee(cases)
    cum, be, B, C, out = -INTERNAL, None, 0, INTERNAL, {}
    for m in range(1, 37):
        b, c = (ben if m >= 3 else 0), (f if m >= 2 else 0)
        cum += b - c; B += b; C += c
        if be is None and cum >= 0:
            be = m
        if m in (12, 36):
            out[f"m{m}"] = dict(benefit=round(B), cost=round(C), roi=round(100 * (B - C) / C))
    return dict(monthly_fee=f, monthly_benefit=round(ben), breakeven_month=be, **out)

RAMP = {3: 1, 4: 2, 5: 3, 6: 4, 7: 5, 8: 6, 9: 7, 10: 8, 11: 9, 12: 10}   # Plan Despacho clients (hypothesis)
def provider(new_price=109):
    """Months 1-2 building (no revenue, no self-employed fee yet). First 10 clients = founders (EUR 89 locked 12 m);
    later clients at the reviewed price. Pay-per-use clients: 1 more every 2 months, 5 files each."""
    cash, hours, rows = 0, 0, []
    for m in range(1, 25):
        if m < 3:
            continue
        n = RAMP.get(m, min(10 + (m - 12), 20)); payg = (m - 3) // 2
        rev = min(n, 10) * fee(CASES) + max(0, n - 10) * (new_price + EXTRA) + payg * 50
        net = rev - (n * CASES + payg * 5) * VAR - (FIX_Y1 if m < 15 else FIX_Y2)
        h = n * 1.5 + payg * 0.3 + 4
        cash += net; hours += h
        if m in (6, 12, 18, 24):
            rows.append(dict(month=m, clients=n, revenue=round(rev), net=round(net), cumulative=round(cash), hours=round(h, 1)))
    return rows

BUILD_HOURS = {"PDF/OCR": (14, 28), "Holidays + part-time": (5, 10), "Deadlines to calendar (.ics)": (1, 2), "Hosting + accounts": (20, 40), "Real-file test": (20, 40), "Paperwork": (5, 10),
               "Email-forward intake": (15, 25), "Verified timeline": (12, 22)}

if __name__ == "__main__":
    for k, h in SAVED_H.items():
        print(k, firm(h))
    print("12 cases", firm(1.85, cases=12)); print("worst", firm(1.3, cases=12, realisation=0.25))
    for r in provider(): print(r)
    print("build hours", sum(a for a, b in BUILD_HOURS.values()), "-", sum(b for a, b in BUILD_HOURS.values()))
