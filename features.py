import pandas as pd

def build_features(subscribers,recharges):
    r=recharges.copy(); r.recharge_date=pd.to_datetime(r.recharge_date)
    snap=pd.Timestamp('2026-03-31'); r=r[r.recharge_date.between('2025-10-01',snap)]
    out=subscribers.copy()
    for status,col in [('success','n_success_6m'),('failed','n_failed_6m')]:
        out[col]=out.subscriber_id.map(r[r.status.eq(status)].groupby('subscriber_id').size()).fillna(0)
    out['recency_days']=(snap-out.subscriber_id.map(r[r.status.eq('success')].groupby('subscriber_id').recharge_date.max())).dt.days
    return out
