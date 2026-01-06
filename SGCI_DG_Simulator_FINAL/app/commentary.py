
# commentary.py
# DG-level explanations for each simulation

def dg_commentary(last):
    comments = []

    if last["CET1"] < 0.105:
        comments.append("⚠️ Capital ratio below regulatory comfort zone.")

    if last["Cost of Risk FCFA"] > 0.35 * last["RBE FCFA"]:
        comments.append("⚠️ Credit risk absorbs too much operating profit.")

    if last["Net Result FCFA"] > 0:
        comments.append("✅ Bank remains profitable under this scenario.")

    return comments
