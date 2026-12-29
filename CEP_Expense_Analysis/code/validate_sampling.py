from pathlib import Path
import numpy as np,pandas as pd,json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
days=pd.read_csv(ROOT/"data/cleaned/daily_totals.csv")
old=json.loads((ROOT/"results/results.json").read_text())
rng=np.random.default_rng(42);rows=[];fig,axes=plt.subplots(1,2,figsize=(11,4))
for ax,(key,values) in zip(axes,[("all_days",days.total_pkr.to_numpy()),("excl_one_off_days",days.loc[~days.has_one_off,"total_pkr"].to_numpy())]):
    n=3;N=len(values);idx=rng.integers(0,N,size=(201000,n))
    valid=(idx[:,0]!=idx[:,1])&(idx[:,0]!=idx[:,2])&(idx[:,1]!=idx[:,2])
    means=values[idx[valid][:200000]].mean(axis=1);mu=values.mean()
    for s in old["q3"][key]["samples"]:
        distance=abs(np.mean(s["values"])-mu)
        p=(1+np.count_nonzero(abs(means-mu)>=distance))/(len(means)+1)
        rows.append({"population":key,"sample":s["id"],"N":N,"sample_size":n,"observed_mean":np.mean(s["values"]),"population_mean":mu,"randomization_p":p,"Monte_Carlo_SE":np.sqrt(p*(1-p)/len(means)),"replicates":len(means)})
    ax.hist(means,bins=70,color="#236B8E");ax.axvline(mu,color="#C35D33",label="Population mean");ax.set_title(key.replace("_"," "));ax.set_xlabel("Sample mean, n=3 (PKR)");ax.legend()
plt.tight_layout();fig.savefig(ROOT/"results/figures/fig3b_randomization_validation.png",dpi=160);plt.close(fig)
pd.DataFrame(rows).to_csv(ROOT/"results/q3_randomization_validation.csv",index=False)
print(pd.DataFrame(rows).to_string(index=False))
