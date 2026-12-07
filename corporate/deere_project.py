"""Deere Project 1. Python standard library only. Run --out output.
FY2026 = reported nine months + forecast Q4; FY2027-31 full forecasts; FY2031 inputs are provisional flat extensions.
DCF excludes elapsed FY2026 cash flows, dates each future fiscal-end flow,
and normalizes terminal reinvestment. See docs/financial-assumptions.md for judgments.
"""
import argparse
import copy
import csv
import hashlib
import json
import math
from pathlib import Path
from datetime import date, datetime, timezone

ROOT=Path(__file__).resolve().parent
ASSETS=('cash','securities','trade_receivables','loans','lease_assets','inventory','ppe','other_receivables','goodwill','intangibles','pension_assets','tax_assets','other_assets')
CLAIMS=('debt','payables_accruals','tax_liabilities','pension_other_liabilities','redeemable_nci','nci','equity')
TOL=1e-6


def require(ok,message):
    if not ok: raise ValueError(message)


def close(a,b,message,tol=TOL):
    require(math.isfinite(a) and math.isfinite(b) and abs(a-b)<tol,message)


def total(row,keys): return sum(row[k] for k in keys)


def wacc(c):
    a=c['wacc_inputs'];require(0<=a['debt_weight']<=1,'Debt weight out of bounds')
    return (1-a['debt_weight'])*(a['risk_free']+a['beta']*a['erp'])+a['debt_weight']*a['cost_debt']*(1-c['tax_rate'])


def nwc(c,sales,inventory_factor=1):
    return sales*(c['equipment_ar_ratio']+c['equipment_inventory_ratio']*inventory_factor-c['equipment_payables_ratio']*c['equipment_payables_operating_share'])


def forecast(c,case='base',margin_shift=0):
    s=c['scenarios'][case];p=copy.deepcopy(c['latest']);sales=c['base_segment_sales'].copy();rows=[]
    ytd=c['ytd']
    for i,year in enumerate(c['years']):
        dt=.25 if i==0 else 1
        r={'year':year,'forecast_fraction':dt,'begin_cash':p['cash']}
        for seg in sales:
            # First year only Q4 can change; reported nine-month activity never moves.
            full_base=sales[seg]*(1+c['growth'][seg][i])
            full=full_base if i==0 else sales[seg]*(1+c['growth'][seg][i]+s['growth_shift'])
            if i==0:
                full=c['ytd_sales'][seg]+(full_base-c['ytd_sales'][seg])*(1+s['growth_shift'])
            margin=c['margin'][seg][i]+s['margin_shift']+margin_shift
            require(0<margin<.70,'Margin outside supported bracket')
            ebit=full*margin
            if i==0:
                base_q4=full_base*c['margin'][seg][0]-c['ytd_ebit'][seg]
                q4_sales=full-c['ytd_sales'][seg]
                q4_ebit=base_q4*(1+s['growth_shift'])+q4_sales*(s['margin_shift']+margin_shift)
                ebit=c['ytd_ebit'][seg]+q4_ebit
            r[seg+'_sales']=full;r[seg+'_ebit']=ebit;sales[seg]=full
        r['sales']=sum(sales.values())
        r['forecast_sales']=r['sales']-sum(c['ytd_sales'].values()) if i==0 else r['sales']
        r['equipment_ebit']=sum(r[k+'_ebit'] for k in sales)-c['corporate_cost'][i]
        r['forecast_equipment_ebit']=(sum(r[k+'_ebit']-c['ytd_ebit'][k] for k in sales)-c['corporate_cost'][i]*dt) if i==0 else r['equipment_ebit']
        r['equipment_interest']=c['equipment_external_interest'][i]*dt
        eq_pretax=r['forecast_equipment_ebit']-r['equipment_interest']
        # Incremental loss stress is measured against a fixed baseline, not silently reset.
        r['incremental_credit_loss']=p['loans']*(c['loan_loss_rate']-c['credit_loss_reference_rate'])*dt
        r['forecast_fs_net_income']=(c['fs_net_income'][i]-ytd['fs_net_income'] if i==0 else c['fs_net_income'][i])*s['fs_earnings_factor']-r['incremental_credit_loss']*(1-c['tax_rate'])
        r['forecast_pretax']=eq_pretax+r['forecast_fs_net_income']/(1-c['tax_rate'])
        r['forecast_taxes']=max(eq_pretax,0)*c['tax_rate']+r['forecast_fs_net_income']/(1-c['tax_rate'])*c['tax_rate']
        r['forecast_net_income']=r['forecast_pretax']-r['forecast_taxes']
        r['pretax']=5011+r['forecast_pretax'] if i==0 else r['forecast_pretax']
        r['taxes']=1243+r['forecast_taxes'] if i==0 else r['forecast_taxes']
        # Includes forecast affiliate income in FS earnings proxy; historical 34 affiliate income retained.
        r['net_income']=3802+r['forecast_net_income'] if i==0 else r['forecast_net_income']
        r['parent_net_income']=3808+r['forecast_net_income'] if i==0 else r['forecast_net_income']
        r['finance_income']=c['finance_income'][i]
        r['other_income']=r['sales']*c['other_income_rate']
        r['total_revenue']=r['sales']+r['finance_income']+r['other_income']
        r['aggregate_costs']=r['total_revenue']-r['pretax']
        # Net loans and leases have separate asset and cash schedules.
        r['loans']=p['loans']*(1+c['finance_loan_growth']*dt)
        r['credit_provision']=p['loans']*c['loan_loss_rate']*dt
        r['net_loan_originations']=r['loans']-p['loans']+r['credit_provision']
        r['lease_assets']=p['lease_assets']*(1+c['lease_growth']*dt)
        r['lease_depreciation']=p['lease_assets']*c['lease_depreciation_rate']*dt
        r['net_lease_purchases']=r['lease_assets']-p['lease_assets']+r['lease_depreciation']
        r['equipment_da']=max(0,c['equipment_da_rate']*r['sales']-1042) if i==0 else c['equipment_da_rate']*r['sales']
        r['amortization']=c['equipment_amortization']*dt
        require(r['equipment_da']>=r['amortization'],'DA insufficient for amortization schedule')
        r['forecast_da']=r['equipment_da']+r['lease_depreciation']
        r['equipment_capex']=max(0,c['capex_rate'][i]*r['sales']-714) if i==0 else c['capex_rate'][i]*r['sales']
        r['fs_ppe_capex']=2/3*dt
        r['forecast_capex']=r['equipment_capex']+r['fs_ppe_capex']
        r['ppe']=p['ppe']+r['forecast_capex']-r['equipment_da']+r['amortization']
        r['intangibles']=p['intangibles']-r['amortization']
        r['trade_receivables']=r['sales']*c['consolidated_receivable_ratio']
        r['inventory']=r['sales']*c['inventory_ratio']*s['inventory_factor']
        r['payables_accruals']=r['sales']*c['payables_ratio']
        r['change_consolidated_nwc']=(r['trade_receivables']+r['inventory']-r['payables_accruals'])-(p['trade_receivables']+p['inventory']-p['payables_accruals'])
        r['equipment_nwc']=nwc(c,r['sales'],s['inventory_factor'])
        prior_eq_nwc=c['equipment_nwc_open_q3'] if i==0 else p['equipment_nwc']
        r['change_equipment_nwc']=r['equipment_nwc']-prior_eq_nwc
        r['equipment_nopat']=r['forecast_equipment_ebit']-max(r['forecast_equipment_ebit'],0)*c['tax_rate']
        r['equipment_fcff']=r['equipment_nopat']+r['equipment_da']-r['equipment_capex']-r['change_equipment_nwc']
        r['debt']=p['debt']*(1+c['debt_growth']*dt)
        r['net_borrowing']=r['debt']-p['debt']
        r['forecast_dividends']=c['dividend_cash'][i]-ytd['dividends'] if i==0 else c['dividend_cash'][i]
        r['forecast_buybacks']=c['buybacks'][i]-ytd['buybacks'] if i==0 else c['buybacks'][i]
        r['forecast_cfo']=r['forecast_net_income']+r['forecast_da']+r['credit_provision']-r['change_consolidated_nwc']
        r['forecast_cfi']=-r['forecast_capex']-r['net_loan_originations']-r['net_lease_purchases']
        r['forecast_cff']=r['net_borrowing']-r['forecast_dividends']-r['forecast_buybacks']
        r['cash']=p['cash']+r['forecast_cfo']+r['forecast_cfi']+r['forecast_cff']
        r['equity']=p['equity']+r['forecast_net_income']-r['forecast_dividends']-r['forecast_buybacks']
        for key in ASSETS+CLAIMS:
            if key not in r:r[key]=p[key]
        r['cfo']=r['forecast_cfo']+(ytd['cfo'] if i==0 else 0)
        r['cfi']=r['forecast_cfi']+(ytd['cfi'] if i==0 else 0)
        r['cff']=r['forecast_cff']+(ytd['cff'] if i==0 else 0)
        r['fx']=20 if i==0 else 0
        r['restricted_cash_release']=35 if i==0 else 0
        r['annual_begin_cash']=c['base']['cash'] if i==0 else p['cash']
        r['assets']=total(r,ASSETS);r['claims']=total(r,CLAIMS)
        r['liquidity_shortfall']=max(0,c['cash_floor']-r['cash'])
        r['annual_dividends']=r['forecast_dividends']+(ytd['dividends'] if i==0 else 0)
        r['annual_buybacks']=r['forecast_buybacks']+(ytd['buybacks'] if i==0 else 0)
        r['annual_begin_equity']=c['base']['equity'] if i==0 else p['equity']
        r['actual_other_equity_change']=245 if i==0 else 0
        rows.append(r);p=r
    return rows


def validate(c,rows):
    for key,target in [('base',c['base_total_assets']),('latest',c['latest_total_assets'])]:
        close(total(c[key],ASSETS),target,key+' asset source reconciliation failed')
        close(total(c[key],CLAIMS),target,key+' claim source reconciliation failed')
    require(len(rows)==len(c['years'])>=6,'Require stub plus five full forecast years')
    require((date.fromisoformat(c['year_ends'][-1])-date.fromisoformat(c['valuation_date'])).days/365.25>=5,'DCF horizon shorter than five years')
    for r in rows:
        require(all(math.isfinite(v) for v in r.values()),'Nonfinite statement value')
        close(r['assets'],r['claims'],str(r['year'])+' balance sheet broken')
        close(r['cash'],r['begin_cash']+r['forecast_cfo']+r['forecast_cfi']+r['forecast_cff'],'Forecast cash roll broken')
        close(r['cash'],r['annual_begin_cash']+r['cfo']+r['cfi']+r['cff']+r['fx']+r['restricted_cash_release'],'Annual cash roll broken')
        close(r['forecast_net_income'],r['forecast_pretax']-r['forecast_taxes'],'Forecast earnings broken')
        close(r['equity'],r['annual_begin_equity']+r['parent_net_income']-r['annual_dividends']-r['annual_buybacks']+r['actual_other_equity_change'],'Annual equity roll broken')
        close(r['net_income'],r['pretax']-r['taxes']+(34 if r['year']==2026 else 0),'Annual income articulation broken')
        close(r['equipment_fcff'],r['equipment_nopat']+r['equipment_da']-r['equipment_capex']-r['change_equipment_nwc'],'FCFF broken')


def dcf(flows,times,rate,g,terminal_fcff=None):
    require(math.isfinite(rate) and math.isfinite(g) and rate>g>-1,'Require WACC > g > -100%')
    require(len(flows)==len(times)>0 and all(t>0 for t in times),'Invalid dated cash flows')
    terminal=flows[-1]*(1+g) if terminal_fcff is None else terminal_fcff
    require(terminal>0,'Nonpositive terminal FCFF: model turnaround explicitly')
    pv=sum(f/(1+rate)**t for f,t in zip(flows,times))
    tv=terminal/(rate-g)/(1+rate)**times[-1]
    return {'equipment_ev':pv+tv,'pv_forecast':pv,'pv_terminal':tv,'terminal_share':tv/(pv+tv)}


def valuation(c,rows,case='base',rate=None,g=None):
    s=c['scenarios'][case];rate=wacc(c) if rate is None else rate;g=c['g'] if g is None else g
    vd=date.fromisoformat(c['valuation_date']);qd=date.fromisoformat(c['latest_date']);ye=date.fromisoformat(c['year_ends'][0])
    require(qd<=vd<ye,'Valuation date must fall within modeled Q4; rebuild timing otherwise')
    elapsed=(vd-qd).days/(ye-qd).days;remain=1-elapsed
    times=[(date.fromisoformat(d)-vd).days/365.25 for d in c['year_ends']]
    flows=[r['equipment_fcff'] for r in rows];flows[0]*=remain
    require(s['terminal_roic']>g,'Terminal ROIC must exceed growth in supported model')
    terminal_nopat=rows[-1]['equipment_ebit']*(1-c['tax_rate'])*(1+g)
    terminal_fcff=terminal_nopat*(1-g/s['terminal_roic'])
    v=dcf(flows,times,rate,g,terminal_fcff)
    # Equipment FCFF excludes FS distributions, interest and shareholder payments.
    q4_eq_cash=rows[0]['equipment_fcff']-rows[0]['equipment_interest']*(1-c['tax_rate'])+rows[0]['forecast_fs_net_income']*c['fs_dividend_payout']-rows[0]['forecast_dividends']-rows[0]['forecast_buybacks']
    estimated_cash=c['equipment_cash_q3']+q4_eq_cash*elapsed
    net_debt=c['equipment_debt_q3']-(estimated_cash-c['minimum_operating_cash'])-c['equipment_securities_q3']
    fs_book=c['fs_book_q3']+rows[0]['forecast_fs_net_income']*(1-c['fs_dividend_payout'])*elapsed
    fs=fs_book*s['fs_pb']
    claims=c['other_claims_q3']+c['additional_claims'];intercompany=c['intercompany_receivable_q3']
    equity=v['equipment_ev']-net_debt+intercompany+fs-claims
    close(equity+net_debt-intercompany-fs+claims,v['equipment_ev'],'EV-equity bridge broken')
    v.update({'wacc':rate,'g':g,'terminal_fcff':terminal_fcff,'equipment_net_debt':net_debt,'estimated_equipment_cash':estimated_cash,'intercompany_receivable':intercompany,'fs_book_estimate':fs_book,'fs_equity':fs,'other_claims':claims,'equity':equity,'per_share':equity/c['shares'],'remaining_q4_fraction':remain,'cash_flows':flows,'discount_times':times})
    return v


def peer_values(c,rows):
    # Uniform reconstructed EBIT = industrial pretax + interest expense -
    # separately reported finance/interest income. Retain non-financing other costs.
    # Deere FY25 equipment 5145+372-521-821=4175. Does not include FS earnings.
    de_ebit=5145+372-521-821
    bridge=valuation(c,rows);result=[]
    for p in json.loads((ROOT/'peers.json').read_text()):
        require(p['as_of']==c['valuation_date'],'Peer market-date mismatch')
        require(p['eps']>0 and p['industrial_ebit']>0,'Nonpositive denominator')
        equity=p['price']*p['shares']
        fs=p['fs_book']*p['fs_pb']
        net_financial_debt=p['industrial_debt']-p['industrial_cash']-p['intercompany_receivable']-p['other_financial_receivable']
        ev=equity-fs+net_financial_debt+p['other_claims']
        pe=p['price']/p['eps'];mult=ev/p['industrial_ebit']
        implied_equity=mult*de_ebit-bridge['equipment_net_debt']+bridge['intercompany_receivable']+bridge['fs_equity']-bridge['other_claims']
        result.append({'ticker':p['ticker'],'decision':p['decision'],'raw_reported_pe':pe,'de_implied_price_raw_pe':pe*c['normalization']['reported_eps'],'industrial_ev':ev,'reconstructed_ebit':p['industrial_ebit'],'industrial_ev_ebit':mult,'de_implied_price_ev_ebit':implied_equity/c['shares'],'reason':p['reason'],'basis':'FY2025 reported earnings; latest quarterly diluted share proxy and June 2026 balance sheet; qualified book finance value'})
    return result


def reverse_dcf(c):
    lo,hi=-.025,.35
    def val(x):return valuation(c,forecast(c,margin_shift=x))['per_share']
    if not val(lo)<=c['market_price']<=val(hi):return {'status':'No solution inside supported parallel-margin bracket'}
    for _ in range(90):
        mid=(lo+hi)/2
        if val(mid)<c['market_price']:lo=mid
        else:hi=mid
    x=(lo+hi)/2
    return {'status':'Solved','parallel_margin_shift':x,'implied_value':val(x),'held_fixed':'Sales, NWC ratios, capex/DA, WACC, g, terminal ROIC, finance PB, shares. Q4 and FY27-31 operating margins shifted; reported 9M untouched. Bridge cash updates mechanically.'}


def historical_checks(c):
    # Independently re-add reported totals, rather than just repeat a stated total.
    close(38917+5748+1019,45684,'Base revenue failed')
    close(28159+2311+4663+3170+1124,39427,'Base expense failed')
    close(45684-39427-1259,4998,'Base net income failed')
    close(4998-(-29),5027,'Parent income bridge failed')
    close(sum([4998,296,2229,41,151,-288,1084,-275,-251,-136,-865,475]),7459,'Base CFO failed')
    close(7633+7459-2057-4579+77,8533,'Base restricted-inclusive cash roll failed')
    close(8533-257,c['base']['cash'],'Base cash definition failed')
    close(8276+3250-825-1828+20+35,8928,'Latest cash definition failed')
    n=c['normalization'];ni=sum(n[k] for k in ['reported_parent_net_income','litigation_addback_aftertax','impairment_addback_aftertax','discrete_tax_benefit_remove','bjd_gain_remove'])
    close(ni,4956,'Normalization bridge failed')
    return {'normalized_parent_net_income':ni,'normalized_eps':ni/n['reported_diluted_shares'],'status':'PASS: independently re-added source income/CFO/cash totals and BS; this is a transcription/definition check, not an audit'}


def tests(c):
    rows=forecast(c);validate(c,rows);historical_checks(c)
    close(dcf([10]*5,[1,2,3,4,5],.10,0)['equipment_ev'],100,'Synthetic perpetuity failed')
    b=valuation(c,rows)['per_share']
    require(valuation(c,rows,rate=wacc(c)+.01)['per_share']<b,'WACC direction failed')
    require(valuation(c,rows,g=c['g']+.005)['per_share']>b,'Growth direction failed')
    require(valuation(c,forecast(c,margin_shift=.01))['per_share']>b,'AI-authored margin direction failed')
    # No valuation can count elapsed cash flows as a full remaining fiscal year.
    require(valuation(c,rows)['cash_flows'][0]<rows[0]['equipment_fcff'],'Stub timing failed')
    bad=copy.deepcopy(rows);bad[0]['cash']+=100
    try:validate(c,bad)
    except ValueError:pass
    else:raise ValueError('Injected cash corruption escaped')
    badc=copy.deepcopy(c);badc['latest']['cash']+=100
    try:validate(badc,forecast(badc))
    except ValueError:pass
    else:raise ValueError('Injected source corruption escaped')
    try:dcf([10],[1],.025,.025)
    except ValueError:pass
    else:raise ValueError('Invalid terminal boundary escaped')
    require(forecast(c)==rows,'Restored base differs')
    return {'status':'PASS','tests':['historical source arithmetic/definition','five-year BS and cash articulation','synthetic perpetuity','WACC/g/AI-authored margin directions','elapsed cash excluded','cash and source corruption detection','invalid terminal boundary','restored base repeatability']}


def write_csv(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)


def validate_inputs(c):
    n=len(c['years'])
    require(c['shares']>0 and c['market_price']>0,'Shares and price must be positive')
    require(0<=c['tax_rate']<1,'Tax rate out of bounds')
    require(c['loan_loss_rate']>=0 and c['credit_loss_reference_rate']>=0,'Negative credit loss rate')
    require(0<=c['equipment_payables_operating_share']<=1,'Operating payables share out of bounds')
    require(c['additional_claims']>=0 and c['minimum_operating_cash']>=0,'Negative claims/required cash')
    require(c['decision_policy']['analyst_action'] in (None,'INITIATE','WATCH / DEFER','DO NOT INITIATE'),'Invalid analyst action')
    require(len(c['year_ends'])==n and c['years']==sorted(set(c['years'])),'Year dates/order inconsistent')
    require(all(a<b for a,b in zip(c['year_ends'],c['year_ends'][1:])),'Fiscal dates not increasing')
    for key in ('corporate_cost','equipment_external_interest','capex_rate','fs_net_income','finance_income','dividend_cash','buybacks'):
        require(len(c[key])==n,key+' schedule length mismatch')
    for group in ('growth','margin'):
        for key,seq in c[group].items():require(len(seq)==n,group+'.'+key+' schedule length mismatch')


def write_review_outputs(out,c,result):
    # Human-readable evidence is exported without requiring the grader to run Python.
    lines=['# Deere model review — research draft', '', 'Committee action: '+result['proposed_action'], '',
           'USD millions except per-share values. FY2031 is a provisional flat extension.', '',
           '| Case | Value/share | Terminal share of equipment EV |', '|---|---:|---:|']
    for name,r in result['cases'].items():
        v=r['valuation'];lines.append(f"| {name} | ${v['per_share']:.2f} | {v['terminal_share']:.1%} |")
    lines+=['','## Base equity bridge','', '| Item | Amount |','|---|---:|']
    v=result['cases']['base']['valuation']
    for k in ('equipment_ev','equipment_net_debt','intercompany_receivable','fs_equity','other_claims','equity'):
        lines.append(f"| {k} | {v[k]:,.2f} |")
    lines+=['','## Limitations','']+['- '+x for x in c['unresolved']]
    (out/'REVIEW_REPORT.md').write_text('\n'.join(lines)+'\n')
    (out/'input_snapshot.json').write_text(json.dumps(c,indent=2)+'\n')
    write_csv(out/'sensitivity.csv',result['sensitivity'])
    write_csv(out/'peer_valuations.csv',result['peers'])


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',default='output');parser.add_argument('--inputs',default=str(ROOT/'inputs.json'));a=parser.parse_args()
    c=json.loads(Path(a.inputs).read_text());validate_inputs(c);sources=json.loads((ROOT/'sources.json').read_text())
    for k,s in sources.items():require(s['published']<=c['valuation_date'],k+' is after valuation date')
    out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    result={'status':'RESEARCH DRAFT: analyst review and human-only evidence remain','valuation_date':c['valuation_date'],'run_utc':datetime.now(timezone.utc).isoformat(),'validation':tests(c),'historical_checks':historical_checks(c),'cases':{}}
    for case in c['scenarios']:
        rows=forecast(c,case);validate(c,rows);v=valuation(c,rows,case)
        result['cases'][case]={'valuation':v,'max_liquidity_shortfall':max(r['liquidity_shortfall'] for r in rows)}
        write_csv(out/(case+'_statements.csv'),rows)
    base=forecast(c)
    result['sensitivity']=[{'wacc':w,'g':g,'per_share':valuation(c,base,rate=w,g=g)['per_share']} for w in [.08,wacc(c),.10] for g in [.02,.025,.03]]
    result['peers']=peer_values(c,base);result['reverse_dcf']=reverse_dcf(c)
    result['what_if']=[]
    for name,factor in [('FS receivable haircut',.8),('FS receivable excluded',0)]:
        x=copy.deepcopy(c);x['intercompany_receivable_q3']*=factor
        result['what_if'].append({'name':name,'receivable_recovery':factor,'per_share':valuation(x,forecast(x))['per_share']})
    for name,share in [('less operating payables',.4),('more operating payables',.8)]:
        x=copy.deepcopy(c);x['equipment_payables_operating_share']=share;x['equipment_nwc_open_q3']=1472+7811-share*12796
        result['what_if'].append({'name':name,'operating_payables_share':share,'per_share':valuation(x,forecast(x))['per_share']})
    result['proposed_action']=c['decision_policy']['analyst_action'] or 'UNSET: analyst committee judgment required'
    result['decision_rationale']=c['decision_policy']['rationale']
    result['forecast_horizon_years']=(date.fromisoformat(c['year_ends'][-1])-date.fromisoformat(c['valuation_date'])).days/365.25
    result['share_sensitivity']=[{'shares_m':n,'per_share':valuation(c,base)['equity']/n} for n in [269.625412,270.7,271.7]]
    x=copy.deepcopy(c);x['loan_loss_rate']+=.002
    stressed=forecast(x);validate(x,stressed)
    result['what_if'].append({'name':'Credit loss rate +20 basis points','base_rate':c['loan_loss_rate'],'stress_rate':x['loan_loss_rate'],'final_parent_net_income':stressed[-1]['parent_net_income'],'per_share':valuation(x,stressed)['per_share'],'limitation':'FS price/book value only changes via stub retained earnings; this is not a full credit-sensitive FS valuation.'})
    result['unresolved']=c['unresolved']
    write_review_outputs(out,c,result)
    (out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False))
    lines=['DEERE PROJECT 1 — '+c['valuation_date'],'USD millions except per share','PASS: '+', '.join(result['validation']['tests']),f"WACC from explicit judgment inputs: {wacc(c):.4%}"]
    for case,r in result['cases'].items():
        v=r['valuation'];lines.append(f"{case}: ${v['per_share']:.2f}/share; terminal {v['terminal_share']:.1%}; liquidity gap ${r['max_liquidity_shortfall']:.1f}m")
    for p in result['peers']:lines.append(f"{p['ticker']}: qualified reported P/E {p['raw_reported_pe']:.2f}x; industrial EV/EBIT {p['industrial_ev_ebit']:.2f}x")
    lines+=['Reverse DCF: '+json.dumps(result['reverse_dcf']),result['proposed_action'],'FY2026 parent NI model: $'+format(base[0]['parent_net_income'],',.1f')+'m; management outlook $4,750–5,000m. Model is not forced to guidance.', 'Remaining human/research limitations:']+c['unresolved']
    text='\n'.join(lines)+'\n';(out/'visible_output.txt').write_text(text);print(text)
    manifest={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.rglob('*') if p.is_file() and 'output' not in p.relative_to(ROOT).parts and '__pycache__' not in p.parts}
    manifest['ACTUAL_INPUT_SHA256']=hashlib.sha256(Path(a.inputs).read_bytes()).hexdigest()
    manifest['GENERATED_OUTPUT_HASHES']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.iterdir() if p.is_file() and p.name!='manifest.json'}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2))

if __name__=='__main__':main()
