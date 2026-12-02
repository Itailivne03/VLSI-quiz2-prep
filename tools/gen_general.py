# General equations panel for the VLSI 2 site.
# Top: the few general tools a question needs (Q_TOOLS). Below, on demand: the whole library by topic.
import json, re

T = {}      # id -> item
G = []      # groups of ids

def it(i, n, f=None, w=None):
    d = {'n': n}
    if f: d['f'] = f
    if w: d['w'] = w
    T[i] = d
    return i

def group(gid, title, ids):
    G.append({'id': gid, 'title': title, 'ids': ids})

group('device', 'הטרנזיסטור: אזורים וזרם', [
 it('regions', r'אזורי העבודה (NMOS; ב-PMOS בערכים מוחלטים)',
    r'\[\begin{gathered}V_{OV}=V_{GS}-V_{TH}\\\text{sat: }V_{DS}\ge V_{OV}\qquad\text{triode: }V_{DS}<V_{OV}\end{gathered}\]',
    r'קטעון כש-\(V_{GS}<V_{TH}\). דיודה (שער מחובר ל-drain) תמיד ברוויה, כי \(V_{DS}=V_{GS}\).'),
 it('I_sat', r'זרם ברוויה', r'\[I_D=\tfrac12\mu_nC_{ox}\frac WL\,V_{OV}^2\,(1+\lambda V_{DS})\]', r'square law: הזרם ריבועי ב-\(V_{OV}\), ולכן שינוי קטן ב-\(V_{TH}\) משנה אותו הרבה.'),
 it('I_triode', r'זרם ב-triode, ונגד ב-deep triode',
    r'\[\begin{gathered}I_D=\mu_nC_{ox}\frac WL\Big[V_{OV}V_{DS}-\tfrac12V_{DS}^2\Big]\\R_{on}=\frac{1}{\mu_nC_{ox}\frac WLV_{OV}}\end{gathered}\]',
    r'\(R_{on}\) רק כש-\(V_{DS}\ll2V_{OV}\).'),
 it('vth_body', r'מתח הסף עם body effect', r'\[V_{TH}=V_{TH0}+\gamma\big(\sqrt{2\Phi_F+V_{SB}}-\sqrt{2\Phi_F}\big)\]'),
 it('pmos', r'PMOS', None, r'\(\mu_p\approx0.5\mu_n\). מוליך כש-\(V_{SG}>|V_{TH}|\), ברוויה כש-\(V_{SD}\ge|V_{OV}|\). ה-DC נמדד מ-\(V_{DD}\) כלפי מטה. n-well מחובר ל-source = אין body effect.'),
])

group('smallsig', 'אות קטן', [
 it('model', r'מודל האות הקטן', r'\[i_d=g_m\,v_{gs}+g_{mb}\,v_{bs}+\frac{v_{ds}}{r_o}\]', r'בין השער ל-source נתק. מקורות DC הופכים לאדמת AC; מקור זרם אידיאלי = נתק.'),
 it('method', r'התנגדות של הדק: מקור בדיקה', r'\[R=\frac{v_x}{i_x}\]', r'מאפסים את הכניסה, שמים \(v_x\) בהדק, כותבים KCL. מקורות תלויים נשארים פעילים.'),
 it('gm', r'\(g_m\) ברוויה (שלוש צורות)', r'\[\begin{aligned}g_m&=\mu_nC_{ox}\frac WLV_{OV}\\&=\frac{2I_D}{V_{OV}}=\sqrt{2\mu_nC_{ox}\frac WLI_D}\end{aligned}\]', r'ברוויה וב-square law. באותו זרם: \(g_m\propto\sqrt{\mu W/L}\) וגם \(g_m\propto1/V_{OV}\).'),
 it('ro', r'\(r_o\) וההגבר הפנימי', r'\[\begin{gathered}r_o=\frac{1}{g_{ds}}=\frac{1}{\lambda I_D}\qquad \lambda\propto\frac1L\\A=g_mr_o=\frac{g_m}{g_{ds}}\end{gathered}\]'),
 it('gmb', r'\(g_{mb}\) (body effect)', r'\[g_{mb}=\eta\,g_m\]', r'משנה משהו רק כשה-source לא מחובר ל-bulk ו-\(v_{bs}\) זז עם האות. PMOS עם well ל-source: \(g_{mb}=0\).'),
])

group('looking', 'מה רואים לתוך כל הדק', [
 it('into_gate', r'לתוך השער', r'\[R=\infty\]'),
 it('into_drain', r'לתוך ה-drain, כשב-source יש \(R_S\)', r'\[R=r_o+\big[1+(g_m+g_{mb})r_o\big]R_S\ \approx\ g_mr_o\,R_S\]', r'השער באדמת AC. עם \(R_S=0\): \(r_o\).'),
 it('into_source', r'לתוך ה-source, כשב-drain יש \(R_D\)', r'\[R=\frac{r_o+R_D}{1+(g_m+g_{mb})r_o}\ \approx\ \frac{1}{g_m+g_{mb}}\]', r'השער באדמת AC. הקירוב רק כש-\(R_D\ll r_o\).'),
 it('diode', r'דיודה (שער מחובר ל-drain)', r'\[R=\frac{1}{g_m+g_{mb}}\parallel r_o\ \approx\ \frac{1}{g_m}\]', r'\(g_{mb}\) נעלם כשה-source מחובר ל-bulk (או באדמה יחד איתו).'),
 it('identify_load', r'איך מזהים עומס PMOS', None, r'לפי השער של העומס: מחובר ל-drain של עצמו = דיודה (\(1/g_m\)); ל-\(V_b\) קבוע = מקור זרם (\(r_o\)); ל-\(V_b\) נמוך = triode (\(R_{on}\)); לכניסה = מהפך, ואז גם העומס מגביר.'),
])

group('gain', 'הגבר', [
 it('Av', r'כל שלב', r'\[A_v=-G_m\,R_{out}\]', r'\(G_m\) = זרם הקצר ביציאה חלקי \(v_{in}\). \(R_{out}\) = כל מה שמחובר לצומת היציאה, במקביל.'),
 it('node_gain', r'הגבר לכל צומת drain (שיטה מהירה)', r'\[\frac{v_{node}}{v_{in}}=-g_m\cdot R_{node}\]', r'\(g_m\) של הטרנזיסטור שהכניסה בשער שלו. \(R_{node}\) = כל מה שרואים מהצומת הזה, במקביל (הלבנים של "מה רואים לתוך כל הדק"). עובד לכל צומת, לא רק ליציאה.'),
 it('parallel', r'נגדים במקביל ומחלק', r'\[\begin{gathered}R_1\parallel R_2=\frac{R_1R_2}{R_1+R_2}\\v_{in}=v_{sig}\frac{R_{in}}{R_{in}+R_{sig}}\end{gathered}\]'),
 it('gm_degen', r'\(G_m\) עם נגד ב-source', r'\[G_m=\frac{g_m}{1+(g_m+g_{mb})R_S}\]', r'עם \(\lambda=0\). בלי body effect: \(\frac{g_m}{1+g_mR_S}\). אותו פקטור מגדיל את ההתנגדות לתוך ה-drain.'),
 it('gm_sum', r'שני טרנזיסטורים עם אותה כניסה', r'\[G_m=g_{m1}+g_{m2}\]'),
 it('follower', r'follower (יציאה ב-source)', r'\[A_v=\frac{g_m\,R}{1+(g_m+g_{mb})R}\qquad R_{out}=R\parallel\frac{1}{g_m+g_{mb}}\]', r'\(R\) = כל מה שמחובר ל-source, במקביל. עם מקור זרם אידיאלי ובלי body effect: \(A_v=1\).'),
 it('cg', r'CG (כניסה ב-source)', r'\[i=\frac{v_{in}}{R_{sig}+R_{S,in}}\qquad v_{out}=i\cdot R_{out}\]', r'ההגבר חיובי. \(R_{S,in}\) מהלבנה "לתוך ה-source", עם העומס שב-drain.'),
 it('ripple', r'ripple מהספק', r'\[v_{out}=A_{dd}\cdot v_{dd}\]', r'שמים ripple \(v_{dd}\) על \(V_{DD}\), שאר המקורות קבועים, וכותבים KCL ביציאה. טרנזיסטור שה-source שלו על הספק והשער קבוע רואה \(v_{sg}=v_{dd}\).'),
])

group('miller', 'משפט מילר', [
 it('miller_cap', r'מילר לקבל בין שני צמתים', r'\[C_{in}=(1+|A|)\,C\qquad C_{out}\approx C\]', r'\(A\) = ההגבר בין שני הצדדים של הקבל (מהשער ל-drain של <b>אותו</b> טרנזיסטור), לא ההגבר של כל המגבר.'),
 it('miller_z', r'הצורה הכללית', r'\[Z_1=\frac{Z}{1-A}\qquad Z_2=\frac{Z}{1-1/A}\]'),
 it('coupling', r'צימוד לשכן (אותו מילר)', r'\[C_{eff}=C_c\Big(1-\frac{dV_B/dt}{dV_A/dt}\Big)\]', r'שכן סטטי: \(C_c\); מתחלף עם: 0; מתחלף נגד: \(2C_c\).'),
])

group('headroom', 'Headroom ו-swing', [
 it('sat_need', r'כל טרנזיסטור ברוויה', r'\[|V_{DS}|\ge|V_{OV}|\]'),
 it('diode_vgs', r'דיודה', r'\[|V_{GS}|=|V_{TH}|+|V_{OV}|\]', r'נכבית כש-\(|V_{GS}|\) יורד ל-\(|V_{TH}|\).'),
 it('limits', r'גבולות היציאה', r'\[\begin{gathered}V_{out,max}=V_{DD}-\sum_{\text{above}}|V_{DS,min}|\\V_{out,min}=\sum_{\text{below}}V_{DS,min}\end{gathered}\]', r'סוכמים את המתח המינימלי של כל מה שמעל היציאה ומתחתיה.'),
 it('swing', r'swing סימטרי', r'\[V_{out,Q}\pm V_{sw}\ \text{inside}\ [V_{out,min},\,V_{out,max}]\]'),
 it('gain_dc', r'הגבר מול מתח DC', r'\[|A_v|=g_mR=\frac{2I_DR}{V_{OV}}=\frac{2V_R}{V_{OV}}\]', r'\(V_R=I_DR\) = מתח ה-DC על העומס.'),
 it('sf_shift', r'הזזת רמה ב-follower', r'\[\text{NMOS: }V_{out}=V_{in}-V_{GS}\qquad \text{PMOS: }V_{out}=V_{in}+|V_{GS}|\]'),
])

group('timing', 'תזמון', [
 it('skew', r'skew', r'\[s=T_{\Delta2}-T_{\Delta1}\]', r'חיובי = השעון מגיע לקולט מאוחר יותר.'),
 it('setup', r'setup (המסלול הארוך)', r'\[T_{clk}\ge T_{VD1}+T_{D,max}+T_{su2}-s\]'),
 it('hold', r'hold (המסלול הקצר)', r'\[T_{VD1}+T_{D,min}>T_{H2}+s\]', r'\(T_{clk}\) לא מופיע בתנאי.'),
 it('window', r'חלון הדגימה', r'\[D\ \text{stable on}\ [-t_{su},\,+t_h]\ \text{around the edge}\]'),
 it('latch', r'latch פעיל בנמוך', r'\[q^+=\overline{CLK}\cdot D+CLK\cdot q\]', r'שקוף כש-CLK=0, מחזיק כש-CLK=1. בלי משוב, q צומת דינמי: נשמר רק כמטען.'),
 it('latch_steps', r'בניית ה-latch', None, r'משוב חלש = צומת סטטי שעדיין אפשר לכתוב; pass gate במשוב = בלי contention בכתיבה; buffer ביציאה ובכניסה = בידוד מרעש ומ-glitches.'),
])

group('steering', 'מתגים, מטען ומחלקים', [
 it('conductance', r'חוזק = מוליכות', r'\[N_{series}=\frac{N_1N_2}{N_1+N_2}\qquad N_{parallel}=N_1+N_2\]'),
 it('charge', r'שימור מטען', r'\[V=\frac{\sum C_iV_i}{\sum C_i}\]', r'המטען הכולל לפני החיבור = אחריו, כשאף דוחף לא מחזיק את הצמתים.'),
 it('divider', r'מחלק התנגדויות (contention)', r'\[V=V_{DD}\frac{R_{down}}{R_{up}+R_{down}}\]', r'משווים לסף המיתוג של מי שקורא את הצומת.'),
])

group('wires', 'חוטים', [
 it('wire_R', r'התנגדות', r'\[R=\frac{\rho L}{HW}=R_\square\frac{L}{W}\]', r'\(L/W\) = מספר הריבועים.'),
 it('wire_C', r'קיבול', r'\[C\approx C_A\cdot A+C_P\cdot P\qquad A=WL\qquad P=2(L+W)\]'),
 it('rc', r'השהיית RC', r'\[\begin{gathered}t_{50}\approx0.69\,RC\ (\text{lumped})\\t_{50}\approx0.38\,rcL^2\ (\text{distributed})\end{gathered}\]', r'מודל L שם את כל הקיבול אחרי כל ההתנגדות, ולכן מגזים; π ו-T קרובים לחוט האמיתי.'),
 it('elmore', r'Elmore', r'\[\tau_E=\sum_iR_i\,C_{down,i}\]', r'כל נגד <b>שעל המסלול</b> למטרה, כפול כל הקיבול שאחריו (כולל ענפים צדדיים).'),
 it('repeaters', r'repeaters', r'\[t=\frac{t_{wire}}{k}+(k-1)\,t_{rep}\]', r'השהיית חוט \(\propto L^2\): קטע קצר פי \(k\) מהיר פי \(k^2\).'),
 it('loop', r'אינדוקטנס לולאה', r'\[L_{loop}=L_{11}+L_{22}-2M\]', r'מוגדר רק ללולאה; חזרה קרובה מגדילה את \(M\).'),
 it('tline', r'קו תמסורת', r'\[Z_0\approx\sqrt{\frac lc}\qquad t_f=L\sqrt{lc}\]', r'לקו עם הפסדים נמוכים.'),
 it('skin', r'skin depth', r'\[\delta\propto\frac{1}{\sqrt f}\ \Rightarrow\ f=f_0\Big(\frac{\delta_0}{\delta}\Big)^2\]', r'משפיע כש-\(\delta<H/2\).'),
])

group('process', 'Layout, תהליך ו-scaling', [
 it('layout', r'קריאת layout', None, r'poly שחוצה active = טרנזיסטור. \(L\) = רוחב ה-poly לאורך הזרם, \(W\) = הדיפוזיה לאורך השער. contacts רק בקצוות = טור; S/D לסירוגין = מקביל ו-\(W\) מתחבר. n-well = PMOS.'),
 it('fingers', r'אצבעות במקביל', r'\[W_{tot}=n_f\cdot W\qquad \text{regions}=n_f+1\]'),
 it('nand', r'NAND ו-NOR', None, r'NAND: PMOS במקביל, NMOS בטור. NOR: PMOS בטור, NMOS במקביל.'),
 it('layout_caps', r'קיבולים מה-layout', r'\[C_{out}=C_{diff}WX+C_{jsw}(2W+2X)+\ldots\]', r'\(X\) = אורך דיפוזיית ה-drain.'),
 it('process', r'סדר התהליך', None, r'n-well, ‏active, ‏poly, השתלות n+/p+, ‏contacts, מתכת. poly לפני ההשתלות = self-aligned gate.'),
 it('checks', r'בדיקות', None, r'DRC = גיאומטריה (רוחב, מרווח, הארכה), לא תזמון. LVS = התאמה לסכמה. OPC = עיוות מכוון של המסכה, אחרי tape-out.'),
 it('dennard', r'Dennard (הכל קטן פי \(\kappa\))', r'\[\begin{gathered}\tau\to\frac1\kappa\qquad P_{dev}\to\frac{1}{\kappa^2}\\\frac{N}{A}\to\kappa^2\qquad \frac PA=\text{const}\end{gathered}\]'),
])

group('mirror', 'מראות זרם', [
 it('mirror', r'יחס ההעתקה', r'\[\frac{I_{out}}{I_{REF}}=\frac{(W/L)_{out}}{(W/L)_{ref}}\cdot\frac{1+\lambda V_{DS,out}}{1+\lambda V_{DS,ref}}\]', r'הדיודה מייצרת את \(V_{GS}\) מתוך \(I_{REF}\), ו-\(V_{GS}\) הזה מועתק. בשרשרת היחסים מוכפלים.'),
 it('mirror_ss', r'המראה באות קטן', r'\[R_{in}\approx\frac{1}{g_{m1}}\qquad \frac{i_{out}}{i_{in}}=\frac{(W/L)_2}{(W/L)_1}\qquad R_{out}=r_{o2}\]'),
 it('vmin', r'מתח יציאה מינימלי', r'\[\text{simple: }V_{OV}\qquad \text{cascode: }2V_{OV}+V_{TH}\qquad \text{LV: }2V_{OV}\]'),
 it('lv_window', r'חלון \(V_b\) ב-low-voltage cascode', r'\[V_{GS0}+V_{OV1}\le V_b\le V_{GS1}+V_{TH0}\]', r'למטה: הטרנזיסטור התחתון ברוויה; למעלה: העליון ברוויה.'),
 it('fight', r'שני מקורות זרם באותו צומת', r'\[\Delta V_{out}=\Delta I\cdot R_{node}\]', r'בלי משוב היציאה בורחת למסילה. עומס self-biased: דיודה ב-DC, מקור זרם באות.'),
 it('mirror_bias', r'הטיה ממראה עם נגדים ב-source', r'\[V_{GS1}+I_1R_1=V_{GS2}+I_2R_2\]', r'כש-\(\frac{(W/L)_1}{(W/L)_2}=\frac{I_1}{I_2}\), ה-\(V_{GS}\) שווים ונשאר \(I_1R_1=I_2R_2\).'),
])

Q_TOOLS = {
 1: ['diode', 'model', 'method'], 2: ['identify_load', 'gm_sum'], 3: ['gm_degen', 'into_drain', 'Av'],
 4: ['Av', 'gm', 'pmos'], 5: ['follower', 'gmb'], 6: ['latch'], 7: ['hold', 'setup'],
 8: ['wire_R'], 9: ['loop'], 10: ['layout'], 11: ['process'], 12: ['checks'],
 13: ['mirror'], 14: ['mirror', 'I_sat'], 15: ['Av', 'diode', 'gm'], 16: ['Av', 'ro', 'parallel'],
 17: ['ripple', 'model'], 18: ['gm_degen', 'Av'], 19: ['into_drain', 'into_source'], 20: ['sat_need', 'limits'],
 21: ['gain_dc', 'limits', 'swing'], 22: ['diode_vgs', 'sat_need', 'limits'], 23: ['into_source'],
 24: ['Av', 'diode', 'parallel'], 25: ['gm_degen', 'gm', 'limits'], 26: ['cg', 'into_source'],
 27: ['follower', 'parallel'], 28: ['latch'], 29: ['latch_steps'], 30: ['window'], 31: ['setup', 'skew'],
 32: ['conductance'], 33: ['charge'], 34: ['wire_C'], 35: ['coupling'], 36: ['rc'], 37: ['tline'],
 38: ['skin'], 39: ['elmore'], 40: ['layout'], 41: ['layout', 'fingers'], 42: ['dennard'], 43: ['checks'],
 44: ['layout_caps'], 45: ['I_sat'], 46: ['mirror'], 47: ['mirror'], 48: ['vmin', 'sat_need'],
 49: ['mirror_bias'], 50: ['fight', 'Av', 'parallel'], 51: ['vmin'], 52: ['mirror_ss', 'parallel'],
 53: ['gm', 'diode_vgs', 'limits', 'swing'], 54: ['node_gain', 'into_source', 'miller_cap'],
 55: ['cg', 'into_source'], 56: ['sf_shift', 'sat_need'], 57: ['setup', 'hold', 'skew'], 58: ['divider'],
 59: ['elmore'], 60: ['repeaters', 'rc'], 61: ['layout', 'nand'], 62: ['layout', 'fingers'],
 63: ['lv_window', 'sat_need'], 64: ['mirror', 'node_gain'],
}
assert sorted(Q_TOOLS) == list(range(1, 65))
for q, ids in Q_TOOLS.items():
    for i in ids: assert i in T, (q, i)

def fixlt(o):
    if isinstance(o, str): return re.sub(r'<(?!/?b>)', r'\\lt ', o)
    if isinstance(o, list): return [fixlt(x) for x in o]
    if isinstance(o, dict): return {k: fixlt(v) for k, v in o.items()}
    return o
T = fixlt(T)
heb = re.compile(r'[\u0590-\u05FF]')
for i in T.values():
    for t in re.findall(r'\\text\{([^}]*)\}', i.get('f', '')):
        assert not heb.search(t), t
open('/home/claude/vlsi-quiz2-prep/general.js', 'w', encoding='utf-8').write(
    '/* General equations panel. Generated by tools/gen_general.py.\n'
    '   GENERAL_TOOLS: every general tool; GENERAL_GROUPS: the library by topic; Q_TOOLS: the tools each question needs. */\n'
    'window.GENERAL_TOOLS = ' + json.dumps(T, ensure_ascii=False, indent=1) + ';\n'
    'window.GENERAL_GROUPS = ' + json.dumps(G, ensure_ascii=False) + ';\n'
    'window.Q_TOOLS = ' + json.dumps({str(k): v for k, v in Q_TOOLS.items()}) + ';\n')
print('tools', len(T), 'groups', len(G))
