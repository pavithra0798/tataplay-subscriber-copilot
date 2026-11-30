from pathlib import Path
import sqlite3
import pandas as pd


def main():
    raw = Path('data/raw')
    clean = Path('data/clean'); clean.mkdir(parents=True, exist_ok=True)
    s, r, p = [pd.read_csv(raw / (name+'.csv')) for name in ('subscribers','recharges','plans')]
    for name, df in [('subscribers',s),('recharges',r)]:
        print(name, df.shape, 'duplicates', df.duplicated().sum())
        print(pd.DataFrame({'dtype':df.dtypes,'missing':df.isna().sum(),'percent':df.isna().mean()*100}))
    s=s.drop_duplicates().copy()
    aliases={'bangalore':'bengaluru','bombay':'mumbai','madras':'chennai','calcutta':'kolkata','new delhi':'delhi','hyd':'hyderabad'}
    s.city=s.city.str.strip().str.lower().replace(aliases).str.title()
    s.auto_renew=s.auto_renew.str.lower().map({'yes':'Yes','y':'Yes','no':'No','n':'No'})
    s.loc[~s.age.between(10,100),'age']=float('nan')
    r=r.drop_duplicates(); r=r[r.subscriber_id.isin(s.subscriber_id)].copy()
    r.status=r.status.str.lower()
    amount=pd.to_numeric(r.amount_inr,errors='coerce'); print('rebuilt',amount.isna().sum())
    r.amount_inr=amount.fillna(r.subscriber_id.map(s.set_index('subscriber_id').monthly_recharge_inr))
    r.recharge_date=pd.to_datetime(r.recharge_date).dt.strftime('%Y-%m-%d')
    with sqlite3.connect('data/tataplay.db') as db:
        for name,df in [('subscribers',s),('recharges',r),('plans',p)]:
            df.to_csv(clean/(name+'.csv'),index=False); df.to_sql(name,db,index=False,if_exists='replace')
        for q in Path('sql/queries.sql').read_text().split(';'):
            if q.strip(): print(pd.read_sql_query(q,db).to_string(index=False))
    print(s.city.value_counts(),s.auto_renew.value_counts(),r.status.value_counts())

if __name__=='__main__': main()
