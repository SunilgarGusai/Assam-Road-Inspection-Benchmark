"""Aggregate-result reproducibility check, standard library only. Not raw-data/model rerun."""
import csv,hashlib,pathlib,statistics,json,math
ROOT=pathlib.Path(__file__).resolve().parents[1];D=ROOT/"results/historical-v2"
def read(name):return list(csv.DictReader((D/name).open(encoding="utf-8",newline="")))
def num(r,k):return float(r[k])
def mean(rows,k):return statistics.fmean(num(r,k) for r in rows)
def close(a,b,tol=1e-10):assert math.isclose(a,b,rel_tol=0,abs_tol=tol),(a,b)
with (ROOT/"STAGING_MANIFEST.csv").open(encoding="utf-8",newline="") as f:manifest=list(csv.DictReader(f))
for r in manifest:
 p=(ROOT/r["path"]).resolve();assert p.is_relative_to(ROOT) and p.is_file()
 assert hashlib.sha256(p.read_bytes()).hexdigest()==r["sha256"] and p.stat().st_size==int(r["bytes"])
assert {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p.name!="STAGING_MANIFEST.csv" and ".git" not in p.relative_to(ROOT).parts}=={r["path"] for r in manifest}
r=read("target_fixed_score_target_metrics.csv");assert len(r)==480
s=read("target_target_feature_reversal.csv");assert len(s)==36
for x in s:
 for typ in ("static","combined"):
  g=[z for z in r if z["regime"]==x["regime"] and z["evaluation_target"]==x["target"] and z["model"]==x["family"]+"_"+typ];close(mean(g,"ap"),num(x,typ))
 close(num(x,"combined")-num(x,"static"),num(x,"delta"));assert (num(x,"delta")>0)==(x["regime"]=="spatial_5km")
for prefix in ("","et_","mlp_"):
 a=read(prefix+"control_fold_metrics.csv");b=read(prefix+"control_summary.csv");assert len(a)==90
 for z in b:
  g=[x for x in a if x["features"]==z["features"]]
  close(mean([x for x in g if x["kind"]=="matched"],"ap"),num(z,"matched_mean"))
  for buf in (0,1000):close(mean([x for x in g if x["fold"].endswith(f"buffer{buf}m")],"ap"),num(z,f"spatial_{buf}m"))
  if z["features"]=="static":assert num(z,"ordinary")>num(z,"matched_mean")>num(z,"purged")
a=read("rain_permutation_control_fold_metrics.csv");assert len(a)==80
for z in read("rain_permutation_control_summary.csv"):close(mean([x for x in a if x["kind"]==z["regime"] and x["features"]==z["features"]],"ap"),num(z,"permuted_mean"))
a=read("calibration_paired_baseline_metrics.csv");assert len(a)==72
c=[z for z in a if z["method"]=="calibrated"];base=[z for z in a if z["method"]=="calibration_prevalence"]
assert len(c)==len(base)==18 and sum(num(z,"skill_vs_calibration")>1e-12 for z in c)==7
close(mean(c,"brier"),.01864455,5e-8);close(mean(base,"brier"),.01857952,5e-8)
b=read("matched_lp_matched_lp_comparisons.csv");assert len(b)==84 and all(int(r["solver_status"])==0 for r in b)
for r in b:close(num(r,"robust_realized_worst")-num(r,"realized_worst"),num(r,"robust_minus_scalar_worst"))
n=[r for r in b if r["method"]=="nominal_risk"];assert len(n)==42
close(mean(n,"robust_minus_scalar_worst"),-.0008592007256218897);assert sum(num(r,"robust_minus_scalar_worst")>1e-12 for r in n)==24
o=read("oracle_oracle_bounds.csv");assert len(o)==18 and sum(r["mode"]=="all_positive_feasible" for r in o)==14
q=read("oracle_policy_regret_intervals.csv");assert len(q)==126
for r in q:
 close(num(r,"regret_lower"),max(0,num(r,"oracle_lower")-num(r,"capture")));close(num(r,"regret_upper"),max(0,num(r,"oracle_upper")-num(r,"capture")))
rob=[r for r in q if r["method"]=="robust"];close(mean(rob,"capture"),.2037789738072066)
t=read("tuning_outer_weighting_tuning_metrics.csv");assert len(t)==36
for z in read("tuning_outer_macro_summary.csv"):close(mean([r for r in t if all(r[k]==z[k] for k in ("family","mode","features"))],"ap"),num(z,"ap"))
a=read("baseline_baseline_outcomes.csv");assert len(a)==414
for z in read("baseline_random_seed_ranges.csv"):
 g=[r for r in a if r["fold"]==z["fold"] and float(r["budget"])==float(z["budget"]) and r["method"].startswith("random_")];assert len(g)==20
 close(mean(g,"realized_worst"),num(z,"mean"));close(min(num(r,"realized_worst") for r in g),num(z,"min"));close(max(num(r,"realized_worst") for r in g),num(z,"max"))
print(json.dumps({"status":"PASS_AGGREGATE_REPRODUCIBILITY","manifest_files":len(manifest),"csv_tables":len(list(D.glob("*.csv"))),"verified_reversal_contrasts":36,"matched_lp_comparisons":84,"oracle_comparisons":126,"structural_random_selections":414,"scope":"aggregate arithmetic and file integrity only; not raw inputs, model retraining, or physical validation"},indent=2))
