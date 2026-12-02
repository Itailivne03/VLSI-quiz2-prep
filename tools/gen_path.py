# Generates path.js for the VLSI 2 site: formula-sheet path with one card per circuit case.
# Every case says which circuit it is (with a drawing), the formulas, and when they hold.
import json

F = 'assets/figs/'

def case(name, fig, circuit, formulas, cond=None):
    d = {'name': name, 'circuit': circuit, 'formulas': formulas}
    if fig: d['fig'] = F + fig + '.png'
    if cond: d['cond'] = cond
    return d

P = []

P.append(dict(key='5.2–5.7', pdfPage=5, title='עומסים אקטיביים: דיודה, מקור זרם, triode ומהפך',
 points=[
  r'איך מזהים את העומס: מסתכלים לאן מחובר השער של העומס M2 (בכחול בשרטוטים). ל-drain של עצמו, כלומר ליציאה: דיודה. למתח קבוע \(V_b\): מקור זרם. ל-\(V_b\) נמוך: triode. לכניסה, יחד עם השער של M1: מהפך.',
  r'בכל המקרים של הסעיף M1 הוא NMOS בחיבור CS (הכניסה בשער, ה-source באדמה), העומס M2 הוא PMOS מ-\(V_{DD}\), והיציאה בצומת ה-drains. עם עומס חיצוני \(R_L\) ביציאה מוסיפים אותו במקביל להתנגדות היציאה.',
  r'נקודת העבודה: דיודה מטה את עצמה (self-biased); במקור זרם היא לא מוגדרת וצריך משוב; במהפך היא רגישה מאוד ל-PVT.',
 ],
 cases=[
  case(r'טרנזיסטור מחובר כדיודה (diode-connected)', 'm2c_diode',
   r'השער מקוצר ל-drain (הקו הכחול), וה-source ב-\(V_{DD}\), שהוא אדמת AC. מסתכלים לתוך הצומת המשותף של השער וה-drain (החץ). מאחר ש-\(v_{gs}=v_x\), הטרנזיסטור מתנהג כנגד, והוא תמיד ברוויה כי \(V_{DS}=V_{GS}\).',
   [r'\[R_{diode}=\frac{1}{g_m+g_{mb}}\parallel r_o\ \xrightarrow{\ r_o\gg1/g_m,\ \text{source at bulk}\ }\ \frac{1}{g_m}\]'],
   r'הצורה \(1/g_m\) רק כש-\(r_o\gg1/g_m\) וה-source מחובר ל-bulk (PMOS שה-well שלו מחובר ל-source, כמו בשרטוט). אם ה-source לא ב-bulk וזז עם האות (למשל דיודת NMOS שה-source שלה ביציאה), \(g_{mb}\) נשאר: \(\frac{1}{g_m+g_{mb}}\).'),
  case(r'CS עם עומס דיודה (A)', 'm2c_load_a',
   r'M1 (NMOS): הכניסה \(v_{in}\) בשער, ה-source באדמה. העומס M2 (PMOS) מ-\(V_{DD}\) ל-drain של M1, והשער של M2 מחובר ל-drain של עצמו, כלומר ליציאה. M2 מתנהג כנגד קטן, בערך \(1/g_{m2}\).',
   [r'\[A_v=-g_{m1}\Big(\frac{1}{g_{m2}+g_{mb2}}\parallel r_{o1}\parallel r_{o2}\Big)\ \xrightarrow{\ \lambda=0,\ g_{mb2}=0\ }\ -\frac{g_{m1}}{g_{m2}}\]',
    r'\[-\frac{g_{m1}}{g_{m2}}=-\sqrt{\frac{\mu_n(W/L)_1}{\mu_p(W/L)_2}}=-\frac{|V_{OV2}|}{V_{OV1}}\qquad R_{out}\approx\frac{1}{g_{m2}}\qquad R_{in}=\infty\]'],
   r'הצורה \(-g_{m1}/g_{m2}\) רק עם \(\lambda=0\) ובלי body effect בעומס (PMOS שה-well שלו מחובר ל-source). אם העומס הוא דיודת NMOS שה-source שלה ביציאה, נשאר \(g_{mb2}\): \(-g_{m1}/(g_{m2}+g_{mb2})\). השורש ויחס ה-overdrives מניחים square law ואותו זרם בשניהם; \(\mu_n/\mu_p\) מופיע רק כש-M1 הוא NMOS ו-M2 הוא PMOS.'),
  case(r'CS עם עומס מקור זרם (B)', 'm2c_load_b',
   r'M1 כמו קודם. השער של M2 (PMOS) מחובר למתח קבוע \(V_b\), ולכן באות קטן \(v_{sg2}=0\) ו-M2 הוא רק \(r_{o2}\) מהיציאה ל-\(V_{DD}\) (אדמת AC). שני הטרנזיסטורים ברוויה.',
   [r'\[A_v=-g_{m1}(r_{o1}\parallel r_{o2})=-\frac{g_{m1}}{g_{ds1}+g_{ds2}}\qquad R_{out}=r_{o1}\parallel r_{o2}\qquad R_{in}=\infty\]',
    r'\[\xrightarrow{\ g_{m1}=g_{m2}\ }\ A_v=-\frac{A_1A_2}{A_1+A_2},\qquad A=\frac{g_m}{g_{ds}}=g_mr_o\ \ (\text{intrinsic gain of each device})\]'],
   r'הנוסחה הראשונה נכונה תמיד, כל עוד \(V_b\) קבוע ושני הטרנזיסטורים ברוויה. הצורה \(\frac{A_1A_2}{A_1+A_2}\) רק כש-\(g_{m1}=g_{m2}\) (אותו זרם ואותו \(g_m/I_D\)), כמו בטבלת ההתקן: מחלקים מונה ומכנה ב-\(g_m\). עם \(R_L\) ביציאה: \(-g_{m1}(r_{o1}\parallel r_{o2}\parallel R_L)\).'),
  case(r'CS עם עומס triode (C)', 'm2c_load_c',
   r'השער של M2 במתח \(V_b\) נמוך מספיק כדי ש-M2 יישאר בליניארי עמוק (deep triode) לאורך כל ה-swing, ולכן הוא מתנהג כנגד \(R_{on2}\).',
   [r'\[R_{on2}=\frac{1}{\mu_pC_{ox}(W/L)_2\,(V_{DD}-V_b-|V_{THP}|)}\qquad A_v=-g_{m1}(R_{on2}\parallel r_{o1})\ \xrightarrow{\ R_{on2}\ll r_{o1}\ }\ -g_{m1}R_{on2}\]'],
   r'רק כש-M2 ב-deep triode לאורך כל ה-swing (\(V_{SD2}\ll2|V_{OV2}|\)). \(R_{on2}\) תלוי ב-\(\mu_pC_{ox}\), ב-\(V_b\) וב-\(V_{THP}\), ולכן ההגבר משתנה עם PVT.'),
  case(r'מהפך כמגבר (D)', 'm2c_load_d',
   r'הכניסה מחוברת לשני השערים יחד (הקו הכחול), ולכן גם M2 (PMOS) מקבל את האות: שני הטרנזיסטורים הופכים את \(v_{in}\) לזרם, והזרמים שלהם מתחברים ביציאה.',
   [r'\[G_m=g_{m1}+g_{m2}\qquad R_{out}=r_{o1}\parallel r_{o2}\qquad A_v=-(g_{m1}+g_{m2})(r_{o1}\parallel r_{o2})\]',
    r'\[I_{bias}\propto(V_{DD}-V_{TH1}-|V_{TH2}|)^2\quad(\text{set only by }V_{DD}\text{ and }V_{TH})\]'],
   r'רק כששני הטרנזיסטורים ברוויה, וזה קורה רק בטווח צר של כניסות סביב נקודת המיתוג של המהפך.'),
  case(r'ripple על הספק בעומס מקור זרם (\(A_{dd}\))', 'm2_add',
   r'אותו CS עם עומס מקור זרם (B), אבל על \(V_{DD}\) יש ripple קטן \(v_{dd}\) (מקור בטור לספק). השער של M2 קבוע ביחס לאדמה והכניסה שקטה (\(v_{in}=0\)), ולכן כל ה-ripple נופל על \(V_{SG2}\): \(v_{sg2}=v_{dd}\). ‏\(A_{dd}\) הוא ההגבר מהספק ליציאה, כלומר כמה מה-ripple מגיע ליציאה.',
   [r'\[v_{out}=A_{dd}\cdot v_{dd}\qquad A_{dd}=\frac{v_{out}}{v_{dd}}=\Big(g_{m2}+\frac{1}{r_{o2}}\Big)(r_{o1}\parallel r_{o2})\]',
    r'\[\text{KCL at the output: }\ g_{m2}v_{dd}+\frac{v_{dd}-v_{out}}{r_{o2}}=\frac{v_{out}}{r_{o1}}\qquad \xrightarrow{\ V_b\text{ tracks }V_{DD}\ }\ A_{dd}=\frac{r_{o1}}{r_{o1}+r_{o2}}\]'],
   r'עם \(V_b\) קבוע ביחס לאדמה \(A_{dd}>1\): ה-ripple מוגבר. בדוגמת ההרצאה \(g_{m2}r_{o2}=30\) ו-\(r_{o1}=r_{o2}\) נותנים \(A_{dd}=15.5\), ולכן 10mV על הספק מופיעים ביציאה כ-155mV. אם \(V_b\) עוקב אחרי \(V_{DD}\) (מראה שמחוברת ל-\(V_{DD}\)), \(v_{sg2}=0\) ונשאר רק המחלק.'),
 ],
 ids=[1, 2, 15, 16, 17, 24]))

P.append(dict(key='5.8–5.10', pdfPage=8, title='Degeneration והטרנזיסטור כשנאי התנגדות',
 points=[
  r'אותו פקטור, \(1+g_mR_S\) (עם body effect: \(1+(g_m+g_{mb})R_S\)), מקטין את ההגבר ומגדיל את ההתנגדות לתוך ה-drain.',
  r'"שנאי התנגדות": מלמטה למעלה הטרנזיסטור מכפיל התנגדות בערך פי \(g_mr_o\); מלמעלה למטה הוא מחלק אותה. זה הכלי של ה-cascode ושל המראות.',
 ],
 cases=[
  case(r'CS מנוון (CS עם נגד \(R_S\) ב-source)', 'm2c_degen',
   r"M1 (NMOS): הכניסה בשער, נגד \(R_S\) בין ה-source לאדמה (בלי קבל עוקף), ‏\(R_D\) מ-\(V_{DD}\) ל-drain, והיציאה ב-drain. ה-bulk באדמה. \(R_L\) הוא עומס אופציונלי ביציאה, ו-\(R_{sig}\), \(R_G\) הם התנגדות מקור האות ונגד ההטיה בשער (גם הם אופציונליים). נסמן \(R_D'=R_D\parallel R_L\); בלי \(R_L\), ‏\(R_D'=R_D\).",
   [r"\[A_v=\frac{v_{out}}{v_{sig}}=-\frac{g_mR_D'}{1+(g_m+g_{mb})R_S+\dfrac{R_S+R_D'}{r_o}}\cdot\frac{R_G}{R_G+R_{sig}}\]",
    r'\[\xrightarrow{\ \lambda=\gamma=0,\ \text{no }R_G,R_{sig},R_L\ }\ A_v=-\frac{g_mR_D}{1+g_mR_S}=-\frac{R_D}{R_S+1/g_m}\ \xrightarrow{\ g_mR_S\gg1\ }\ -\frac{R_D}{R_S}\]',
    r'\[G_m=\frac{g_m}{1+g_mR_S}\qquad R_{out}=R_D\parallel\Big(\big[1+(g_m+g_{mb})R_S\big]r_o+R_S\Big)\qquad R_{in}=R_G\ \ (\infty\text{ without }R_G)\]'],
   r'הנוסחה הראשונה מלאה: כוללת \(r_o\), body effect, ‏\(R_L\) ומקור עם \(R_{sig}\). בלי \(R_G\) השער מחובר ישר ל-\(v_{in}\) ולא זורם זרם לשער, ולכן הגורם האחרון הוא 1. \(G_m=\frac{g_m}{1+g_mR_S}\) מניח \(\lambda=\gamma=0\). כש-\(g_mR_S\gg1\) ההגבר נקבע ביחס הנגדים: פחות רגיש ל-PVT וליניארי יותר, אבל קטן פי \(1+g_mR_S\).'),
  case(r'CG עם נגד \(R_S\) בטור לכניסה', 'm2_cg_rs',
   r'השער במתח קבוע \(V_b\) (אדמת AC). מקור האות \(v_{in}\) מחובר ל-source דרך נגד \(R_S\), ‏\(R_D\) מ-\(V_{DD}\) ל-drain, והיציאה ב-drain. ה-bulk באדמה, ולכן גם \(v_{bs}\) זז עם הכניסה ו-\(g_{mb}\) מוסיף להגבר.',
   [r'\[A_v=\frac{v_{out}}{v_{in}}=\frac{\big[(g_m+g_{mb})r_o+1\big]R_D}{r_o+(g_m+g_{mb})r_oR_S+R_S+R_D}\]',
    r'\[\xrightarrow{\ \lambda=0\ }\ A_v=\frac{R_D}{R_S+\frac{1}{g_m+g_{mb}}}\qquad \xrightarrow{\ \lambda=0,\ R_S=0\ }\ A_v=(g_m+g_{mb})R_D=g_m(1+\eta)R_D\]',
    r'\[R_{in}=\frac{r_o+R_D}{1+(g_m+g_{mb})r_o}\ \xrightarrow{\ R_D\ll r_o\ }\ \frac{1}{g_m+g_{mb}}\qquad R_{out}=R_D\parallel\Big(\big[1+(g_m+g_{mb})R_S\big]r_o+R_S\Big)\]'],
   r'ההגבר חיובי (לא הופך). \(R_S\) ו-\(R_{in}\) יוצרים מחלק מתח בכניסה, ולכן כש-\(R_S\gg\frac{1}{g_m+g_{mb}}\) ההגבר שואף ל-\(+R_D/R_S\). בניגוד ל-follower, כאן ה-body effect מגדיל את ההגבר.'),
  case(r'מסתכלים לתוך ה-drain (עם \(R_S\) ב-source)', 'm2c_into_drain',
   r'טרנזיסטור עם שער במתח קבוע (אדמת AC) ו-bulk באדמה, ונגד \(R_S\) בין ה-source לאדמה. שמים מקור בדיקה ב-drain (החץ) ומחשבים \(v_x/i_x\).',
   [r'\[R_{drain}=r_o+\big[1+(g_m+g_{mb})r_o\big]R_S\ \xrightarrow{\ g_mr_o\gg1,\ g_mR_S\gg1\ }\ g_mr_oR_S\]'],
   r'הקירוב רק כש-\(g_mr_o\gg1\), ‏\(g_mR_S\gg1\) ו-\(g_{mb}\ll g_m\). כש-\(R_S=0\) נשאר \(r_o\). זו ההגדלה שה-cascode משתמש בה (שם \(R_S=r_{o1}\)).'),
  case(r'מסתכלים לתוך ה-source (עם \(R_D\) ב-drain)', 'm2c_into_source',
   r'אותו טרנזיסטור, שער קבוע ו-bulk באדמה, ונגד \(R_D\) בין ה-drain ל-\(V_{DD}\) (אדמת AC). מקור הבדיקה ב-source (החץ).',
   [r'\[R_{source}=\frac{r_o+R_D}{1+(g_m+g_{mb})r_o}\ \xrightarrow{\ R_D\ll r_o\ }\ \frac{1}{g_m+g_{mb}}\]'],
   r'הקירוב \(\frac{1}{g_m+g_{mb}}\) רק כשהעומס ב-drain קטן בהרבה מ-\(r_o\). עם עומס גדול (למשל מקור זרם, \(R_D=r_{o2}\)) ההתנגדות לתוך ה-source גדלה. בלי body effect (\(g_{mb}=0\)): \(1/g_m\).'),
 ],
 ids=[3, 18, 19, 23]))

P.append(dict(key='5.11', pdfPage=10, title='Cascode',
 points=[
  r'M1 הופך מתח לזרם, ו-M2 מעביר את הזרם ליציאה ומגן על M1 מתנודות היציאה: \(\Delta V_X\approx\Delta V_{out}/(g_{m2}r_{o2})\).',
 ],
 cases=[
  case(r'Cascode עם עומס מקור זרם אידיאלי', 'm2c_cascode_cs',
   r'M1 (NMOS, CS): הכניסה בשער, ה-source באדמה. M2 (NMOS, CG) מעליו: השער ב-\(V_b\) קבוע, וה-source מחובר ל-drain של M1 (הצומת X). העומס הוא מקור זרם אידיאלי \(I_{bias}\) מ-\(V_{DD}\) (התנגדות אינסופית), והיציאה ב-drain של M2.',
   [r'\[R_{out}=\big[1+(g_{m2}+g_{mb2})r_{o2}\big]r_{o1}+r_{o2}\approx(g_{m2}+g_{mb2})\,r_{o2}\,r_{o1}\]',
    r'\[A_v\approx-g_{m1}R_{out}\approx-g_{m1}r_{o1}\cdot g_{m2}r_{o2}\ \xrightarrow{\ \text{same }g_mr_o,\ g_{mb}=0\ }\ -(g_mr_o)^2\]'],
   r'רק עם מקור זרם <b>אידיאלי</b> כעומס. M2 רואה את \(r_{o1}\) כנגד ב-source שלו, ולכן ההתנגדות לתוך ה-drain שלו מוכפלת בערך פי \(g_{m2}r_{o2}\).'),
  case(r'Cascode עם נגד \(R_D\) כעומס, ומילר על \(C_{GD1}\)', 'm2c_cascode_miller',
   r'אותו cascode, אבל העומס הוא נגד \(R_D\) מ-\(V_{DD}\) ל-drain של M2. בכחול הקבל \(C_{GD1}\) בין השער של M1 לצומת X.',
   [r'\[A_v=-g_{m1}\big(R_D\parallel R_{out}\big)\ \xrightarrow{\ R_D\ll R_{out}\ }\ -g_{m1}R_D\quad(\text{same as a plain CS})\]',
    r'\[\frac{v_X}{v_{in}}\approx-\frac{g_{m1}}{g_{m2}+g_{mb2}}\approx-1\]', r'\[C_{in}\approx C_{GS1}+\Big(1+\frac{g_{m1}}{g_{m2}}\Big)C_{GD1}\ \xrightarrow{\ g_{m1}=g_{m2}\ }\ C_{GS1}+2C_{GD1}\]'],
   r'ההגבר לצומת X הוא בערך \(-1\) כי ההתנגדות לתוך ה-source של M2 היא בערך \(1/g_{m2}\), וזה נכון רק כש-\(R_D\ll r_{o2}\). לכן מילר מכפיל את \(C_{GD1}\) רק פי 2, לעומת פי \(1+|A_v|\) ב-CS רגיל. עם עומס מקור זרם אידיאלי ההתנגדות לתוך ה-source של M2 גדלה, וההגבר ל-X גדל.'),
  case(r'Telescopic cascode (גם העומס cascode)', 'm2c_telescopic',
   r'cascode של NMOS (M1 עם הכניסה, M2 עם \(V_{b1}\)), ומעליו עומס שהוא cascode של PMOS: M4 מ-\(V_{DD}\) (שער ב-\(V_{b3}\)) הוא מקור הזרם, ו-M3 (שער ב-\(V_{b2}\)) מתחתיו מגן עליו. היציאה בצומת בין M2 ל-M3.',
   [r'\[R_{out,p}\approx g_{m3}r_{o3}r_{o4}\qquad A_v\approx-g_{m1}\big[(g_{m2}r_{o2}r_{o1})\parallel(g_{m3}r_{o3}r_{o4})\big]\ \xrightarrow{\ \text{equal }R_{out}\ }\ -\tfrac12(g_mr_o)^2\]',
    r'\[V_{out,min}=V_{OV1}+V_{OV2}\qquad V_{out,max}=V_{DD}-|V_{OV3}|-|V_{OV4}|\qquad \text{swing}=V_{DD}-4V_{OV}\]'],
   r'ה-\(\tfrac12\) רק כשההתנגדויות לתוך שני ה-cascodes שוות. ה-swing מניח אותו \(V_{OV}\) לכל ארבעת הטרנזיסטורים ומתחי bias שנבחרו לטווח המקסימלי.'),
 ],
 ids=[20, 54]))

P.append(dict(key='5.12', pdfPage=11, title='שלבים ב-PMOS: CS, CG ו-source follower',
 points=[
  r'בכל הסעיף ה-n-well של כל PMOS מחובר ל-source שלו, ולכן אין body effect (\(g_{mb}=0\)). מודל האות הקטן זהה ל-NMOS; ה-DC נמדד מ-\(V_{DD}\) והעומס תלוי לאדמה.',
  r'CS עדיין הופך; CG ו-follower לא הופכים. PMOS follower מזיז את הרמה למעלה ומקבל כניסות עד האדמה.',
 ],
 cases=[
  case(r'CS של PMOS עם \(R_D\) לאדמה', 'm2c_pmos_a',
   r'ה-source ב-\(V_{DD}\), הכניסה בשער, נגד \(R_D\) מה-drain לאדמה, והיציאה ב-drain.',
   [r'\[A_v=-g_m(R_D\parallel r_o)\ \xrightarrow{\ \lambda=0\ }\ -g_mR_D\qquad V_{out}=I_DR_D\le V_{DD}-|V_{OV}|\]'],
   r'ההגבר כמו ב-NMOS. ה-DC הפוך: \(V_{out}=I_DR_D\) נמדד מהאדמה, והטרנזיסטור ברוויה כל עוד \(V_{SD}\ge|V_{OV}|\), כלומר \(V_{out}\le V_{DD}-|V_{OV}|\).'),
  case(r'CS מנוון של PMOS (\(R_S\) מ-\(V_{DD}\) ל-source)', 'm2c_pmos_b',
   r'נגד \(R_S\) בין \(V_{DD}\) ל-source, הכניסה בשער, ‏\(R_D\) מה-drain לאדמה, והיציאה ב-drain.',
   [r'\[A_v=-\frac{g_mR_D}{1+g_mR_S+\frac{R_S+R_D}{r_o}}\ \xrightarrow{\ \lambda=0\ }\ -\frac{g_mR_D}{1+g_mR_S}=-\frac{R_D}{R_S+1/g_m}\qquad V_{out}\le V_{DD}-I_DR_S-|V_{OV}|\]'],
   r'ה-well מחובר ל-source, ולכן אין \(g_{mb}\) במכנה (בניגוד ל-NMOS עם bulk באדמה).'),
  case(r'CG של PMOS עם \(R_S\) בטור לכניסה', 'm2c_pmos_c',
   r'השער ב-\(V_b\) קבוע, מקור הכניסה נכנס דרך \(R_S\) ל-source, ‏\(R_D\) מה-drain לאדמה, והיציאה ב-drain.',
   [r'\[A_v=+\frac{R_D}{R_S+1/g_m}\qquad R_{in}=\frac{1}{g_m}\qquad \xrightarrow{\ R_S=0\ }\ A_v=g_mR_D\]'],
   r'בהנחת \(\lambda=0\) (או \(R_D\ll r_o\)) ו-well מחובר ל-source. \(R_{in}=1/g_m\) רק כשהעומס ב-drain קטן בהרבה מ-\(r_o\).'),
  case(r'CG של PMOS עם עומס מקור זרם', 'm2c_pmos_d',
   r'M1 (PMOS, CG): הכניסה ישר ל-source, ממקור מתח אידיאלי (בלי \(R_S\)), והשער ב-\(V_b\). העומס הוא מקור זרם NMOS ‏M2 עם התנגדות \(r_{o2}\), והיציאה בצומת ה-drains.',
   [r'\[A_v=(1+g_{m1}r_{o1})\frac{r_{o2}}{r_{o1}+r_{o2}}\qquad R_{in}=\frac{r_{o1}+r_{o2}}{1+g_{m1}r_{o1}}\]'],
   r'כאן חייבים את \(r_o\): העומס \(r_{o2}\) לא קטן מ-\(r_{o1}\), ולכן \(R_{in}\) כבר לא \(1/g_m\). עם \(r_{o1}=r_{o2}\): \(R_{in}\approx2/g_{m1}\).'),
  case(r'Source follower של PMOS', 'm2c_pmos_e',
   r'M1 (PMOS): הכניסה בשער, ה-drain באדמה, והיציאה ב-source. מעליו מקור זרם M2 (PMOS, שער ב-\(V_b\)) מ-\(V_{DD}\), או נגד \(R_S\) מ-\(V_{DD}\) במקומו.',
   [r'\[V_{out}=V_{in}+|V_{GS1}|\qquad A_v=\frac{g_mR_S}{1+g_mR_S}\ \xrightarrow{\ R_S\to\infty\ (\text{ideal current source})\ }\ 1\qquad R_{out}=R_S\parallel\frac{1}{g_m}\]',
    r'\[-|V_{TH1}|\le V_{in}\le V_{DD}-|V_{OV2}|-|V_{GS1}|\]'],
   r'בהנחת \(\lambda=0\) ו-well מחובר ל-source, ולכן ההגבר 1 עם מקור זרם (ב-NMOS follower עם bulk באדמה: \(\frac{1}{1+\eta}\)). הגבול העליון של הכניסה בא ממקור הזרם M2, שצריך \(|V_{OV2}|\) כדי להישאר ברוויה.'),
 ],
 ids=[4, 25, 26, 55, 5, 27, 56]))

P.append(dict(key='5.13', pdfPage=12, title='Headroom והגבר מקסימלי',
 points=[
  r'תמיד מורידים את ה-swing; התשובה שמתעלמת ממנו היא המסיח.',
  r'הגבול התחתון של היציאה: ב-CS \(V_{out}\ge V_{OV1}\) (M1 ברוויה), וב-cascode של NMOS \(V_{OV1}+V_{OV2}\).',
 ],
 cases=[
  case(r'CS עם נגד \(R_D\): הגבר מקסימלי עם swing סימטרי', 'm2c_cs_rd',
   r'M1 (NMOS): הכניסה בשער, ה-source באדמה, ‏\(R_D\) מ-\(V_{DD}\) ל-drain, והיציאה ב-drain. היציאה צריכה לנוע \(\pm V_{sw}\) סביב נקודת העבודה, ו-M1 חייב להישאר ברוויה גם בשפל.',
   [r'\[|A_v|=g_mR_D=\frac{2I_DR_D}{V_{OV}}=\frac{2V_{RD}}{V_{OV}}\qquad V_{out,Q}-V_{sw}\ge V_{OV}\ \Rightarrow\ V_{RD}\le V_{DD}-V_{OV}-V_{sw}\]'],
   r'square law ו-\(\lambda=0\) (\(R_D\ll r_o\)). \(V_{RD}=I_DR_D\) הוא מתח ה-DC שנופל על הנגד.'),
  case(r'CS עם עומס דיודה: הגבר מקסימלי עם swing', 'm2c_load_a',
   r'עומס דיודה PMOS (A) מעל CS של NMOS, עם swing סימטרי \(\pm V_{sw}\), ושני הטרנזיסטורים ברוויה בכל הטווח.',
   [r'\[|A_v|=\frac{|V_{OV2}|}{V_{OV1}}\qquad V_{out,Q}=V_{DD}-|V_{TH2}|-|V_{OV2}|\]',
    r'\[V_{sw}\le|V_{OV2}|\le V_{DD}-|V_{TH2}|-V_{sw}-V_{OV1}\]'],
   r'square law, ‏\(\lambda=0\), בלי body effect ואותו זרם. למעלה: M2 נכבה ב-\(V_{DD}-|V_{TH2}|\), ולכן \(|V_{OV2}|\ge V_{sw}\). למטה: M1 צריך \(V_{OV1}\).'),
  case(r'היציאה המקסימלית לפי סוג העומס', 'm2_headroom',
   r'CS של NMOS עם ארבעה עומסים אפשריים מ-\(V_{DD}\): ‏(a) דיודה, ‏(b) מקור זרם, ‏(c) triode, ‏(d) cascode של PMOS.',
   [r'\[\text{(a) diode: }V_{DD}-|V_{TH2}|\qquad \text{(b) current source: }V_{DD}-|V_{OV2}|\]',
    r'\[\text{(c) triode: }V_{DD}\qquad \text{(d) PMOS cascode: }V_{DD}-|V_{OV3}|-|V_{OV4}|\]'],
   r'כל טרנזיסטור ברוויה "לוקח" לפחות \(|V_{OV}|\). הדיודה נכבית כש-\(V_{SG2}=|V_{TH2}|\), ולכן הולך לאיבוד threshold שלם. לעומס triode אין תנאי רוויה.'),
 ],
 ids=[22, 21, 53]))

P.append(dict(key='6.1–6.2', pdfPage=13, title='Latch, flip-flop, setup ו-hold',
 points=[
  r'צומת דינמי: ב-hold אף אחד לא דוחף אותו, ודליפה משנה אותו.',
  r'משוב חלש = סטטי ועדיין אפשר לכתוב; pass gate במשוב = בלי contention; buffers = בידוד מרעש.',
  r'latch משתנה לאורך כל הפאזה השקופה; flip-flop רק בקצה.',
 ],
 cases=[
  case(r'D latch פעיל בנמוך (בלי משוב)', 'l6_latch_basic',
   r'pass gate שנשלט בשעון ואחריו מהפך. q הוא הצומת שבין ה-pass gate למהפך, והיציאה Q#. כש-CLK=0 ה-pass gate מוליך וה-latch שקוף (q עוקב אחרי D); כש-CLK=1 הוא לא מוליך ו-q מחזיק.',
   [r'\[q^+=\overline{CLK}\cdot D+CLK\cdot q\qquad Q\#=\overline{q}\]'],
   r'זה ה-latch הפשוט ביותר, בלי משוב: q הוא צומת דינמי, וב-hold הערך נשמר רק כמטען על הקיבול.'),
  case(r'Flip-flop מסוג master–slave: חלון setup/hold', 'l6_ff_ms',
   r'שני latches בטור: ה-master (M) על CLK וה-slave (S) על CLK#. הנתון עובר ליציאה רק בקצה השעון.',
   [r'\[D\ \text{stable on}\ [-t_{su},\,+t_h]\ \text{around the sampling edge}\qquad t_{vd}=\text{clock-to-Q}\]'],
   r'שינוי של D בתוך החלון לפני הקצה = הפרת setup; אחרי הקצה = הפרת hold. שינוי מחוץ לחלון תקין.'),
 ],
 ids=[6, 29, 28, 30]))

P.append(dict(key='6.3', pdfPage=14, title='Max delay, min delay ו-clock skew',
 points=[
  r'שעון קולט שמאחר עוזר ל-setup ופוגע ב-hold.',
 ],
 cases=[
  case(r'שעון יחיד: מסלול בין שני flip-flops', 'l6_single_clock',
   r'FF1 משגר את הנתון, הוא עובר בלוגיקה צירופית D1, ו-FF2 דוגם אותו בקצה הבא. השעון מגיע ל-FF1 אחרי השהיה \(T_{\Delta1}\) ול-FF2 אחרי \(T_{\Delta2}\); ה-skew הוא \(s=T_{\Delta2}-T_{\Delta1}\).',
   [r'\[\text{setup (long path): }\ T_{clk}\ge T_{VD1}+T_{D1,max}+T_{su2}+(T_{\Delta1}-T_{\Delta2})\]',
    r'\[\text{hold (short path): }\ T_{VD1}+T_{D1,min}>T_{H2}+(T_{\Delta2}-T_{\Delta1})\]'],
   r'setup נבדק עם המסלול הארוך, hold עם הקצר. \(T_{clk}\) מופיע רק בתנאי ה-setup, ולכן האטת השעון לא מתקנת הפרת hold.'),
 ],
 ids=[7, 31, 57]))

P.append(dict(key='6.5–6.6', pdfPage=15, title='Steering logic: tri-state, charge sharing ו-contention',
 points=[
  r'לא משתפים מטען לצומת שלא יכול להתאושש (כניסת domino, צומת משוב של latch).',
 ],
 cases=[
  case(r'Tri-state: חוזק הדחיפה', 'l6_tristate',
   r'כל הטרנזיסטורים בגודל \(N\) (‏\(P\approx N\)), וחוזק = מוליכות. משמאל, CMOS tri-state: טרנזיסטור הנתונים בטור לטרנזיסטור ה-enable. מימין, מהפך ואחריו transmission gate: שני הטרנזיסטורים של ה-TG מוליכים במקביל (\(2N\)), בטור למהפך (\(N\)).',
   [r'\[N_{series}=\frac{N_1N_2}{N_1+N_2}\qquad N_{parallel}=N_1+N_2\]',
    r'\[\text{CMOS tri-state: }\frac{N\cdot N}{N+N}=\frac N2\qquad \text{inverter + TG: }\frac{N\cdot2N}{N+2N}=\frac{2N}{3}\]'],
   r'כל ההתקנים באותו גודל ומתנהגים כנגדים ליניאריים שהמוליכות שלהם פרופורציונית לגודל.'),
  case(r'Charge sharing דרך pass gate', 'm2c_share',
   r'הצומת \(V_1\) (קיבול \(C_1\)) מוחזק ב-0 על ידי דוחף (\(R_{driver}\)). הצומת \(V_2\) (קיבול \(C_2\)) צף ומחזיק \(V_{CC}\). כשה-pass gate מתחיל להוליך, המטען של \(C_2\) מתחלק עם \(C_1\) ונוצר קוץ על \(V_1\).',
   [r'\[\text{weak driver: }\ V_{spike}\le V_{CC}\frac{C_2}{C_1+C_2}\]',
    r'\[\text{strong driver, }C_2\gg C_1:\ \ V_{spike}\approx V_{CC}\frac{R_{driver}}{R_{driver}+R_{pass}}\]'],
   r'הנוסחה הראשונה היא שימור מטען, כשהדוחף לא מספיק להגיב. השנייה: הדוחף פעיל ו-\(C_2\) גדול כמו מקור, ואז זה מחלק התנגדויות בין הדוחף למתג. דוחף חזק (\(R_{driver}\) קטן) מקטין את הקוץ. בשקף האינדקסים בנוסחה השנייה נראים הפוכים.'),
  case(r'Contention בכתיבה ל-JAM latch', 'm2_jam',
   r'ה-latch מחזיק "1" בצומת, וה-pull-up של מהפך המשוב (sustainer, ‏\(R_{sus}\)) מחזיק אותו למעלה. כדי לכתוב "0", הדוחף וה-TG שבדרך (יחד \(R\)) מושכים את הצומת למטה. המתח נקבע במחלק ביניהם, וצריך לרדת מתחת לסף המיתוג \(V_{sw}\) של המהפך הקדמי.',
   [r'\[V_A=V_{DD}\frac{R}{R+R_{sus}}<V_{sw}\ \Longrightarrow\ R<R_{sus}\frac{V_{sw}}{V_{DD}-V_{sw}}\]'],
   r'שני הנתיבים מתנהגים כנגדים ליניאריים (קירוב), ובודקים בכל פינות התהליך. אחרי שהצומת חוצה את \(V_{sw}\) ה-latch מתהפך מעצמו.'),
 ],
 ids=[32, 33, 58]))

P.append(dict(key='7.1–7.3', pdfPage=16, title='התנגדות, קיבול ו-coupling של חוט',
 points=[],
 cases=[
  case(r'התנגדות של חוט', None,
   r'חוט אחיד באורך \(L\) (בכיוון הזרם), ברוחב \(W\) ובעובי \(H\), מחומר עם התנגדות סגולית \(\rho\).',
   [r'\[R=\frac{\rho L}{HW}=R_\square\frac{L}{W}\qquad R_\square=\frac{\rho}{H}\ [\Omega/\square]\]'],
   r'חוט אחיד, בלי התנגדות ה-contacts וה-vias, ובתדר נמוך (בלי skin effect). \(L/W\) הוא מספר הריבועים.'),
  case(r'קיבול של חוט למצע', None,
   r'חוט ברוחב \(W\) ובאורך \(L\) מעל המצע (או מעל שכבה מוארקת). \(C_A\) הוא הקיבול ליחידת שטח (לוח מקביל), ו-\(C_P\) ליחידת היקף (שדות השוליים, fringing).',
   [r'\[C\approx C_A\cdot A+C_P\cdot P\qquad A=WL\qquad P=2(L+W)\]'],
   r'מודל שטח ועוד היקף. בחוט צר רוב הקיבול מה-fringing; \(C_{pp}=\varepsilon WL/t_{di}\) לבד נכון רק לחוט רחב בהרבה מהמרחק למצע.'),
  case(r'Coupling בין שני חוטים שכנים', 'l7_coupling',
   r'החוט A מתחלף, ולידו החוט B, עם קיבול צימוד \(C_c\) ביניהם. הקיבול האפקטיבי ש-A רואה דרך \(C_c\) תלוי במה ש-B עושה באותו זמן.',
   [r'\[C_{eff}=C_c\Big(1-\frac{dV_B/dt}{dV_A/dt}\Big):\qquad B\text{ static: }C_c\qquad B\text{ with A: }0\qquad B\text{ against A: }2C_c\]'],
   r'0 ו-\(2C_c\) רק כששני החוטים מתחלפים באותו זמן ובאותו קצב (שיפוע שווה בגודל). שכן מהיר או איטי יותר נותן ערך ביניים.'),
 ],
 ids=[8, 34, 35]))

P.append(dict(key='7.4–7.6', pdfPage=17, title='מודלים של חוט, Elmore ו-repeaters',
 points=[
  r'מודל L מגזים: הוא שם את כל הקיבול אחרי כל ההתנגדות. מודלי π ו-T עוקבים אחרי החוט.',
 ],
 cases=[
  case(r'Elmore delay ברשת RC', None,
   r'רשת RC בצורת עץ (בלי לולאות), עם כניסת מדרגה. הולכים במסלול מהמקור לצומת המטרה.',
   [r'\[\tau_E=\sum_iR_i\,C_{down,i}\qquad t_{50}\approx0.69\,\tau_E\]'],
   r'כל נגד <b>שעל המסלול</b> כפול כל הקיבול שמאחוריו (downstream), כולל קיבולים בענפים צדדיים; נגד שלא על המסלול לא נכנס. \(0.69\tau_E\) מדויק רק לקוטב אחד.'),
  case(r'דוחף, חוט במודל π ועומס', 'l7_elmore_circuit',
   r'אינוורטר עם התנגדות \(R_{inv}\) וקיבול דיפוזיה \(C_{diff}\) מזין חוט עם התנגדות \(R_L\) וקיבול \(C_L\) (מודל π: חצי מהקיבול בכל קצה), ובסופו עומס \(C_{load}\).',
   [r'\[\tau_E=R_{inv}\big(C_{diff}+C_L+C_{load}\big)+R_L\Big(\frac{C_L}{2}+C_{load}\Big)\]'],
   r'\(R_{inv}\) טוען את כל הקיבול; \(R_L\) טוען רק את מה שאחריו: חצי מהחוט ועוד העומס.'),
  case(r'חוט מפולג ממקור אידיאלי', None,
   r'חוט אחיד באורך \(L\), עם \(r\) ו-\(c\) ליחידת אורך (\(R_w=rL\), ‏\(C_w=cL\)), שמונע ממקור בלי התנגדות ובלי עומס בקצה.',
   [r'\[\tau_E=\frac{R_wC_w}{2}=\frac{rcL^2}{2}\qquad t_{50}\approx0.38\,R_wC_w=0.38\,rcL^2\]'],
   r'רק עם דוחף אידיאלי ובלי עומס. ההשהיה ריבועית באורך: חוט ארוך פי 2 איטי פי 4.'),
  case(r'חיתוך חוט ארוך עם repeaters', 'm2_repeaters',
   r'החוט השלם (השהיה \(t_{wire}\) ממקור אידיאלי) נחתך ל-\(k\) קטעים שווים עם \(k-1\) ‏repeaters. כל repeater הוא דוחף אידיאלי לקטע שאחריו ומוסיף השהיה עצמית \(t_{rep}\).',
   [r'\[t=k\cdot\frac{t_{wire}}{k^2}+(k-1)\,t_{rep}=\frac{t_{wire}}{k}+(k-1)\,t_{rep}\]'],
   r'קטעים שווים, השהיה קבועה לכל repeater, והתנגדות ה-repeater זניחה ביחס לחוט. כל קטע קצר פי \(k\) ולכן מהיר פי \(k^2\).'),
 ],
 ids=[36, 39, 59, 60]))

P.append(dict(key='7.7–7.8', pdfPage=18, title='אינדוקטנס, קווי תמסורת ו-skin effect',
 points=[],
 cases=[
  case(r'אינדוקטנס של לולאה', None,
   r'חוט אות וחוט החזרה שלו (אדמה) יוצרים לולאה. \(L_{11}\) ו-\(L_{22}\) הם האינדוקטנסים העצמיים, ו-\(M\) ההדדי.',
   [r'\[L_{loop}=L_{11}+L_{22}-2M\]'],
   r'אינדוקטנס מוגדר רק ללולאה סגורה. חזרה קרובה מגדילה את \(M\) ומקטינה את \(L_{loop}\).'),
  case(r'קו תמסורת RLC', None,
   r'חוט ארוך עם \(r\), \(l\), \(g\), \(c\) ליחידת אורך, וקצוות מהירים.',
   [r'\[Z_0=\sqrt{\frac{r+j\omega l}{g+j\omega c}}\ \xrightarrow{\ r\ll\omega l,\ g\ll\omega c\ }\ \sqrt{\frac lc}\qquad v=\frac{1}{\sqrt{lc}}\qquad t_f=L\sqrt{lc}\]'],
   r'הקירוב רק לקו עם הפסדים נמוכים. זמן המעוף ליניארי באורך, בניגוד ל-\(L^2\) של קו RC.'),
  case(r'Skin effect', None,
   r'מוליך בעובי \(H\) בתדר \(f\). הזרם מצטופף בשכבה בעומק \(\delta\) מהשפה.',
   [r'\[\delta=\frac{1}{\sqrt{\pi f\mu\sigma}}\propto\frac{1}{\sqrt f}\ \Longrightarrow\ f=f_0\Big(\frac{\delta_0}{\delta}\Big)^2\]'],
   r'ההתנגדות עולה רק כש-\(\delta<H/2\). בשאלות "מאיזה תדר זה משפיע" מציבים \(\delta=H/2\).'),
 ],
 ids=[9, 37, 38]))

P.append(dict(key='8.1–8.2', pdfPage=19, title='תהליך הייצור ו-design rules',
 points=[
  r'סדר השכבות: n-well, ‏active, ‏poly, השתלות n+/p+, ‏contacts, מתכת.',
  r'poly לפני ההשתלה: self-aligned gate.',
  r'DRC בודק גיאומטריה (רוחב, מרווח, הארכה), לא תזמון. OPC רץ אחרי tape-out.',
 ],
 cases=[],
 ids=[11, 12]))

P.append(dict(key='8.3', pdfPage=20, title='קריאת layout',
 points=[
  r'poly שחוצה active = טרנזיסטור. \(L\) לאורך הזרם, \(W\) לאורך השער.',
  r'contacts רק בקצוות = טור; S/D לסירוגין = מקביל, ו-\(W\) מתחבר.',
  r'n-well = PMOS. ‏NAND: ‏PMOS במקביל ו-NMOS בטור.',
  r'מתכת שחוצה poly בלי contact לא מחוברת אליו. שער שמחובר ל-drain אחד = מראה.',
 ],
 cases=[
  case(r'קיבול היציאה מה-layout', 'l8_mos',
   r'אזור ה-drain הוא מלבן דיפוזיה ברוחב \(W\) (לאורך השער) ובאורך \(X\). \(C_{diff}\) הוא קיבול התחתית ליחידת שטח, ו-\(C_{jsw}\) קיבול הדפנות ליחידת היקף.',
   [r'\[C_{out}=C_{diff}\,W\,X+C_{jsw}\,(2W+2X)+\ldots\qquad C_{in}=C_{ox}WL+\ldots\]'],
   r'ה-"…" הם קיבולי מתכת ו-poly שמחוברים לצומת. בשיתוף דיפוזיה בין שני טרנזיסטורים, האזור המשותף נספר פעם אחת.'),
 ],
 ids=[10, 40, 41, 61, 62, 44]))

P.append(dict(key='8.5–8.6', pdfPage=21, title='Dennard ו-OPC',
 points=[
  r'OPC מעוות מראש את המסכה: edge bias, ‏serifs, ‏hammerheads, ‏SRAFs.',
 ],
 cases=[
  case(r'Dennard scaling', None,
   r'כל הממדים (\(L\), \(W\), \(t_{ox}\)) והמתחים (\(V_{DD}\), \(V_T\)) קטנים פי \(\kappa\), והשדה החשמלי נשאר קבוע.',
   [r'\[\tau\to\frac1\kappa\qquad P_{dev}\to\frac{1}{\kappa^2}\qquad \frac{N}{A}\to\kappa^2\qquad \frac{P}{A}=\text{const}\]'],
   r'רק ב-scaling בשדה קבוע. Dennard נגמר כי \(S\ge60\) mV/dec לא מאפשר להוריד את \(V_T\), ולכן גם לא את \(V_{DD}\).'),
 ],
 ids=[42, 43]))

P.append(dict(key='9.1–9.3', pdfPage=22, title='מראת הזרם הבסיסית',
 points=[
  r'\(V_{GS}\) מוגדר לא מגדיר זרם, כי \(I\propto V_{OV}^2\) תלוי ב-\(V_{TH}\) וב-\(\mu\). לכן מעתיקים זרם, ולא קובעים מתח.',
  r'מראת PMOS הופכת זרם שנשאב (sink) לזרם שנדחף (source).',
 ],
 cases=[
  case(r'מראת זרם בסיסית', 'l9_basic',
   r'M1 מחובר כדיודה, וזרם הייחוס \(I_{REF}\) שזורם בו מייצר \(V_{GS}\). השער של M2 מחובר לאותו צומת, ולכן M2 מקבל אותו \(V_{GS}\) ומעביר \(I_{out}\). ה-sources של שניהם באדמה.',
   [r'\[I_{out}=\frac{(W/L)_2}{(W/L)_1}\,I_{REF}\qquad \text{chain of mirrors: }I_{out}=\alpha\beta\,I_{REF}\]'],
   r'שני הטרנזיסטורים ברוויה, עם אותו \(V_{TH}\) ואותו \(L\), ו-\(\lambda=0\) (או \(V_{DS2}=V_{DS1}\)). בלי דיודה (שני השערים ב-\(V_b\) קבוע) אין העתקה.'),
  case(r'המראה באות קטן, ומגבר CS עם מראה', 'l9_signal',
   r'משמאל: זרם אות \(i_{in}\) נכנס לדיודה M1 ויוצא מוגבר מ-M2. מימין: מגבר CS ‏M1, שהזרם שלו עובר בדיודת PMOS ‏M2 ומועתק ב-M3 לנגד העומס \(R_L\).',
   [r'\[R_{in}\approx\frac{1}{g_{m1}}\qquad \frac{i_{out}}{i_{in}}=\frac{(W/L)_2}{(W/L)_1}\qquad R_{out}=r_{o2}\]',
    r'\[\text{CS with mirror: }\ A_v=+g_{m1}R_L\,\frac{(W/L)_3}{(W/L)_2}\]'],
   r'\(R_{in}\approx1/g_{m1}\) כש-\(r_{o1}\gg1/g_{m1}\). ההגבר של המגבר עם המראה: \(\lambda=0\) ו-\(R_L\ll r_{o3}\); הוא חיובי ולא תלוי ב-\(g_{m2}\) או ב-\(g_{m3}\).'),
 ],
 ids=[45, 13, 14, 46, 52, 64]))

P.append(dict(key='9.4–9.6', pdfPage=23, title='דיוק, מראת cascode ו-low-voltage cascode',
 points=[
  r'השגיאה באה מהבדל ב-\(V_{DS}\); cascode משווה אותם.',
  r'mismatch: \(\frac{\Delta I}{I}\approx\frac{\Delta(W/L)}{W/L}-\frac{g_m}{I_D}\Delta V_{TH}\); לדיוק רוצים \(g_m/I_D\) נמוך (\(V_{OV}\) גבוה), שעולה ב-headroom.',
 ],
 cases=[
  case(r'שגיאת CLM במראה פשוטה', 'l9_clm',
   r'מראה בסיסית: ‏\(V_{DS1}=V_{GS}\) (דיודה), ו-\(V_{DS2}=V_{out}\) נקבע על ידי מה שמחובר ליציאה.',
   [r'\[\frac{I_{D2}}{I_{D1}}=\frac{(W/L)_2}{(W/L)_1}\cdot\frac{1+\lambda V_{DS2}}{1+\lambda V_{DS1}}\]'],
   r'ההעתק מדויק רק כש-\(V_{out}=V_{GS}\). כל הבדל ב-\(V_{DS}\) נותן שגיאה של בערך \(\lambda\Delta V_{DS}\).'),
  case(r'מראת cascode', 'l9_cascode_mirror',
   r'בצד הכניסה שתי דיודות זו על זו (M0 מעל M1) מייצרות \(V_N=V_{GS0}+V_{GS1}\). בצד היציאה M3 (cascode) מעל M2, והשער של M3 ב-\(V_N\). כך \(V_Y=V_X\), כלומר \(V_{DS2}=V_{DS1}\).',
   [r'\[R_{out}\approx g_{m3}r_{o3}\,r_{o2}\qquad V_{out,min}=V_N-V_{TH}=2V_{OV}+V_{TH}\]'],
   r'אותו \(V_{OV}\) ואותו \(V_{TH}\) לכל הטרנזיסטורים (בלי body effect). המחיר: \(V_{TH}\) "מבוזבז" ב-headroom.'),
  case(r'Low-voltage cascode', 'l9_lvc',
   r'כמו מראת cascode, אבל השערים של M0 ו-M3 במתח \(V_b\) נפרד ונמוך. M0 נמצא בתוך לולאת הדיודה של M1 (‏\(I_{REF}\) נכנס ל-X), ולכן \(V_A=V_B\).',
   [r'\[V_{out,min}=2V_{OV}\qquad V_{GS0}+V_{OV1}\le V_b\le V_{GS1}+V_{TH0}\]'],
   r'אותו \(V_{TH}\) לכל הטרנזיסטורים, ו-M0, M3 זהים. הגבול התחתון של \(V_b\): M1 ברוויה; העליון: M0 ברוויה. בדרך כלל לוקחים \(V_b=V_{GS}+V_{OV}\).'),
 ],
 ids=[47, 48, 51, 63]))

P.append(dict(key='9.7', pdfPage=24, title='Biasing של שלבי הגברה',
 points=[],
 cases=[
  case(r'שני מקורות זרם בטור, בלי משוב', 'l9_fight',
   r'M1 מקבל את הזרם שלו ממראה אחת (\(I_{B1}\), דרך \(M_B\)), והעומס M2 ממראה אחרת (\(I_{B2}\), דרך M5). שני הזרמים המועתקים אף פעם לא שווים בדיוק.',
   [r'\[\Delta V_{out}=(I_{D2}-I_{D1})\,(r_{o1}\parallel r_{o2})\]'],
   r'רק כל עוד שני הטרנזיסטורים ברוויה; עם \(r_o\) גדול היציאה בורחת למסילה. הפתרון: דיודה או משוב.'),
  case(r'עומס self-biased', 'l9_selfbias',
   r'CS עם עומס PMOS ‏M2: נגד גדול \(R_G\) מה-drain לשער של M2, וקבל \(C_G\) מהשער ל-\(V_{DD}\). ב-DC אין זרם ב-\(R_G\), ולכן M2 מחובר כדיודה ולוקח את הזרם של M1; באות \(C_G\) מחזיק את השער ו-M2 הוא מקור זרם.',
   [r'\[A_v=-g_{m1}\,(r_{o1}\parallel r_{o2}\parallel R_G)\qquad V_{out,Q}=V_{DD}-|V_{GS2}|\]'],
   r'בתדרים מעל \(\frac{1}{2\pi R_GC_G}\), ו-\(R_G\gg r_{o1}\parallel r_{o2}\).'),
  case(r'CG עם הטיה ממראה', 'l9_cg',
   r'M1 בחיבור CG: האות נכנס ל-source (דרך \(R_1\) ו-\(C_{in}\)), ו-\(R_S\) מה-source לאדמה. השער של M1 מחובר לשער של דיודת ההטיה \(M_B\), שזורם בה \(I_B\) ויש נגד \(R_B\) ב-source שלה.',
   [r'\[V_{GS1}+I_{D1}R_S=V_{GS,B}+I_BR_B\ \xrightarrow{\ \frac{(W/L)_1}{(W/L)_B}=\frac{I_{D1}}{I_B}\ }\ I_BR_B=I_{D1}R_S\]'],
   r'רק כשיחס הממדים שווה ליחס הזרמים, כך ש-\(V_{GS1}=V_{GS,B}\). \(R_S\) צריך להיות גדול מ-\(\frac{1}{g_m+g_{mb}}\) כדי לא לקצר את האות.'),
 ],
 ids=[49, 50]))


import re as _re
def _fixlt(o):
    if isinstance(o,str): return _re.sub(r'<(?!/?b>)', r'\\lt ', o)
    if isinstance(o,list): return [_fixlt(x) for x in o]
    if isinstance(o,dict): return {k:_fixlt(v) for k,v in o.items()}
    return o
P = _fixlt(P)

Q_CASES = {1:[0],2:[1,2,3,4],15:[1],16:[2],17:[5],24:[0,2],
 3:[0,2],18:[0],19:[2,3],23:[3], 20:[2],54:[1],
 4:[0],25:[1],26:[2],55:[3],5:[4],27:[4],56:[4], 22:[2],21:[0],53:[1],
 6:[0],29:[0],28:[0],30:[1], 7:[0],31:[0],57:[0], 32:[0],33:[1],58:[2],
 8:[0],34:[1],35:[2], 36:[2],39:[1],59:[0],60:[3,2], 9:[0],37:[1],38:[2],
 11:[],12:[], 10:[],40:[],41:[],61:[],62:[],44:[0], 42:[0],43:[],
 45:[0],13:[0],14:[0],46:[0],52:[1],64:[1], 47:[0],48:[1],51:[2],63:[2], 49:[2],50:[1,0]}
assert sorted(Q_CASES)==list(range(1,65))
for s_ in P:
    for q in s_['ids']:
        for k in Q_CASES[q]: assert k < len(s_['cases']), (q,k)
hdr = ('/* Formula-sheet path: the 64 Midterm 2 questions grouped and ordered like formula sheet 2 (lectures 5–9).\n'
       '   Each section lists circuit cases: the circuit (with a drawing), its formulas, and when they hold.\n'
       '   Generated by gen_path.py. */\n')
open('/home/claude/vlsi-quiz2-prep/path.js', 'w', encoding='utf-8').write(
    hdr + 'window.SHEET_PATH = ' + json.dumps(P, ensure_ascii=False, indent=1) + ';\n'
    + 'window.Q_CASES = ' + json.dumps({str(k): v for k, v in Q_CASES.items()}) + ';\n')
import re
heb = re.compile(r'[\u0590-\u05FF]')
bad = []
for s in P:
    for c in s['cases']:
        for f in c['formulas']:
            for t in re.findall(r'\\text\{([^}]*)\}', f):
                if heb.search(t): bad.append((s['key'], t))
print('sections', len(P), 'cases', sum(len(s['cases']) for s in P), 'hebrew-in-text', bad)
