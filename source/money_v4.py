# Visual Money chapter for SENORA plan (imported by build3.py)
from html import escape as E

def make(M, S, SS, yuan, usd):
    sc = M['sc']; spend = M['spend']; total = M['total']
    def yy(v): return f'{yuan(v)}<small>{usd(v)}</small>'
    # ---------- where the money goes
    COL = {'Kiosk build': '#0f3d2e', 'Opening stock': '#3f8a45', 'Product development': '#7fb24e', 'Company, brand': '#b9cf55',
           'Pre-opening': '#d9a441', 'Contingency': '#ebcf8f', 'Mall deposits': '#5b8fd1', 'Cost buffer': '#a8c5ea'}
    def col(name):
        for k, v in COL.items():
            if name.startswith(k): return v
        return '#999'
    groups = []
    for g, items in M['cap']:
        back = g.startswith('Mall deposits')
        groups.append(dict(name=g.replace(' (come back)', ''), tot=sum(v for _, v in items), items=items,
                           tag='Comes back' if back else '', keep=back))
    groups.append(dict(name='Contingency', tot=M['cont'], items=[('10% of the money spent, for surprises', M['cont'])], tag='', keep=False))
    groups.append(dict(name='Cost buffer', tot=M['wc'], items=[('2 months of running costs, kept in the bank', M['wc'])], tag='Stays in the bank', keep=True))
    spent = sorted([g for g in groups if not g['keep']], key=lambda g: -g['tot'])
    kept = [g for g in groups if g['keep']]
    order = spent + kept
    bar = ''.join(f'<i style="width:{g["tot"]/total*100:.2f}%;background:{col(g["name"])}" title="{E(g["name"])}: {yuan(g["tot"])}"></i>' for g in order)
    cards = []
    for g in order:
        lis = ''.join(f'<li><span>{E(n)}</span><b>{yuan(v)} <small>{usd(v)}</small></b></li>' for n, v in g['items'])
        tag = f'<span class=mtag>{E(g["tag"])}</span>' if g['tag'] else ''
        det = (f'<details><summary>{len(g["items"])} items</summary><ul>{lis}</ul></details>' if len(g['items']) > 1
               else f'<p class=mone>{E(g["items"][0][0])}</p>')
        cards.append(f'<div class="mgc{" kept" if g["keep"] else ""}" style="--c:{col(g["name"])}"><div class=mgh><span class=mdot></span><h4>{E(g["name"])}</h4>{tag}</div>'
                     f'<p class=mamt>{yuan(g["tot"])} <small>{usd(g["tot"])}</small></p><p class=mpct>{g["tot"]/total*100:.0f}% of the total</p>{det}</div>')
    spent_tot = sum(g['tot'] for g in spent); kept_tot = sum(g['tot'] for g in kept)
    where = (f'<div class=mbarw><div class=mstack>{bar}</div>'
             f'<div class=mstackl><span><i style="background:#3f8a45"></i>Spent {yuan(spent_tot)} <small>{usd(spent_tot)}</small></span>'
             f'<span><i style="background:#5b8fd1"></i>Comes back or stays in the bank {yuan(kept_tot)} <small>{usd(kept_tot)}</small></span></div></div>'
             f'<div class=mgrid>{"".join(cards)}</div>')
    # ---------- monthly running costs
    mx = max(v for _, v in M['fixed'])
    fx = ''.join(f'<div class=fxr><span class=fxn>{E(n)}</span><span class=fxb><i style="width:{v/mx*100:.1f}%"></i></span><b>{yuan(v)}</b><small>{usd(v)}</small></div>' for n, v in M['fixed'])
    fixed = f'{fx}<div class="fxr fxt"><span class=fxn>Total every month</span><span class=fxb></span><b>{yuan(M["fixedtot"])}</b><small>{usd(M["fixedtot"])}</small></div>'
    # ---------- three sales levels
    sccards = []
    for key, sub in [('Slow start', 'If it starts slowly'), ('Base case', 'What I expect'), ('Strong', 'If it takes off')]:
        s = sc[key]; vat = s['gross'] - s['net']
        parts = [('VAT 13%', vat, '#c9c2b2'), ('Products', s['cogs'], '#d9a441'), ('Card fees & commission', s['var'], '#ebcf8f'),
                 ('Running costs', s['fixed'], '#8aa39a'), ('Your profit', s['ebitda'], '#3f8a45')]
        sb = ''.join(f'<i style="width:{v/s["gross"]*100:.2f}%;background:{c}" title="{E(n)}"></i>' for n, v, c in parts)
        lines = ''.join(f'<li><span><i style="background:{c}"></i>{E(n)}</span><b>−{yuan(v)} <small>{usd(v)}</small></b></li>' for n, v, c in parts[:-1])
        pb = spend / s['ebitda']
        sccards.append(f'''<div class="scn{' base' if key=='Base case' else ''}"><p class=scl>{E(key)}<span>{E(sub)}</span></p>
<p class=scs>{yuan(s['gross'])}<small> sales / month · {usd(s['gross'])}</small></p><p class=scc>≈ {s['gross']/30/160:.0f} customers a day spending ¥160</p>
<div class=scbar>{sb}</div><ul class=scli>{lines}</ul>
<div class=scp><span>Profit / month</span><b>{yuan(s['ebitda'])}</b><small>{usd(s['ebitda'])}</small></div>
<p class=scpb>Pays back the {yuan(spend)} in <b>{pb:.0f} months</b></p></div>''')
    scen = '<div class=scg>' + ''.join(sccards) + '</div>'
    # ---------- stock buys
    st = []
    for key, name, when, alt in [('forest', 'Forest collection', 'Order Mar–Apr 2027 · for opening', None),
                                 ('addon', 'Everyday add-ons', 'Order Mar–Apr 2027 · for opening', None),
                                 ('xmas', 'Christmas 2027', 'Order by Sep 2027 · paid from sales', '8 ★ designs'),
                                 ('cny', 'New Year 2028', 'Order by Oct 2027 · paid from sales', '10 ★ designs')]:
        s = SS[key] if alt else S[key]
        mult = s['rval'] / s['cost']
        allx = (f'<p class=stall>All 15 designs: pay {yuan(S[key]["cost"])} ({usd(S[key]["cost"])}) → sells {yuan(S[key]["rval"])} ({usd(S[key]["rval"])})</p>' if alt else '')
        st.append(f'''<div class=stc><p class=stn>{E(name)}{f' <span>{E(alt)}</span>' if alt else ''}</p><p class=stw>{E(when)}</p>
<div class=stf><div><span>You pay</span><b>{yuan(s['cost'])}</b><small>{usd(s['cost'])}</small></div><em>→</em><div><span>Sells for</span><b>{yuan(s['rval'])}</b><small>{usd(s['rval'])}</small></div><strong>{mult:.1f}×</strong></div>
<p class=stx>Profit if it all sells <b class=pf>{yuan(s['profit'])}</b> ({usd(s['profit'])}) · one-time molds &amp; filing {yuan(s['upfront'])} ({usd(s['upfront'])})</p>{allx}</div>''')
    stock = '<div class=stg>' + ''.join(st) + '</div>'
    # ---------- stage 2
    s2 = ''.join(f'<li><span>{E(k.replace(" (come back)", ""))}{(" <em>stays in the bank</em>" if "buffer" in k else " <em>comes back</em>") if ref else ""}</span><b>{yuan(v)} <small>{usd(v)}</small></b></li>' for k, v, ref in M['stage2'])
    stage2 = f'<ul class=s2l>{s2}<li class=s2t><span>Total (actually spent {yuan(M["s2spend"])})</span><b>{yuan(M["s2tot"])} <small>{usd(M["s2tot"])}</small></b></li></ul>'
    kpi = dict(where=where, fixed=fixed, scen=scen, stock=stock, stage2=stage2)
    return kpi
