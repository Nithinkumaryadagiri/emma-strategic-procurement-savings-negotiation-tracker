import json, random
def generate(n=60, seed=42):
    rng=random.Random(seed); rows=[]
    for i in range(n):
        baseline=round(rng.uniform(20,90),2); volume=rng.choice([1000,2500,5000,10000])
        negotiated=round(baseline*rng.uniform(0.88,1.01),2)
        rows.append({"initiative":f"INIT-{i+1:03d}","category":rng.choice(["foam","fabric","springs","packaging","freight"]),
          "baseline":baseline,"negotiated":negotiated,"volume":volume,
          "status":rng.choice(["realised","agreed","pipeline"]),"confidence":round(rng.uniform(0.35,0.95),2),
          "effort":rng.randint(1,5)})
    return rows
def savings_summary(rows):
    realised=sum((r["baseline"]-r["negotiated"])*r["volume"] for r in rows if r["status"]=="realised")
    pipeline=sum(max(0,r["baseline"]-r["negotiated"])*r["volume"]*r["confidence"] for r in rows if r["status"]!="realised")
    return {"realised_savings_eur":round(realised,2),"risk_adjusted_pipeline_eur":round(pipeline,2),
            "initiatives":len(rows)}
def negotiation_scenario(baseline=50.0, volume=5000, volume_discount=0.04, term_discount=0.02, payment_cost=0.01):
    price=baseline*(1-volume_discount-term_discount+payment_cost)
    return {"scenario_price":round(price,2),"annual_saving_eur":round((baseline-price)*volume,2),
            "walk_away_price":round(baseline*0.97,2)}
def prioritise(rows):
    ranked=sorted(rows,key=lambda r:(max(0,r["baseline"]-r["negotiated"])*r["volume"]*r["confidence"]/r["effort"]),reverse=True)
    return [{"initiative":r["initiative"],"category":r["category"],"status":r["status"]} for r in ranked[:5]]
def run():
    rows=generate(); return {"summary":savings_summary(rows),"scenario":negotiation_scenario(),"top_priorities":prioritise(rows)}
if __name__=="__main__": print(json.dumps(run(),indent=2))
