import json,sys,re
sys.path.insert(0,'/home/claude/v2src')
import importlib, expl_a, expl_b
importlib.reload(expl_a); importlib.reload(expl_b)

from PIL import Image as _Im
def _scales(n, letters):
    base = '/home/claude/vlsi-quiz2-prep/assets/questions/'
    sw = _Im.open(f'{base}{n:02d}-stem.webp').size[0]
    return {L: round(_Im.open(f'{base}{n:02d}-opt-{L}.webp').size[0] / sw, 3) for L in letters}

E={**expl_a.E,**expl_b.E}
bank=json.load(open('/home/claude/v2src/bank2.json'))
out=[]
for b in bank:
    e=E[b['id']]; n=b['id']
    letters=[chr(65+i) for i in range(len(b['options']))]
    st=f"Question {n}\n{b['lecture']} {b['lectureName']} · {b['topic']} · {b['difficulty']}\n{b['stem']}\n"+'\n'.join(f"{l}. {o}" for l,o in zip(letters,b['options']))
    out.append({"id":n,"page":b['page'],"lecture":int(b['lecture'][1]),"lectureName":b['lectureName'],"topic":b['topic'],"difficulty":b['difficulty'],
      "options":letters,"answer":b['answer'],"questionImage":f"assets/questions/{n:02d}-question.webp","answerImage":f"assets/questions/{n:02d}-answer.webp","stemImage":f"assets/questions/{n:02d}-stem.webp","optionImages":{L:f"assets/questions/{n:02d}-opt-{L}.webp" for L in letters},"optionScale":_scales(n,letters),
      "searchText":st,"summary":e['summary'],"steps":e['steps'],"prerequisites":e['prereq'],"pitfall":e['pitfall'],"formula":e['formula'],"sourceNote":None})
js=json.dumps(out,ensure_ascii=False)
assert not re.search(r'text\{[^}]*[֐-׿]',js), 'hebrew in math'
open('/home/claude/vlsi-quiz2-prep/questions.js','w',encoding='utf-8').write('window.QUESTIONS = '+js+';\n')
print(len(out))
