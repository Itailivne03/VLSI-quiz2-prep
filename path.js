/* Formula-sheet path: the 64 Midterm 2 questions grouped and ordered like formula sheet 2 (lectures 5–9). */
window.SHEET_PATH = [
  {
    key: '5.2–5.7', pdfPage: 4, title: 'עומסים אקטיביים: דיודה, מקור זרם, triode ומהפך',
    formulas: [
      '\\[R_{diode}=\\frac{1}{g_m}\\parallel r_o\\approx\\frac{1}{g_m}\\qquad A_v=-\\frac{g_{m1}}{g_{m2}}=-\\sqrt{\\frac{\\mu_n(W/L)_1}{\\mu_p(W/L)_2}}\\]',
      '\\[A_v=-g_{m1}(r_{o1}\\parallel r_{o2})=-\\frac{A_1A_2}{A_1+A_2}\\qquad A_{dd}=\\Big(g_{m2}+\\frac{1}{r_{o2}}\\Big)(r_{o1}\\parallel r_{o2})\\]'
    ],
    points: [
      'דיודה: שער ו-drain מקוצרים, תמיד ברוויה, נראית כמו \\(1/g_m\\). ההגבר תלוי רק ביחס גדלים, ותחת שורש.',
      'מקור זרם: השער באדמת AC, ולכן העומס הוא רק \\(r_{o2}\\). הגבר גבוה, אבל נקודת העבודה לא מוגדרת.',
      'מהפך (השער של העומס ב-\\(V_{in}\\)): \\(G_m=g_{m1}+g_{m2}\\), וה-bias רגיש ל-PVT.',
      'רעש ספק עם \\(V_b\\) קבוע: \\(v_{sg2}=v_{dd}\\), ו-M2 מגביר אותו.',
      'ב-PMOS הנוסחאות זהות, רק התפקידים מתחלפים.'
    ],
    ids: [1, 2, 15, 16, 17, 24]
  },
  {
    key: '5.8–5.10', pdfPage: 6, title: 'Degeneration והטרנזיסטור כשנאי התנגדות',
    formulas: [
      '\\[G_m=\\frac{g_m}{1+g_mR_S}\\qquad A_v=-\\frac{g_mR_D}{1+g_mR_S}=-\\frac{R_D}{R_S+1/g_m}\\]',
      '\\[R_{drain}=r_o+\\big[1+(g_m+g_{mb})r_o\\big]R_S\\qquad R_{source}=\\frac{r_o+R_D}{1+(g_m+g_{mb})r_o}\\]'
    ],
    points: [
      'אותו פקטור \\(1+g_mR_S\\) מקטין את ההגבר ומגדיל את ההתנגדות לתוך ה-drain.',
      'כש-\\(g_mR_S\\gg1\\), ההגבר שואף ל-\\(-R_D/R_S\\): פחות רגיש ל-PVT וליניארי יותר.',
      'מלמטה למעלה הטרנזיסטור מכפיל התנגדות ב-\\(g_mr_o\\); מלמעלה למטה הוא מחלק.',
      'לתוך source עם \\(\\lambda=0\\): \\(1/(g_m+g_{mb})\\), בלי תלות ב-\\(R_D\\).'
    ],
    ids: [3, 18, 19, 23]
  },
  {
    key: '5.11', pdfPage: 7, title: 'Cascode',
    formulas: [
      '\\[R_{out}\\approx g_{m2}r_{o2}r_{o1}\\qquad |A_v|\\approx(g_mr_o)^2\\qquad \\text{swing}=V_{DD}-4V_{OV}\\]',
      '\\[C_{in}\\approx C_{GS1}+(1+g_{m1}/g_{m2})C_{GD1}\\approx C_{GS1}+2C_{GD1}\\]'
    ],
    points: [
      'M1 הופך מתח לזרם, M2 מעביר אותו ליציאה ומגן על M1 מתנודות היציאה.',
      'telescopic cascode: ארבעה overdrives נערמים, ולכן הטווח \\(V_{DD}-4V_{OV}\\).',
      'מילר: ההגבר מהשער של M1 לצומת X הוא רק כ-\\(-1\\), לא ההגבר הכולל.'
    ],
    ids: [20, 54]
  },
  {
    key: '5.12', pdfPage: 8, title: 'שלבים ב-PMOS: CS, CG ו-source follower',
    formulas: [
      '\\[\\text{CS: }A_v=-g_mR_D,\\ V_{out}=I_DR_D\\qquad \\text{CG: }A_v=+\\frac{R_D}{R_S+1/g_m}\\]',
      '\\[\\text{SF: }V_{out}=V_{in}+|V_{GS}|,\\ \\ A_v=\\frac{g_mR_S}{1+g_mR_S}\\qquad (A_v=1\\text{ for }R_S\\to\\infty)\\]'
    ],
    points: [
      'אותו מודל אות קטן כמו NMOS; ה-DC נמדד מ-\\(V_{DD}\\) והעומס תלוי לאדמה.',
      'CS עדיין הופך; CG ו-SF לא.',
      'PMOS follower מזיז למעלה ומקבל כניסות עד האדמה. well מחובר ל-source: אין body effect.',
      'CG עם עומס \\(r_{o2}\\): \\(A_v=(1+g_mr_{o1})\\frac{r_{o2}}{r_{o1}+r_{o2}}\\), \\(R_{in}=\\frac{r_{o1}+r_{o2}}{1+g_mr_{o1}}\\).'
    ],
    ids: [4, 25, 26, 55, 5, 27, 56]
  },
  {
    key: '5.13', pdfPage: 8, title: 'Headroom והגבר מקסימלי',
    formulas: [
      '\\[\\text{resistor: }|A_v|=\\frac{2V_{RD}}{V_{OV}}\\qquad \\text{diode: }|A_v|=\\frac{|V_{OV2}|}{V_{OV1}}\\]'
    ],
    points: [
      'יציאה מקסימלית: דיודה \\(V_{DD}-|V_{TH2}|\\), מקור זרם \\(V_{DD}-|V_{OV2}|\\), triode \\(V_{DD}\\).',
      'מינימום: \\(V_{out}\\ge V_{OV1}\\), ועוד ה-swing למטה.',
      'תמיד מורידים את ה-swing; התשובה בלי swing היא המסיח.'
    ],
    ids: [22, 21, 53]
  },
  {
    key: '6.1–6.2', pdfPage: 9, title: 'Latch, flip-flop, setup ו-hold',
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
    key: '6.3', pdfPage: 10, title: 'Max delay, min delay ו-clock skew',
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
    key: '6.5–6.6', pdfPage: 11, title: 'Steering logic: tri-state, charge sharing ו-contention',
    formulas: [
      '\\[N_{series}=\\frac{N_1N_2}{N_1+N_2}\\qquad V_{spike}=V_{CC}\\frac{C_2}{C_1+C_2}\\qquad V_A=V_{DD}\\frac{R}{R+R_{sus}}\\]'
    ],
    points: [
      'חוזק = מוליכות: בטור כמו נגדים בטור, במקביל מתחבר. tri-state: \\(N/2\\) מול \\(2N/3\\).',
      'charge sharing: הקוץ תלוי ביחס הקיבולים; לא לשתף מטען לצומת שלא מתאושש.',
      'contention: הדוחף וה-TG צריכים להוריד את הצומת מתחת לסף המיתוג.'
    ],
    ids: [32, 33, 58]
  },
  {
    key: '7.1–7.3', pdfPage: 12, title: 'התנגדות, קיבול ו-coupling של חוט',
    formulas: [
      '\\[R=R_\\square\\frac{L}{W}\\qquad C\\approx C_AA+C_PP,\\ P=2(L+W)\\qquad C_{eff}=C_c\\Big(1-\\frac{dV_B/dt}{dV_A/dt}\\Big)\\]'
    ],
    points: [
      'סופרים ריבועים: \\(L/W\\).',
      'בחוט צר ה-fringing שולט.',
      'שכן סטטי \\(C_c\\), מתחלף עם \\(0\\), מתחלף נגד \\(2C_c\\).'
    ],
    ids: [8, 34, 35]
  },
  {
    key: '7.4–7.6', pdfPage: 13, title: 'מודלים של חוט, Elmore ו-repeaters',
    formulas: [
      '\\[\\tau_E=\\sum_iR_iC_{down,i}\\qquad t_{50}\\approx0.69\\tau_E\\qquad t_{50}^{dist}\\approx0.38\\,rcL^2\\]'
    ],
    points: [
      'L model מגזים: כל הקיבול אחרי כל ההתנגדות. π ו-T עוקבים אחרי החוט.',
      'Elmore: כל נגד במסלול כפול כל הקיבול שאחריו, כולל ענפים צדדיים.',
      'repeaters: \\(k\\) קטעים נותנים \\(t/k+(k-1)t_{rep}\\).'
    ],
    ids: [36, 39, 59, 60]
  },
  {
    key: '7.7–7.8', pdfPage: 14, title: 'אינדוקטנס, קווי תמסורת ו-skin effect',
    formulas: [
      '\\[L_{loop}=L_{11}+L_{22}-2M\\qquad Z_0\\approx\\sqrt{l/c}\\qquad t_f=L\\sqrt{lc}\\qquad \\delta=\\frac{1}{\\sqrt{\\pi f\\mu\\sigma}}\\]'
    ],
    points: [
      'אינדוקטנס מוגדר ללולאה; חזרה קרובה מקטינה אותו.',
      'זמן מעוף בקו תמסורת גדל ליניארית באורך.',
      'skin: \\(\\delta\\propto1/\\sqrt f\\), משמעותי כש-\\(\\delta<H/2\\).'
    ],
    ids: [9, 37, 38]
  },
  {
    key: '8.1–8.2', pdfPage: 14, title: 'תהליך הייצור ו-design rules',
    formulas: [],
    points: [
      'n-well, active, poly, n+/p+, contacts, metal.',
      'poly לפני ההשתלה: self-aligned gate.',
      'DRC בודק גיאומטריה (רוחב, מרווח, הארכה), לא תזמון. OPC רץ אחרי tape-out.'
    ],
    ids: [11, 12]
  },
  {
    key: '8.3', pdfPage: 15, title: 'קריאת layout',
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
    key: '8.5–8.6', pdfPage: 16, title: 'Dennard ו-OPC',
    formulas: [
      '\\[\\tau\\to\\frac1\\kappa\\qquad P_{dev}\\to\\frac{1}{\\kappa^2}\\qquad \\frac{N}{A}\\to\\kappa^2\\qquad \\frac{P}{A}=\\text{const}\\]'
    ],
    points: [
      'Dennard נגמר כי \\(S\\ge60\\) mV/dec חוסם את הורדת \\(V_T\\) ו-\\(V_{DD}\\).',
      'OPC מעוות מראש את המסכה (bias, serifs, hammerheads, SRAFs).'
    ],
    ids: [42, 43]
  },
  {
    key: '9.1–9.3', pdfPage: 17, title: 'מראת הזרם הבסיסית',
    formulas: [
      '\\[I_{out}=\\frac{(W/L)_2}{(W/L)_1}I_{REF}\\qquad R_{in}\\approx\\frac{1}{g_{m1}},\\ \\ \\frac{i_{out}}{i_{in}}=\\frac{(W/L)_2}{(W/L)_1},\\ \\ R_{out}=r_{o2}\\]'
    ],
    points: [
      '\\(V_{GS}\\) מוגדר לא מגדיר זרם: \\(I\\propto V_{OV}^2\\).',
      'הדיודה מייצרת את \\(V_{GS}\\) מתוך \\(I_{REF}\\); בלי דיודה אין העתקה.',
      'יחסים בשרשרת מוכפלים; מראת PMOS הופכת sink ל-source.',
      'המראה מכפילה גם זרם אות: \\(A_v=g_{m1}R_L\\cdot\\) יחס המראה.'
    ],
    ids: [45, 13, 14, 46, 52, 64]
  },
  {
    key: '9.4–9.6', pdfPage: 18, title: 'דיוק, מראת cascode ו-low-voltage cascode',
    formulas: [
      '\\[\\frac{I_{D2}}{I_{D1}}=\\frac{1+\\lambda V_{DS2}}{1+\\lambda V_{DS1}}\\qquad V_{min}^{casc}=2V_{OV}+V_{TH}\\qquad V_{min}^{LV}=2V_{OV}\\]',
      '\\[V_{GS0}+V_{OV1}\\le V_b\\le V_{GS1}+V_{TH0}\\]'
    ],
    points: [
      'השגיאה באה מהבדל ב-\\(V_{DS}\\); cascode משווה אותם.',
      'מראת cascode מבזבזת \\(V_{TH}\\); low-voltage cascode מחזירה אותו.',
      'חלון \\(V_b\\): M1 התחתון קובע את המינימום, M0 העליון את המקסימום.'
    ],
    ids: [47, 48, 51, 63]
  },
  {
    key: '9.7', pdfPage: 19, title: 'Biasing של שלבי הגברה',
    formulas: [
      '\\[I_BR_B=I_{D1}R_S\\qquad A_v=-g_{m1}(r_{o1}\\parallel r_{o2}\\parallel R_G)\\]'
    ],
    points: [
      'שני מקורות זרם בטור נלחמים; צריך דיודה או משוב.',
      'עומס self-biased: ב-DC דיודה, באות מקור זרם (\\(C_G\\) מחזיק את השער).',
      'CG עם מראה: \\(R_B/R_S=(W/L)_1/(W/L)_B\\).'
    ],
    ids: [49, 50]
  }
];
