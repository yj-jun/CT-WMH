"""Generic six-domain BPF-adjusted regression. No cohort data are bundled."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
DOMAINS=['attention','language','visuospatial','verbal_memory','visual_memory','frontal_executive']

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',required=True,help='Numeric CSV with WMH_mL, eTIV_mm3, brain_volume_mm3, CL, age, sex, education and six domain columns.')
    p.add_argument('--output',required=True)
    a=p.parse_args();d=pd.read_csv(a.input)
    d['BPF']=d.brain_volume_mm3/d.eTIV_mm3
    d['WMHratio']=np.log10(d.WMH_mL*1000./d.eTIV_mm3)
    base=['WMHratio','CL','age','sex','education']
    cont=['WMHratio','CL','age','education','BPF']+DOMAINS
    if not np.isfinite(d[base+['BPF']+DOMAINS].to_numpy(float)).all():raise ValueError('Complete finite numeric data are required.')
    if (d[cont].std(ddof=1)==0).any():raise ValueError('Continuous variables must vary.')
    z=d.copy();z[cont]=(d[cont]-d[cont].mean())/d[cont].std(ddof=1)
    rows=[]
    for name,cols in [('base',base),('BPF adjusted',base+['BPF'])]:
        for domain in DOMAINS:
            fit=sm.OLS(z[domain],sm.add_constant(z[cols])).fit(cov_type='HC3')
            ci=fit.conf_int().loc['WMHratio']
            rows.append(dict(model=name,domain=domain,n=len(z),beta=fit.params.WMHratio,
                             ci_low=ci.iloc[0],ci_high=ci.iloc[1],p=fit.pvalues.WMHratio))
    r=pd.DataFrame(rows)
    for _,idx in r.groupby('model').groups.items():r.loc[idx,'q']=multipletests(r.loc[idx,'p'],method='fdr_bh')[1]
    r.to_csv(a.output,index=False)
if __name__=='__main__':main()
