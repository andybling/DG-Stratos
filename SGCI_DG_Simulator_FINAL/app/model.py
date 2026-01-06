
# model.py
# Core causal banking engine

from parameters import *

def simulate_bank(state, decisions, macro, years):
    results = []
    encours = state["encours"]
    capital = state["capital"]

    for y in range(1, years + 1):

        # Growth impacted by macro environment
        encours *= (1 + decisions["growth"] + macro["growth_shock"])

        # PNB generation
        pnb = sum(encours * decisions["mix"][s] * SEGMENTS[s]["margin"]
                  for s in SEGMENTS)

        # Costs
        charges = BASE_COEX * pnb * (1 - decisions["cost_effort"])
        rbe = pnb - charges

        # Credit risk (macro stress impacts PD)
        risk = sum(encours * decisions["mix"][s] *
                   (SEGMENTS[s]["pd"] + macro["pd_shock"]) *
                   SEGMENTS[s]["lgd"]
                   for s in SEGMENTS)

        # Green finance benefit
        green_gain = encours * decisions["green_share"] * GREEN_BONUS

        result_net = (rbe - risk + green_gain) * (1 - TAX_RATE)

        # Capital dynamics
        rwa = encours * RWA_FACTOR
        capital += result_net
        cet1_ratio = capital / rwa

        results.append({
            "Year": y,
            "Encours FCFA": encours,
            "PNB FCFA": pnb,
            "RBE FCFA": rbe,
            "Cost of Risk FCFA": risk,
            "Net Result FCFA": result_net,
            "Capital FCFA": capital,
            "CET1": cet1_ratio
        })

    return results
