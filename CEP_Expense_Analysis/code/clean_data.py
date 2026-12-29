import pandas as pd, numpy as np, sys
from scipy import stats
src=sys.argv[1]; out=sys.argv[2]
df=pd.read_csv(src,encoding='utf-8-sig')
df['date']=pd.to_datetime(df['date'])
n0=len(df)
# --- Issue 2: flag one-off major items (kept, not deleted)
df['is_one_off']=df.expense_type.isin(['Laptop','Semester fee'])
# --- Issue 3: log transform for skewed analysis
df['log_amount']=np.log(df.amount_pkr).round(4)
# --- Issue 1: provenance made explicit
df['data_basis']='Self-estimated (reconstructed from memory/routine)'
df['weekday']=df.date.dt.day_name(); df['year']=df.date.dt.year
df['academic_year_sem']=np.where(df.date.dt.month.isin([9,10,11,12,1]),'Fall-term','Spring-term')
df.drop(columns='academic_year_sem',inplace=True)
df.to_csv(f'{out}/expenses_clean.csv',index=False)
# --- Issue 4: daily totals tables
daily=df.groupby('date').agg(total_pkr=('amount_pkr','sum'),n_records=('id','count')).reset_index()
reg=df[~df.is_one_off].groupby('date').amount_pkr.sum().rename('routine_total_pkr')
daily=daily.merge(reg,on='date',how='left').fillna({'routine_total_pkr':0})
daily['has_one_off']=daily.total_pkr!=daily.routine_total_pkr
daily.to_csv(f'{out}/daily_totals.csv',index=False)
# --- Issue 6: commute pairs
inb=df[df.trip_purpose=='To university'][['date','amount_pkr','commute_minutes']].rename(columns={'amount_pkr':'inbound_fare'})
ret=df[df.trip_purpose=='Return home'][['date','amount_pkr']].rename(columns={'amount_pkr':'return_fare'})
c=inb.merge(ret,on='date',how='left')
c['roundtrip_fare']=c.inbound_fare+c.return_fare
c['rickshaw_same_day']=c.date.isin(df[df['mode']=='Rickshaw'].date)
c['fare_per_min']=(c.inbound_fare/c.commute_minutes).round(3)
c.to_csv(f'{out}/commute_pairs.csv',index=False)
# --- Checks
chk={}
chk['rows']=(n0,len(df)); chk['commute_pairs']=len(c); chk['paired_complete']=int(c.return_fare.notna().sum())
chk['calendar_days']=(df.date.max()-df.date.min()).days+1; chk['days_recorded']=df.date.nunique()
alld=pd.date_range(df.date.min(),df.date.max()); miss=alld.difference(df.date.unique())
gaps=pd.Series(miss).diff().ne(pd.Timedelta('1D')).cumsum(); g=pd.Series(miss).groupby(gaps.values).agg(['min','max','count'])
print(chk); print('longest gaps\n',g.sort_values('count',ascending=False).head(8))
print('missing weekdays Mon-Fri:',(miss.dayofweek<5).sum(),' weekends:',(miss.dayofweek>=5).sum())
for lab,sub in [('all',df),('excl one-offs',df[~df.is_one_off])]:
    print('\n',lab); print(sub.groupby('category').amount_pkr.agg(['count','mean','std','min','max','median']).round(1).assign(skew=sub.groupby('category').amount_pkr.apply(stats.skew).round(2)))
print('\nShapiro p, log-amount per category')
for k,s in df.groupby('category'): print(k, '%.2e'%stats.shapiro(s.log_amount).pvalue, 'skew_log',round(stats.skew(s.log_amount),2))
print('\ncommute r (inbound fare):',stats.pearsonr(c.commute_minutes,c.inbound_fare))
print('commute r (round trip):',stats.pearsonr(c.commute_minutes,c.roundtrip_fare))
print('fare step values mod 5:',(df[df.category=="Transportation"].amount_pkr%5).value_counts().to_dict())
print('daily skew all vs routine:',round(stats.skew(daily.total_pkr),2),round(stats.skew(daily.routine_total_pkr[daily.routine_total_pkr>0]),2))
print(daily.groupby('has_one_off').total_pkr.describe().round(0))
