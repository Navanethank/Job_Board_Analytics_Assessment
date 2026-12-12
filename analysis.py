from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.stats.proportion import confint_proportions_2indep
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'output'; OUT.mkdir(exist_ok=True)
raw=pd.read_csv(ROOT/'data/job-board-applications.csv')
d=raw.drop_duplicates().copy()
assert d.application_id.is_unique
before=d.work_mode.copy()
d.work_mode=d.work_mode.str.strip().str.lower().str.replace('-', '_', regex=False)
audit=pd.DataFrame({'check':['Raw rows','Exact duplicates removed','Work mode values standardized','Missing sources labeled Unknown','Missing replies retained','Clean rows'],'count':[len(raw),len(raw)-len(d),sum(before!=d.work_mode),d.source.isna().sum(),d.days_to_first_reply.isna().sum(),len(d)]})
d.source=d.source.fillna('Unknown'); d.applied_on=pd.to_datetime(d.applied_on,errors='raise')
assert d.applied_on.between('2026-07-01','2026-09-30').all()
assert d.steps_done.between(0,4).all() and d.stipend_inr_month.ge(0).all()
assert d.days_to_first_reply.dropna().ge(0).all()
for c in ['shortlisted','interviewed','hired']: assert d[c].isin(['yes','no']).all()
assert not ((d.hired=='yes') & (d.interviewed!='yes')).any()
assert not ((d.interviewed=='yes') & (d.shortlisted!='yes')).any()
d['hire']=d.hired.eq('yes'); d['shortlist']=d.shortlisted.eq('yes')
d['completion']=d.steps_done.eq(4).map({True:'Complete',False:'Incomplete'})
d['pay']=d.stipend_inr_month.gt(0).map({True:'Paid',False:'Unpaid'})
def rates(keys, outcome):
    t=d.groupby(keys)[outcome].agg(applications='size',successes='sum').reset_index(); t['rate_per_100']=100*t.successes/t.applications; return t
q1=rates('source','hire').sort_values('rate_per_100',ascending=False)
q1role=rates(['role_category','source'],'hire')
winners=q1role[q1role.source!='Unknown'].sort_values('rate_per_100',ascending=False).groupby('role_category').head(1).sort_values('role_category')
q2=rates('completion','shortlist')
q3=d.groupby('pay').days_to_first_reply.agg(applications='size',replies='count',mean_days='mean',median_days='median').reset_index(); q3['no_reply']=q3.applications-q3.replies; q3['no_reply_pct']=100*q3.no_reply/q3.applications
for name,t in [('cleaning_audit',audit),('source_performance',q1),('source_by_role',q1role),('role_winners',winners),('completion_shortlisting',q2),('reply_by_pay',q3)]:
    t.to_csv(OUT/f'{name}.csv',index=False,float_format='%.6f'); print(name,'\n',t.to_string(index=False),'\n')
d.drop(columns=['hire','shortlist','completion','pay']).to_csv(OUT/'cleaned_applications.csv',index=False)
a,b=q2.set_index('completion').loc[['Complete','Incomplete']].itertuples(index=False); u,p=q3.set_index('pay').loc[['Unpaid','Paid']].itertuples(index=False); ci=confint_proportions_2indep(a.successes,a.applications,b.successes,b.applications,method='newcomb'); ci2=confint_proportions_2indep(u.no_reply,u.applications,p.no_reply,p.applications,method='newcomb')
print('95% CI for shortlist difference (pp):', [round(100*v,2) for v in ci]); print('95% CI for unpaid minus paid no-reply difference (pp):',[round(100*v,2) for v in ci2])
fig,ax=plt.subplots(figsize=(8,4.6)); vals=q2.rate_per_100.tolist(); bars=ax.bar(['All 4 steps','0–3 steps'],vals,color=['#087F8C','#A5B4C5'],width=.48)
ax.set_ylim(0,60); ax.set_ylabel('Shortlisted (% of applications)'); ax.set_title('Completing all four steps is associated with\na higher shortlist rate',loc='left',fontweight='bold',pad=15); ax.spines[['top','right']].set_visible(False); ax.set_axisbelow(True); ax.grid(axis='y',alpha=.2)
for b,(_,r) in zip(bars,q2.iterrows()): ax.text(b.get_x()+b.get_width()/2,b.get_height()+1,f'{r.rate_per_100:.2f}%\n{r.successes}/{r.applications}',ha='center',fontsize=10)
fig.text(.12,.025,'July–September 2026 | Synthetic job board data | n = 1,200',fontsize=9,color='#526174'); fig.tight_layout(rect=[0,.07,1,1]); fig.savefig(OUT/'shortlist_chart.png',dpi=200); plt.close(fig)
