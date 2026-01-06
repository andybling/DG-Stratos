
# parameters.py
# All structural assumptions are centralized here for auditability

TAX_RATE = 0.30
BASE_COEX = 0.47

# Basel-like capital assumptions (simplified but explainable)
RWA_FACTOR = 0.75
MIN_CET1 = 0.105

SEGMENTS = {
    "Retail": {"margin": 0.065, "pd": 0.035, "lgd": 0.45, "carbon": 0.25},
    "PME": {"margin": 0.085, "pd": 0.06, "lgd": 0.50, "carbon": 0.55},
    "Corporate": {"margin": 0.055, "pd": 0.025, "lgd": 0.40, "carbon": 0.85},
}

GREEN_BONUS = 0.01
