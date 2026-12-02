# General equations panel for the VLSI 2 site: the tools for computing any circuit yourself.
import json, re

def it(n, f=None, w=None):
    d = {'n': n}
    if f: d['f'] = f
    if w: d['w'] = w
    return d

G = [
 dict(id='device', title='הטרנזיסטור: אזורים וזרם', items=[
  it(r'אזורי העבודה (NMOS; ב-PMOS אותו דבר בערכים מוחלטים, \(V_{SG}\), \(V_{SD}\))',
     r'\[\begin{gathered}V_{OV}=V_{GS}-V_{TH}\\\text{sat: }V_{DS}\ge V_{OV}\qquad\text{triode: }V_{DS}<V_{OV}\end{gathered}\]',
     r'קטעון כש-\(V_{GS}<V_{TH}\). דיודה (שער מחובר ל-drain) תמיד ברוויה, כי \(V_{DS}=V_{GS}\).'),
  it(r'זרם ברוויה', r'\[I_D=\tfrac12\mu_nC_{ox}\frac WL\,V_{OV}^2\,(1+\lambda V_{DS})\]', r'square law (תעלה ארוכה).'),
  it(r'זרם ב-triode, ונגד ב-deep triode',
     r'\[\begin{gathered}I_D=\mu_nC_{ox}\frac WL\Big[V_{OV}V_{DS}-\tfrac12V_{DS}^2\Big]\\R_{on}=\frac{1}{\mu_nC_{ox}\frac WLV_{OV}}\end{gathered}\]',
     r'\(R_{on}\) רק כש-\(V_{DS}\ll2V_{OV}\).'),
  it(r'ה-overdrive מתוך הזרם', r'\[V_{OV}=\sqrt{\frac{2I_D}{\mu_nC_{ox}\,W/L}}\]'),
  it(r'מתח הסף עם body effect', r'\[V_{TH}=V_{TH0}+\gamma\big(\sqrt{2\Phi_F+V_{SB}}-\sqrt{2\Phi_F}\big)\]'),
  it(r'PMOS', None, r'\(\mu_p\approx0.5\mu_n\). מוליך כש-\(V_{SG}>|V_{TH}|\), ברוויה כש-\(V_{SD}\ge|V_{OV}|\). ה-n-well מחובר ל-\(V_{DD}\) או ל-source (ואז אין body effect).'),
 ]),
 dict(id='smallsig', title='אות קטן: הפרמטרים הם נגזרות', items=[
  it(r'מודל האות הקטן', r'\[i_d=g_m\,v_{gs}+g_{mb}\,v_{bs}+\frac{v_{ds}}{r_o}\]', r'בין השער ל-source נתק: לשער לא נכנס זרם.'),
  it(r'\(g_m\) ברוויה', r'\[\begin{aligned}g_m&=\frac{\partial I_D}{\partial V_{GS}}=\mu_nC_{ox}\frac WLV_{OV}\\&=\frac{2I_D}{V_{OV}}=\sqrt{2\mu_nC_{ox}\frac WLI_D}\end{aligned}\]', r'ברוויה וב-square law.'),
  it(r'\(r_o\) וההגבר הפנימי', r'\[\begin{gathered}r_o=\frac{1}{g_{ds}}=\frac{1}{\lambda I_D}\qquad \lambda\propto\frac1L\\A_0=g_mr_o\approx\frac{2}{\lambda V_{OV}}\end{gathered}\]'),
  it(r'\(g_{mb}\) (body effect)', r'\[g_{mb}=\eta\,g_m\qquad \eta=\frac{\gamma}{2\sqrt{2\Phi_F+V_{SB}}}\]', r'משנה משהו רק כשה-source לא מחובר ל-bulk ו-\(v_{bs}\) זז עם האות.'),
  it(r'ב-triode', r'\[\begin{gathered}g_m=\mu_nC_{ox}\frac WLV_{DS}\\g_{ds}=\mu_nC_{ox}\frac WL(V_{OV}-V_{DS})\end{gathered}\]'),
  it(r'השיטה לכל מעגל', None, r'מקורות DC הופכים לאדמת AC (\(V_{DD}\), \(V_b\) קבוע); מקור זרם אידיאלי = נתק. מחליפים כל טרנזיסטור במודל וכותבים KCL. להתנגדות של הדק: מקור בדיקה \(v_x\), ‏\(R=v_x/i_x\), ומקורות תלויים נשארים.'),
 ]),
 dict(id='looking', title='מה רואים לתוך כל הדק (לבני בניין)', items=[
  it(r'לתוך השער', r'\[R_{G,in}=\infty\]'),
  it(r'לתוך ה-drain, כשב-source יש \(R_S\)', r'\[R_{D,in}=r_o+\big[1+(g_m+g_{mb})r_o\big]R_S\ \approx\ g_mr_o\,R_S\]', r'השער באדמת AC. עם \(R_S=0\): \(r_o\).'),
  it(r'לתוך ה-source, כשב-drain יש \(R_D\)', r'\[R_{S,in}=\frac{r_o+R_D}{1+(g_m+g_{mb})r_o}\ \approx\ \frac{1}{g_m+g_{mb}}\]', r'הקירוב רק כש-\(R_D\ll r_o\).'),
  it(r'דיודה', r'\[R=\frac{1}{g_m+g_{mb}}\parallel r_o\ \approx\ \frac{1}{g_m}\]', r'\(g_{mb}\) נעלם כשה-source מחובר ל-bulk.'),
  it(r'עומסים', None, r'מקור זרם אידיאלי: \(\infty\). טרנזיסטור עם שער קבוע: \(r_o\). ‏cascode: לפי הלבנה של ה-drain, עם \(R_S=r_o\) של התחתון.'),
 ]),
 dict(id='gain', title='הגבר: איך מחשבים כל שלב', items=[
  it(r'כל שלב', r'\[A_v=-G_m\,R_{out}\]', r'\(G_m\) = זרם הקצר ביציאה חלקי \(v_{in}\). \(R_{out}\) = כל מה שמחובר לצומת היציאה, במקביל: לתוך ה-drain, העומס ו-\(R_L\).'),
  it(r'\(G_m\) עם נגד ב-source', r'\[G_m=\frac{g_m}{1+(g_m+g_{mb})R_S}\]', r'עם \(\lambda=0\). בלי body effect: \(\frac{g_m}{1+g_mR_S}\).'),
  it(r'שני טרנזיסטורים שמקבלים את אותה כניסה (שערים מחוברים)', r'\[G_m=g_{m1}+g_{m2}\]'),
  it(r'follower (יציאה ב-source)', r'\[A_v=\frac{g_m\,R}{1+(g_m+g_{mb})R}\]', r'\(R\) = כל מה שמחובר ל-source, במקביל (כולל \(r_o\)). עם מקור זרם אידיאלי ובלי body effect: 1.'),
  it(r'CG (כניסה ב-source)', r'\[i=\frac{v_{in}}{R_{sig}+R_{S,in}}\qquad v_{out}=i\cdot R_{out}\]', r'ההגבר חיובי. עם \(\lambda=0\): \(R_{S,in}=\frac{1}{g_m+g_{mb}}\).'),
  it(r'מחלק בכניסה ונגדים במקביל', r'\[\begin{gathered}v_{in}=v_{sig}\frac{R_{in}}{R_{in}+R_{sig}}\\R_1\parallel R_2=\frac{R_1R_2}{R_1+R_2}\end{gathered}\]'),
  it(r'ripple מהספק', r'\[v_{out}=A_{dd}\cdot v_{dd}\]', r'מחשבים כמו כל הגבר: שמים ripple \(v_{dd}\) על \(V_{DD}\), שאר המקורות קבועים, וכותבים KCL ביציאה. טרנזיסטור שה-source שלו על הספק והשער קבוע רואה \(v_{sg}=v_{dd}\).'),
 ]),
 dict(id='miller', title='משפט מילר: קבל בין שני צמתים', items=[
  it(r'הכלל הכללי (כל אימפדנס צף)', r'\[Z_1=\frac{Z}{1-A}\qquad Z_2=\frac{Z}{1-1/A}\qquad A=\frac{V_2}{V_1}\]', r'אימפדנס \(Z\) מחובר בין צומת 1 לצומת 2. מחליפים אותו ב-\(Z_1\) מצומת 1 לאדמה וב-\(Z_2\) מצומת 2 לאדמה. \(A\) הוא ההגבר מצומת 1 לצומת 2, כשהקבל במקומו.'),
  it(r'עבור קבל \(C\), עם הגבר הופך \(A=-|A|\)', r'\[C_1=(1-A)\,C=(1+|A|)\,C\qquad C_2=\Big(1-\frac1A\Big)C\approx C\]', r'\(C_1\) הוא מה שהקבל "תורם" בצומת 1 (הכניסה). הוא גדל עם ההגבר שעל פני הקבל.'),
  it(r'קיבול הכניסה של טרנזיסטור', r'\[C_{in}=C_{GS}+(1+|A_{GD}|)\,C_{GD}\qquad A_{GD}=\frac{v_d}{v_g}\]', r'\(A_{GD}\) הוא ההגבר מהשער ל-drain של <b>אותו</b> טרנזיסטור, לא בהכרח ההגבר של כל המגבר. ב-CS רגיל \(A_{GD}=A_v\).'),
  it(r'איך מוצאים את \(A_{GD}\)', r'\[A_{GD}=-g_m\,\big(R_{\text{at drain}}\parallel r_o\big)\]', r'\(R_{\text{at drain}}\) = כל מה שרואים בצומת ה-drain (לבני הבניין למעלה). למשל אם ה-drain רואה source של טרנזיסטור אחר: \(R\approx\frac{1}{g_m+g_{mb}}\), כש-\(R_D\ll r_o\) של אותו טרנזיסטור.'),
  it(r'צימוד בין חוטים הוא אותו מילר', r'\[C_{eff}=C_c\Big(1-\frac{dV_B/dt}{dV_A/dt}\Big)\]', r'השכן B הוא "הצומת השני": סטטי \(C_c\), עם A ‏0, נגד A ‏\(2C_c\).'),
 ]),
 dict(id='caps', title='קיבולים ומהירות', items=[
  it(r'קיבולי השער', r'\[\begin{gathered}\text{sat: }C_{GS}=\tfrac23WLC_{ox}+WC_{ov},\ \ C_{GD}=WC_{ov}\\\text{triode: }C_{GS}=C_{GD}=\tfrac12WLC_{ox}+WC_{ov}\end{gathered}\]'),
  it(r'תדר המעבר', r'\[\begin{gathered}\omega_T=\frac{g_m}{C_{gg}}\approx\frac32\cdot\frac{\mu V_{OV}}{L^2}\\\frac{g_m}{I_D}=\frac{2}{V_{OV}}\end{gathered}\]', r'ברוויה, square law, היפוך חזק.'),
 ]),
 dict(id='headroom', title='Headroom ו-swing', items=[
  it(r'כל טרנזיסטור ברוויה', r'\[|V_{DS}|\ge|V_{OV}|\]'),
  it(r'דיודה', r'\[|V_{GS}|=|V_{TH}|+|V_{OV}|\]', r'נכבית כש-\(|V_{GS}|\) יורד ל-\(|V_{TH}|\).'),
  it(r'גבולות היציאה', r'\[\begin{gathered}V_{out,max}=V_{DD}-\sum_{\text{above}}|V_{DS,min}|\\V_{out,min}=\sum_{\text{below}}V_{DS,min}\end{gathered}\]', r'סוכמים את המתח המינימלי של כל מה שמעל היציאה ומתחתיה.'),
  it(r'swing סימטרי', r'\[\begin{gathered}V_{out,Q}+V_{sw}\le V_{out,max}\\V_{out,Q}-V_{sw}\ge V_{out,min}\end{gathered}\]'),
  it(r'הגבר מול מתח DC', r'\[|A_v|=g_mR=\frac{2I_DR}{V_{OV}}=\frac{2V_R}{V_{OV}}\]', r'\(V_R=I_DR\) הוא מתח ה-DC על העומס. ‏square law ו-\(\lambda=0\).'),
 ]),
 dict(id='timing', title='תזמון (שעון יחיד)', items=[
  it(r'skew', r'\[s=T_{\Delta2}-T_{\Delta1}\]', r'חיובי = השעון מגיע לקולט מאוחר יותר.'),
  it(r'setup (המסלול הארוך)', r'\[\begin{gathered}T_{clk}\ge T_{VD1}+T_{D,max}+T_{su2}-s\\f_{max}=\frac{1}{T_{clk,min}}\end{gathered}\]'),
  it(r'hold (המסלול הקצר)', r'\[T_{VD1}+T_{D,min}>T_{H2}+s\]', r'\(T_{clk}\) לא מופיע: האטת השעון לא מתקנת הפרת hold.'),
  it(r'latch פעיל בנמוך', r'\[q^+=\overline{CLK}\cdot D+CLK\cdot q\]'),
 ]),
 dict(id='steering', title='מתגים, מטען ומחלקים', items=[
  it(r'חוזק = מוליכות', r'\[N_{series}=\frac{N_1N_2}{N_1+N_2}\qquad N_{parallel}=N_1+N_2\]'),
  it(r'שימור מטען (charge sharing)', r'\[\begin{gathered}\sum_iC_iV_i\Big|_{\text{before}}=\sum_iC_iV_i\Big|_{\text{after}}\\V=\frac{\sum C_iV_i}{\sum C_i}\end{gathered}\]', r'כשאף דוחף לא מחזיק את הצמתים בזמן החיבור.'),
  it(r'מחלק קיבולי (קפיצה דרך קבל)', r'\[\Delta V=\Delta V_{in}\frac{C_c}{C_c+C_{node}}\]'),
  it(r'מחלק התנגדויות (contention)', r'\[V=V_{DD}\frac{R_{down}}{R_{up}+R_{down}}\]', r'משווים לסף המיתוג \(V_{sw}\) של מי שקורא את הצומת. טרנזיסטורים כנגדים ליניאריים.'),
 ]),
 dict(id='wires', title='חוטים', items=[
  it(r'התנגדות', r'\[R=\frac{\rho L}{HW}=R_\square\frac{L}{W}\qquad R_\square=\frac{\rho}{H}\]', r'\(L/W\) = מספר הריבועים.'),
  it(r'קיבול', r'\[\begin{gathered}C\approx C_A\,WL+C_P\cdot2(L+W)\\C_{pp}=\frac{\varepsilon WL}{t_{di}}\end{gathered}\]'),
  it(r'צימוד לשכן', r'\[C_{eff}=C_c\Big(1-\frac{dV_B/dt}{dV_A/dt}\Big)\]', r'שכן סטטי: \(C_c\); עם: 0; נגד: \(2C_c\).'),
  it(r'השהיית RC', r'\[\begin{gathered}\tau_E=\sum_iR_iC_{down,i}\\t_{50}\approx0.69\,\tau_E\ (\text{lumped})\qquad t_{50}\approx0.38\,rcL^2\ (\text{distributed})\end{gathered}\]'),
  it(r'repeaters', r'\[t=\frac{t_{wire}}{k}+(k-1)\,t_{rep}\]', r'\(k\) קטעים שווים; השהיית חוט \(\propto L^2\).'),
  it(r'אינדוקטנס וקו תמסורת', r'\[\begin{gathered}L_{loop}=L_{11}+L_{22}-2M\\Z_0\approx\sqrt{\frac lc}\qquad t_f=L\sqrt{lc}\end{gathered}\]', r'\(Z_0\) ו-\(t_f\) לקו עם הפסדים נמוכים.'),
  it(r'skin depth', r'\[\delta=\frac{1}{\sqrt{\pi f\mu\sigma}}\qquad f=f_0\Big(\frac{\delta_0}{\delta}\Big)^2\]', r'משפיע כש-\(\delta<H/2\).'),
  it(r'הספק דינמי', r'\[P=\alpha\,C\,V_{DD}^2\,f\]'),
 ]),
 dict(id='process', title='Layout ו-scaling', items=[
  it(r'זרם עם multiplier ו-fingers', r'\[\begin{gathered}I_D=\tfrac12\mu_nC_{ox}\frac{m\cdot n_f\cdot W}{L}\,V_{OV}^2\\L_{eff}=L-2L_D\end{gathered}\]'),
  it(r'קיבולים מה-layout', r'\[\begin{gathered}C_{in}=C_{ox}WL+\ldots\\C_{out}=C_{diff}WX+C_{jsw}(2W+2X)+\ldots\end{gathered}\]', r'\(X\) = אורך דיפוזיית ה-drain.'),
  it(r'Dennard (שדה קבוע, הכל קטן פי \(\kappa\))', r'\[\begin{gathered}\tau\to\frac1\kappa\qquad P_{dev}\to\frac{1}{\kappa^2}\\\frac{N}{A}\to\kappa^2\qquad \frac PA=\text{const}\end{gathered}\]'),
  it(r'subthreshold swing', r'\[S=2.3\,n\frac{kT}{q}\ge60\ \text{mV/dec}\]'),
 ]),
 dict(id='mirror', title='מראות זרם', items=[
  it(r'יחס ההעתקה', r'\[\frac{I_{out}}{I_{REF}}=\frac{(W/L)_{out}}{(W/L)_{ref}}\cdot\frac{1+\lambda V_{DS,out}}{1+\lambda V_{DS,ref}}\]', r'שניהם ברוויה, אותו \(V_{GS}\) ואותו \(V_{TH}\). בשרשרת היחסים מוכפלים.'),
  it(r'mismatch', r'\[\frac{\Delta I}{I}\approx\frac{\Delta(W/L)}{W/L}-\frac{g_m}{I_D}\,\Delta V_{TH}\]'),
  it(r'התנגדות יציאה ו-\(V_{min}\)', r'\[\begin{aligned}\text{simple: }&R_{out}=r_o, & V_{min}&=V_{OV}\\\text{cascode: }&R_{out}=g_mr_o\,r_o, & V_{min}&=2V_{OV}+V_{TH}\\\text{LV cascode: }&R_{out}=g_mr_o\,r_o, & V_{min}&=2V_{OV}\end{aligned}\]'),
  it(r'שני מקורות זרם באותו צומת', r'\[\Delta V_{out}=\Delta I\cdot R_{node}\]', r'\(R_{node}\) = ההתנגדות בצומת (למשל \(r_{o1}\parallel r_{o2}\)), כל עוד שניהם ברוויה.'),
 ]),
]


import re as _re
def _fixlt(o):
    if isinstance(o,str): return _re.sub(r'<(?!/?b>)', r'\\lt ', o)
    if isinstance(o,list): return [_fixlt(x) for x in o]
    if isinstance(o,dict): return {k:_fixlt(v) for k,v in o.items()}
    return o
G = _fixlt(G)
# which groups open by default for each formula-sheet section
OPEN = {
 '5.2–5.7': ['looking', 'gain'], '5.8–5.10': ['looking', 'gain'], '5.11': ['miller', 'looking', 'gain'],
 '5.12': ['looking', 'gain'], '5.13': ['headroom'],
 '6.1–6.2': ['timing'], '6.3': ['timing'], '6.5–6.6': ['steering'],
 '7.1–7.3': ['wires', 'miller'], '7.4–7.6': ['wires'], '7.7–7.8': ['wires'],
 '8.1–8.2': ['process'], '8.3': ['process'], '8.5–8.6': ['process'],
 '9.1–9.3': ['mirror'], '9.4–9.6': ['mirror'], '9.7': ['mirror', 'gain'],
}
heb = re.compile(r'[\u0590-\u05FF]')
for g in G:
    for i in g['items']:
        for t in re.findall(r'\\text\{([^}]*)\}', i.get('f', '')):
            assert not heb.search(t), t
open('/home/claude/vlsi-quiz2-prep/general.js', 'w', encoding='utf-8').write(
    '/* General equations panel: tools for computing any circuit yourself. Generated by gen_general.py. */\n'
    'window.GENERAL_EQ = ' + json.dumps(G, ensure_ascii=False, indent=1) + ';\n'
    'window.GENERAL_OPEN = ' + json.dumps(OPEN, ensure_ascii=False) + ';\n')
print('groups', len(G), 'items', sum(len(g['items']) for g in G))
