"""Mesin inferensi Forward Chaining dan perhitungan Certainty Factor."""

from knowledge_base import CONCLUSIONS, RULES, SYMPTOMS


def combine_cf(cf_old: float, cf_new: float) -> float:
    """Menggabungkan dua CF positif: CF1 + CF2 * (1 - CF1)."""
    if not (0.0 <= cf_old <= 1.0 and 0.0 <= cf_new <= 1.0):
        raise ValueError("Nilai CF harus berada pada rentang 0 sampai 1.")
    return round(cf_old + cf_new * (1.0 - cf_old), 4)


def run_inference(user_facts: dict[str, float]) -> dict:
    """Jalankan aturan yang terpenuhi dan urutkan kesimpulan berdasarkan CF."""
    unknown = set(user_facts) - set(SYMPTOMS)
    if unknown:
        raise ValueError(f"Kode gejala tidak dikenal: {', '.join(sorted(unknown))}")
    for code, value in user_facts.items():
        if not isinstance(value, (int, float)) or not 0.0 <= value <= 1.0:
            raise ValueError(f"Nilai CF untuk {code} harus berupa angka 0 sampai 1.")

    active_rules = []
    conclusion_cf = {}
    steps = []

    for rule in RULES:
        operator, symptom_ids = rule["conditions"]
        selected_cfs = [float(user_facts.get(sid, 0.0)) for sid in symptom_ids]

        # Forward chaining: AND aktif jika semua fakta terpenuhi; OR jika minimal satu.
        if operator == "AND":
            triggered = all(value > 0.0 for value in selected_cfs)
            agg_user_cf = min(selected_cfs) if triggered else 0.0
            agg_expr = f"min({', '.join(f'{v:.2f}' for v in selected_cfs)})"
        elif operator == "OR":
            triggered = any(value > 0.0 for value in selected_cfs)
            agg_user_cf = max(selected_cfs) if triggered else 0.0
            agg_expr = f"max({', '.join(f'{v:.2f}' for v in selected_cfs)})"
        else:
            raise ValueError(f"Operator aturan {rule['id']} tidak didukung: {operator}")

        if not triggered:
            continue

        cf_rule = round(rule["cf_expert"] * agg_user_cf, 4)
        target = rule["conclusion"]
        previous = conclusion_cf.get(target)
        if previous is None:
            total_cf = cf_rule
            combine_detail = f"CF awal = {total_cf:.4f}"
        else:
            total_cf = combine_cf(previous, cf_rule)
            combine_detail = (
                f"{previous:.4f} + {cf_rule:.4f} × (1 - {previous:.4f}) = {total_cf:.4f}"
            )
        conclusion_cf[target] = total_cf

        active_rules.append({
            "rule_id": rule["id"],
            "operator": operator,
            "condition_text": f" {operator} ".join(symptom_ids),
            "target": target,
            "target_name": CONCLUSIONS[target]["name"],
            "cf_expert": rule["cf_expert"],
            "agg_user_cf": agg_user_cf,
            "cf_rule": cf_rule,
            "combine_detail": combine_detail,
            "total_cf": total_cf,
            "desc": rule["desc"],
        })
        steps.append(
            f"**{rule['id']}** (`IF {' ' + operator + ' '.join(symptom_ids)} THEN {target}`): "
            f"CF_user = {agg_expr} = {agg_user_cf:.2f}; "
            f"CF_rule = {rule['cf_expert']:.2f} × {agg_user_cf:.2f} = **{cf_rule:.4f}**; "
            f"{combine_detail} (**{total_cf * 100:.2f}%**)."
        )

    ranked_results = sorted(
        [{
            "code": code,
            "name": CONCLUSIONS[code]["name"],
            "solution": CONCLUSIONS[code]["solution"],
            "cf": value,
            "percent": round(value * 100, 2),
        } for code, value in conclusion_cf.items()],
        key=lambda item: item["cf"],
        reverse=True,
    )
    return {"active_rules": active_rules, "steps": steps, "ranked_results": ranked_results}
