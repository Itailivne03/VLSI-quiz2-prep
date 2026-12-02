/* Formula-sheet path: the 64 Midterm 2 questions grouped and ordered like formula sheet 2 (lectures 5–9).
   Every formula that holds only under extra assumptions says so: in the formula (\xrightarrow{condition} or a \text label) or in a point starting with "מתי זה נכון". */
window.SHEET_PATH = [
  {
    key: '5.2–5.7', pdfPage: 5, title: 'עומסים אקטיביים: דיודה, מקור זרם, triode ומהפך',
    figs: [{src: 'assets/figs/m2_loads4.png', cap: 'איך מזהים את העומס: מסתכלים לאן מחובר השער של העומס M2 (בכחול). (A) דיודה: ל-drain של עצמו, כלומר ליציאה. (B) מקור זרם: למתח קבוע \\(V_b\\). (C) triode: ל-\\(V_b\\) נמוך. (D) מהפך: לכניסה, יחד עם M1.'}, {src: 'assets/figs/m2_add.png', cap: 'המעגל של \\(A_{dd}\\): מקור ה-ripple \\(v_{dd}\\) בטור לספק. השער של M2 קבוע ביחס לאדמה והכניסה שקטה, ולכן כל ה-ripple נופל על \\(V_{SG2}\\) ו-M2 מזרים \\(g_{m2}v_{dd}\\) ליציאה.'}],
    formulas: [
      '\\[R_{diode}=\\frac{1}{g_m+g_{mb}}\\parallel r_o\\ \\xrightarrow{\\ r_o\\gg1/g_m,\\ \\text{source at bulk}\\ }\\ \\frac{1}{g_m}\\]',
      '\\[\\text{(A) diode load: }A_v=-g_{m1}\\Big(\\frac{1}{g_{m2}+g_{mb2}}\\parallel r_{o1}\\parallel r_{o2}\\Big)\\ \\xrightarrow{\\ \\lambda=0,\\ g_{mb2}=0\\ }\\ -\\frac{g_{m1}}{g_{m2}}=-\\sqrt{\\frac{\\mu_n(W/L)_1}{\\mu_p(W/L)_2}}\\]',
      '\\[\\text{(B) current-source load: }A_v=-g_{m1}(r_{o1}\\parallel r_{o2})=-\\frac{g_{m1}}{g_{ds1}+g_{ds2}}\\ \\xrightarrow{\\ g_{m1}=g_{m2}\\ }\\ -\\frac{A_1A_2}{A_1+A_2},\\quad A=\\frac{g_m}{g_{ds}}=g_mr_o\\]',
      '\\[\\text{supply ripple: }\\ v_{out}=A_{dd}\\cdot v_{dd}\\]',
      '\\[A_{dd}=\\frac{v_{out}}{v_{dd}}=\\Big(g_{m2}+\\frac{1}{r_{o2}}\\Big)(r_{o1}\\parallel r_{o2})\\quad(V_b\\text{ fixed to ground})\\ \\xrightarrow{\\ V_b\\text{ tracks }V_{DD}\\ }\\ \\frac{r_{o1}}{r_{o1}+r_{o2}}\\]'
    ],
    points: [
      'איך מזהים את העומס: מסתכלים לאן מחובר השער של העומס M2 (בכחול בשרטוט). לשער של עצמו, כלומר ל-drain שלו (היציאה): עומס דיודה (A). למתח קבוע \\(V_b\\): עומס מקור זרם (B). ל-\\(V_b\\) נמוך: עומס triode (C). לכניסה, יחד עם השער של M1: מהפך (D).',
      'עומס דיודה (A): השער וה-drain של M2 מקוצרים, ולכן הוא תמיד ברוויה ומתנהג כנגד קטן. הוא נראה כמו \\(1/g_m\\) רק כש-\\(r_o\\gg1/g_m\\) וה-source מחובר ל-bulk; אחרת \\(1/(g_m+g_{mb})\\).',
      'מתי זה נכון: \\(-g_{m1}/g_{m2}\\) רק כש-\\(\\lambda=0\\) ואין body effect בדיודה, כלומר עומס PMOS שה-well שלו מחובר ל-source. בעומס דיודה NMOS: \\(-g_{m1}/(g_{m2}+g_{mb2})\\). השורש מניח square law ואותו זרם, ו-\\(\\mu_n/\\mu_p\\) מופיע רק כשהעומס PMOS.',
      'עומס מקור זרם (B): השער של M2 ב-\\(V_b\\) קבוע (אדמת AC), ולכן באות קטן \\(v_{sg2}=0\\) ו-M2 הוא רק \\(r_{o2}\\). הגבר גבוה, אבל נקודת העבודה לא מוגדרת.',
      'מתי זה נכון: \\(\\frac{A_1A_2}{A_1+A_2}\\) רק כש-\\(g_{m1}=g_{m2}\\) (בטור יש אותו זרם; צריך גם אותו \\(g_m/I_D\\)). הדרך: מחלקים מונה ומכנה ב-\\(g_m\\) ומקבלים \\(\\frac{1}{1/A_1+1/A_2}\\).',
      'מהפך (D, השער של העומס ב-\\(V_{in}\\)): \\(G_m=g_{m1}+g_{m2}\\), רק בטווח הצר שבו שני הטרנזיסטורים ברוויה. ה-bias רגיש ל-PVT.',
      'ההגבר מהספק ליציאה \\(A_{dd}\\): משתמשים בו כדי לחשב כמה ripple (רעש קטן) על \\(V_{DD}\\) מגיע ליציאה, \\(v_{out}=A_{dd}\\cdot v_{dd}\\). עם \\(V_b\\) קבוע ביחס לאדמה כל ה-ripple נופל על \\(V_{SG2}\\), כלומר \\(v_{sg2}=v_{dd}\\), ו-M2 מגביר אותו: \\(A_{dd}>1\\). הגזירה: KCL ביציאה, \\(g_{m2}v_{dd}+\\frac{v_{dd}-v_{out}}{r_{o2}}=\\frac{v_{out}}{r_{o1}}\\).',
      'דוגמה מההרצאה: \\(g_{m2}r_{o2}=30\\) ו-\\(r_{o1}=r_{o2}\\) נותנים \\(A_{dd}=\\frac{31}{2}=15.5\\), כלומר ripple של 10mV על הספק מופיע ביציאה כ-155mV.',
      'מתי זה נכון: CS עם עומס מקור זרם, \\(V_b\\) קבוע ביחס לאדמה והכניסה שקטה. אם \\(V_b\\) עוקב אחרי \\(V_{DD}\\) (מראה שמחוברת ל-\\(V_{DD}\\)), \\(v_{sg2}=0\\) ונשאר רק המחלק \\(\\frac{r_{o1}}{r_{o1}+r_{o2}}<1\\).'
    ],
    ids: [1, 2, 15, 16, 17, 24]
  },
  {
    key: '5.8–5.10', pdfPage: 8, title: 'Degeneration והטרנזיסטור כשנאי התנגדות',
    figs: [{src: 'assets/figs/m2_degen.png', cap: 'CS עם נגד \\(R_S\\) ב-source: כש-\\(v_{in}\\) עולה גם \\(v_s=i_dR_S\\) עולה, ולכן \\(v_{gs}\\) עולה פחות.'}, {src: 'assets/figs/m2_cg_rs.png', cap: 'CG עם נגד \\(R_S\\) בטור לכניסה: לתוך ה-source רואים בערך \\(\\frac{1}{g_m+g_{mb}}\\), ויחד עם \\(R_S\\) זה מחלק מתח.'}, {src: 'assets/figs/m2_lookinto.png', cap: 'לתוך ה-drain (עם \\(R_S\\) ב-source) ההתנגדות מוכפלת בערך פי \\(g_mr_o\\); לתוך ה-source (עם \\(R_D\\) ב-drain) היא מחולקת.'}],
    formulas: [
      '\\[G_m=\\frac{g_m}{1+g_mR_S}\\qquad A_v=-\\frac{g_mR_D}{1+g_mR_S}=-\\frac{R_D}{R_S+1/g_m}\\qquad(\\lambda=\\gamma=0)\\]',
      '\\[R_{drain}=r_o+\\big[1+(g_m+g_{mb})r_o\\big]R_S\\ \\xrightarrow{\\ g_mr_o\\gg1\\ }\\ g_mr_oR_S\\qquad R_{source}=\\frac{r_o+R_D}{1+(g_m+g_{mb})r_o}\\ \\xrightarrow{\\ R_D\\ll r_o\\ }\\ \\frac{1}{g_m+g_{mb}}\\]'
    ],
    points: [
      'אותו פקטור \\(1+g_mR_S\\) מקטין את ההגבר ומגדיל את ההתנגדות לתוך ה-drain.',
      'כש-\\(g_mR_S\\gg1\\), ההגבר שואף ל-\\(-R_D/R_S\\): פחות רגיש ל-PVT וליניארי יותר.',
      'מתי זה נכון: נוסחת ה-\\(G_m\\) מניחה \\(\\lambda=0\\) ובלי body effect. עם \\(g_{mb}\\) המכנה הוא \\(1+(g_m+g_{mb})R_S\\).',
      'מלמטה למעלה הטרנזיסטור מכפיל התנגדות ב-\\(g_mr_o\\); מלמעלה למטה הוא מחלק. לתוך source רואים \\(1/(g_m+g_{mb})\\) רק כשהעומס ב-drain קטן בהרבה מ-\\(r_o\\).'
    ],
    ids: [3, 18, 19, 23]
  },
  {
    key: '5.11', pdfPage: 10, title: 'Cascode',
    figs: [{src: 'assets/figs/m2_cascode.png', cap: 'Cascode: M1 (CS) למטה, M2 (CG, שער ב-\\(V_b\\)) מעליו, X ביניהם. בכחול \\(C_{GD1}\\): ההגבר עליו רק \\(-g_{m1}/g_{m2}\\approx-1\\).'}],
    formulas: [
      '\\[R_{out}\\approx g_{m2}r_{o2}r_{o1}\\qquad |A_v|\\approx(g_mr_o)^2\\ \\ (\\text{ideal current-source load})\\qquad \\text{swing}=V_{DD}-4V_{OV}\\]',
      '\\[C_{in}\\approx C_{GS1}+\\Big(1+\\frac{g_{m1}}{g_{m2}}\\Big)C_{GD1}\\ \\xrightarrow{\\ g_{m1}=g_{m2}\\ }\\ C_{GS1}+2C_{GD1}\\]'
    ],
    points: [
      'M1 הופך מתח לזרם, M2 מעביר אותו ליציאה ומגן על M1 מתנודות היציאה.',
      'מתי זה נכון: \\((g_mr_o)^2\\) רק עם עומס מקור זרם אידיאלי ואותו \\(g_mr_o\\) ל-M1 ול-M2. עם עומס cascode שווה: \\(\\tfrac12(g_mr_o)^2\\). עם נגד \\(R_D\\): בערך \\(-g_{m1}R_D\\), כמו CS.',
      'telescopic cascode: ארבעה overdrives נערמים, ולכן הטווח \\(V_{DD}-4V_{OV}\\).',
      'מתי זה נכון (מילר): ההגבר לצומת X הוא כ-\\(-1\\) רק כשהעומס ב-drain של M2 קטן (למשל \\(R_D\\ll r_{o2}\\)), כי אז ההתנגדות לתוך ה-source של M2 היא בערך \\(1/g_{m2}\\).'
    ],
    ids: [20, 54]
  },
  {
    key: '5.12', pdfPage: 11, title: 'שלבים ב-PMOS: CS, CG ו-source follower',
    figs: [{src: 'assets/figs/m2_pmos_stages.png', cap: 'שלבי PMOS: ה-source למעלה והעומס יורד לאדמה. (a) CS; (b) CS עם \\(R_S\\); (c) CG; (d) CG עם עומס מקור זרם; (e) source follower שמזיז את היציאה למעלה.'}],
    formulas: [
      '\\[\\text{CS: }A_v=-g_mR_D,\\ V_{out}=I_DR_D\\qquad \\text{CG with }R_S\\text{: }A_v=+\\frac{R_D}{R_S+1/g_m}\\]',
      '\\[\\text{SF: }V_{out}=V_{in}+|V_{GS}|,\\ \\ A_v=\\frac{g_mR_S}{1+g_mR_S}\\qquad (A_v=1\\text{ for }R_S\\to\\infty)\\]',
      '\\[\\text{CG, current-source load: }A_v=(1+g_mr_{o1})\\frac{r_{o2}}{r_{o1}+r_{o2}}\\qquad R_{in}=\\frac{r_{o1}+r_{o2}}{1+g_mr_{o1}}\\]',
      '\\[\\text{SF input range: }\\ -|V_{TH1}|\\le V_{in}\\le V_{DD}-|V_{OV2}|-|V_{GS1}|\\]'
    ],
    points: [
      'מתי זה נכון: כל הנוסחאות כאן מניחות well מחובר ל-source (בלי body effect). הנוסחאות של CS, ‏CG עם \\(R_S\\) ו-SF מניחות גם \\(\\lambda=0\\); השורה של CG עם עומס מקור זרם כוללת את \\(r_o\\).',
      'אותו מודל אות קטן כמו NMOS; ה-DC נמדד מ-\\(V_{DD}\\) והעומס תלוי לאדמה.',
      'CS עדיין הופך; CG ו-SF לא. PMOS follower מזיז למעלה ומקבל כניסות עד האדמה.',
      'ב-CG, \\(R_{in}=1/g_m\\) רק כשהעומס קטן בהרבה מ-\\(r_o\\). עם עומס מקור זרם העומס "נראה" בכניסה מחולק ב-\\(g_mr_o\\).'
    ],
    ids: [4, 25, 26, 55, 5, 27, 56]
  },
  {
    key: '5.13', pdfPage: 12, title: 'Headroom והגבר מקסימלי',
    figs: [{src: 'assets/figs/m2_headroom.png', cap: 'ארבעת העומסים מעל CS של NMOS והיציאה המקסימלית של כל אחד.'}],
    formulas: [
      '\\[\\text{resistor: }|A_v|=\\frac{2V_{RD}}{V_{OV}},\\ \\ V_{RD}\\le V_{DD}-V_{OV}-V_{sw}\\qquad \\text{diode: }|A_v|=\\frac{|V_{OV2}|}{V_{OV1}}\\]'
    ],
    points: [
      'מתי זה נכון: square law, ‏\\(\\lambda=0\\), ואותו זרם בכל הטרנזיסטורים שבטור.',
      'יציאה מקסימלית: דיודה \\(V_{DD}-|V_{TH2}|\\), מקור זרם \\(V_{DD}-|V_{OV2}|\\), triode \\(V_{DD}\\).',
      'מינימום: \\(V_{out}\\ge V_{OV1}\\), ועוד ה-swing למטה.',
      'תמיד מורידים את ה-swing; התשובה בלי swing היא המסיח.'
    ],
    ids: [22, 21, 53]
  },
  {
    key: '6.1–6.2', pdfPage: 13, title: 'Latch, flip-flop, setup ו-hold',
    formulas: [
      '\\[q^+=\\overline{CLK}\\cdot D+CLK\\cdot q\\qquad D\\ \\text{stable on}\\ [-t_{su},\\,+t_h]\\]'
    ],
    points: [
      'צומת דינמי: ב-hold אף אחד לא דוחף אותו; דליפה משנה אותו.',
      'משוב חלש = סטטי וניתן לכתיבה; pass gate במשוב = בלי contention; buffers = בידוד מרעש.',
      'latch משתנה לאורך כל הפאזה השקופה; flip-flop רק בקצה.',
      'setup: הנתון צריך להיכנס ל-master לפני שנסגר. hold: לא לשנות עד שנסגר.'
    ],
    ids: [6, 29, 28, 30]
  },
  {
    key: '6.3', pdfPage: 14, title: 'Max delay, min delay ו-clock skew',
    formulas: [
      '\\[T_{clk,min}=T_{VD1}+T_{D1}+T_{su2}+(T_{\\Delta1}-T_{\\Delta2})\\]',
      '\\[T_{VD1}+T_{D1,min}>T_{H2}+(T_{\\Delta2}-T_{\\Delta1})\\]'
    ],
    points: [
      'setup עם המסלול הארוך, hold עם המסלול הקצר.',
      'שעון קולט מאחר עוזר ל-setup ופוגע ב-hold.',
      'תקלת hold לא תלויה ב-\\(T_{clk}\\): האטת השעון לא מתקנת אותה.'
    ],
    ids: [7, 31, 57]
  },
  {
    key: '6.5–6.6', pdfPage: 15, title: 'Steering logic: tri-state, charge sharing ו-contention',
    figs: [{src: 'assets/figs/m2_jam.png', cap: 'Contention ב-JAM latch כמחלק מתח: \\(R_{sus}\\) מחזיק "1", והדוחף עם ה-TG (\\(R\\)) מושכים ל-"0". הכתיבה מצליחה רק אם \\(V_q<V_{sw}\\).'}],
    formulas: [
      '\\[N_{series}=\\frac{N_1N_2}{N_1+N_2}\\qquad V_{spike}=V_{CC}\\frac{C_2}{C_1+C_2}\\]',
      '\\[V_A=V_{DD}\\frac{R}{R+R_{sus}}<V_{sw}\\ \\Longrightarrow\\ R<R_{sus}\\frac{V_{sw}}{V_{DD}-V_{sw}}\\]'
    ],
    points: [
      'חוזק = מוליכות: בטור כמו נגדים בטור, במקביל מתחבר. tri-state: \\(N/2\\) מול \\(2N/3\\).',
      'מתי זה נכון: \\(N/2\\) ו-\\(2N/3\\) כשכל ההתקנים בגודל \\(N\\) ומתנהגים כנגדים ליניאריים. \\(V_{spike}=V_{CC}\\frac{C_2}{C_1+C_2}\\) הוא שיתוף מטען טהור, כשאף דוחף לא מחזיק את הצמתים. נוסחת ה-contention מתייחסת לטרנזיסטורים כנגדים.',
      'charge sharing: הקוץ תלוי ביחס הקיבולים; לא לשתף מטען לצומת שלא מתאושש.',
      'contention: הדוחף וה-TG צריכים להוריד את הצומת מתחת לסף המיתוג.'
    ],
    ids: [32, 33, 58]
  },
  {
    key: '7.1–7.3', pdfPage: 16, title: 'התנגדות, קיבול ו-coupling של חוט',
    formulas: [
      '\\[R=R_\\square\\frac{L}{W}\\qquad C\\approx C_AA+C_PP,\\ P=2(L+W)\\qquad C_{eff}=C_c\\Big(1-\\frac{dV_B/dt}{dV_A/dt}\\Big)\\]'
    ],
    points: [
      'סופרים ריבועים: \\(L/W\\) (חוט אחיד, בלי התנגדות ה-contacts).',
      'בחוט צר ה-fringing שולט.',
      'שכן סטטי \\(C_c\\), מתחלף עם \\(0\\), מתחלף נגד \\(2C_c\\).',
      'מתי זה נכון: 0 ו-\\(2C_c\\) רק כששני החוטים מתחלפים יחד ובאותו קצב.'
    ],
    ids: [8, 34, 35]
  },
  {
    key: '7.4–7.6', pdfPage: 17, title: 'מודלים של חוט, Elmore ו-repeaters',
    figs: [{src: 'assets/figs/m2_repeaters.png', cap: 'למעלה: חוט אחד, השהיה \\(\\propto L^2\\). למטה: \\(k\\) קטעים עם \\(k-1\\) repeaters; כל קטע מהיר פי \\(k^2\\).'}],
    formulas: [
      '\\[\\tau_E=\\sum_iR_iC_{down,i}\\qquad t_{50}\\approx0.69\\tau_E\\qquad t_{50}^{dist}\\approx0.38\\,rcL^2\\]',
      '\\[\\text{driver + }\\pi\\text{ wire + load: }\\ \\tau_E=R_{inv}(C_{diff}+C_L+C_{load})+R_L\\Big(\\frac{C_L}{2}+C_{load}\\Big)\\]',
      '\\[k\\text{ segments: }\\ t=\\frac{t_{wire}}{k}+(k-1)\\,t_{rep}\\]'
    ],
    points: [
      'L model מגזים: כל הקיבול אחרי כל ההתנגדות. π ו-T עוקבים אחרי החוט.',
      'Elmore: כל נגד במסלול כפול כל הקיבול שאחריו, כולל ענפים צדדיים.',
      'מתי זה נכון: \\(0.38\\,rcL^2\\) לחוט מפולג עם דוחף אידיאלי ובלי עומס. \\(t_{50}\\approx0.69\\tau_E\\) הוא קירוב, מדויק רק לקוטב אחד. נוסחת ה-repeaters מניחה קטעים שווים והשהיה קבועה לכל repeater.'
    ],
    ids: [36, 39, 59, 60]
  },
  {
    key: '7.7–7.8', pdfPage: 18, title: 'אינדוקטנס, קווי תמסורת ו-skin effect',
    formulas: [
      '\\[L_{loop}=L_{11}+L_{22}-2M\\qquad Z_0\\approx\\sqrt{l/c}\\qquad t_f=L\\sqrt{lc}\\]',
      '\\[\\delta=\\frac{1}{\\sqrt{\\pi f\\mu\\sigma}}\\propto\\frac{1}{\\sqrt f}\\ \\Longrightarrow\\ f=f_0\\Big(\\frac{\\delta_0}{\\delta}\\Big)^2\\]'
    ],
    points: [
      'אינדוקטנס מוגדר ללולאה; חזרה קרובה מקטינה אותו.',
      'מתי זה נכון: \\(Z_0\\approx\\sqrt{l/c}\\) ו-\\(t_f=L\\sqrt{lc}\\) רק לקו עם הפסדים נמוכים (\\(r\\ll\\omega l\\), \\(g\\ll\\omega c\\)). זמן המעוף גדל ליניארית באורך.',
      'skin: משמעותי רק כש-\\(\\delta<H/2\\).'
    ],
    ids: [9, 37, 38]
  },
  {
    key: '8.1–8.2', pdfPage: 19, title: 'תהליך הייצור ו-design rules',
    formulas: [],
    points: [
      'n-well, active, poly, n+/p+, contacts, metal.',
      'poly לפני ההשתלה: self-aligned gate.',
      'DRC בודק גיאומטריה (רוחב, מרווח, הארכה), לא תזמון. OPC רץ אחרי tape-out.'
    ],
    ids: [11, 12]
  },
  {
    key: '8.3', pdfPage: 20, title: 'קריאת layout',
    formulas: [
      '\\[C_{out}=C_{diff}WX+C_{jsw}(2W+2X)\\]'
    ],
    points: [
      'poly שחוצה active = טרנזיסטור. \\(L\\) לאורך הזרם, \\(W\\) לאורך השער.',
      'contacts רק בקצוות = טור; S/D לסירוגין = מקביל, \\(W\\) מתחבר.',
      'n-well = PMOS. NAND: PMOS במקביל, NMOS בטור.',
      'מתכת שחוצה poly בלי contact לא מחוברת. שער מחובר ל-drain אחד = מראה.'
    ],
    ids: [10, 40, 41, 61, 62, 44]
  },
  {
    key: '8.5–8.6', pdfPage: 21, title: 'Dennard ו-OPC',
    formulas: [
      '\\[\\tau\\to\\frac1\\kappa\\qquad P_{dev}\\to\\frac{1}{\\kappa^2}\\qquad \\frac{N}{A}\\to\\kappa^2\\qquad \\frac{P}{A}=\\text{const}\\]'
    ],
    points: [
      'מתי זה נכון: scaling בשדה קבוע (כל הממדים והמתחים קטנים פי \\(\\kappa\\)).',
      'Dennard נגמר כי \\(S\\ge60\\) mV/dec חוסם את הורדת \\(V_T\\) ו-\\(V_{DD}\\).',
      'OPC מעוות מראש את המסכה (bias, serifs, hammerheads, SRAFs).'
    ],
    ids: [42, 43]
  },
  {
    key: '9.1–9.3', pdfPage: 22, title: 'מראת הזרם הבסיסית',
    formulas: [
      '\\[I_{out}=\\frac{(W/L)_2}{(W/L)_1}I_{REF}\\qquad(\\text{both saturated, same }V_{TH},\\ \\lambda=0)\\]',
      '\\[R_{in}\\approx\\frac{1}{g_{m1}},\\ \\ \\frac{i_{out}}{i_{in}}=\\frac{(W/L)_2}{(W/L)_1},\\ \\ R_{out}=r_{o2}\\qquad A_v=+g_{m1}R_L\\frac{(W/L)_3}{(W/L)_2}\\]'
    ],
    points: [
      '\\(V_{GS}\\) מוגדר לא מגדיר זרם: \\(I\\propto V_{OV}^2\\) (square law).',
      'הדיודה מייצרת את \\(V_{GS}\\) מתוך \\(I_{REF}\\); בלי דיודה אין העתקה.',
      'יחסים בשרשרת מוכפלים; מראת PMOS הופכת sink ל-source.',
      'מתי זה נכון: היחס המדויק רק עם \\(\\lambda=0\\) או \\(V_{DS}\\) שווים, ואותו \\(L\\) לכל ההתקנים. הגבר המגבר עם מראה מניח \\(\\lambda=0\\) ו-\\(R_L\\ll r_{o3}\\).'
    ],
    ids: [45, 13, 14, 46, 52, 64]
  },
  {
    key: '9.4–9.6', pdfPage: 23, title: 'דיוק, מראת cascode ו-low-voltage cascode',
    formulas: [
      '\\[\\frac{I_{D2}}{I_{D1}}=\\frac{1+\\lambda V_{DS2}}{1+\\lambda V_{DS1}}\\qquad V_{min}^{casc}=2V_{OV}+V_{TH}\\qquad V_{min}^{LV}=2V_{OV}\\]',
      '\\[V_{GS0}+V_{OV1}\\le V_b\\le V_{GS1}+V_{TH0}\\]'
    ],
    points: [
      'השגיאה באה מהבדל ב-\\(V_{DS}\\); cascode משווה אותם.',
      'מראת cascode מבזבזת \\(V_{TH}\\); low-voltage cascode מחזירה אותו.',
      'חלון \\(V_b\\): M1 התחתון קובע את המינימום, M0 העליון את המקסימום.',
      'מתי זה נכון: ערכי ה-\\(V_{min}\\) והחלון מניחים אותו \\(V_{OV}\\) ואותו \\(V_{TH}\\) לכל הטרנזיסטורים, בלי body effect.'
    ],
    ids: [47, 48, 51, 63]
  },
  {
    key: '9.7', pdfPage: 24, title: 'Biasing של שלבי הגברה',
    formulas: [
      '\\[I_BR_B=I_{D1}R_S\\quad\\Big(\\text{if }\\frac{(W/L)_1}{(W/L)_B}=\\frac{I_{D1}}{I_B}\\Big)\\qquad A_v=-g_{m1}(r_{o1}\\parallel r_{o2}\\parallel R_G)\\]'
    ],
    points: [
      'שני מקורות זרם בטור נלחמים; צריך דיודה או משוב.',
      'עומס self-biased: ב-DC דיודה, באות מקור זרם (\\(C_G\\) מחזיק את השער, מעל \\(1/(2\\pi R_GC_G)\\)).',
      'CG עם מראה: \\(R_B/R_S=(W/L)_1/(W/L)_B\\), רק כשיחס הממדים שווה ליחס הזרמים (אותו \\(V_{GS}\\)).'
    ],
    ids: [49, 50]
  }
];
