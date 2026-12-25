# #704's shipping build from the shipped engine and x-draw.html.   python3 build.py x-draw.html engine.html out.html
import sys,re
d=open(sys.argv[1]).read(); e=open(sys.argv[2]).read()
def r(a,b,n=1):
    global d
    assert d.count(a)==n,(d.count(a),a[:120]); d=d.replace(a,b)
r("{name:'BIRTH_ENERGY_COST', get:()=>BIRTH_ENERGY_COST, set:v=>{BIRTH_ENERGY_COST=v;}, lo:0.25, hi:0.25}","{name:'BIRTH_ENERGY_COST', get:()=>BIRTH_ENERGY_COST, set:v=>{BIRTH_ENERGY_COST=v;}, lo:0.01, hi:8}")   # held only for paired runs
i=d.index('/* #701: TASK_ASK=1'); j=d.index('const TASK_ASK=',i)
d=d[:i]+'''/* #704: TASK_ASK=1 - ORGANISMS THAT GROW, BESIDE THE WORLD OF WORDS. Everything a creature publishes is built from words it heard, so one small pump answers every task (#690) and programs stay about 16 instructions long. Here each
   creature also INHERITS A CIRCUIT of its own (aProg: IN, NAND, COPY, OUT on four words; nobody else's words), run once at birth on the bare inputs. The world asks for particular functions; a creature's circuit does the asks it
   outputs. When a tenth of the living can do two things, the world asks for the two put together (NAND of two mastered functions; level = 1 + the higher level of its parts). A birth has two parents: the program comes from the
   earner, as before, and the circuit from the most able of ASK_SEX creatures drawn from all who asked for a birth that tick (ASK_SEX=1: a random one, the drift control). Nothing a circuit does reaches the words, and it draws from
   its own generator, so the world of words is the one without it. Tried and removed: births ranked by skill as well as income (#701), and own skills as raw material for the words (#702, #703). lab/port/bench/asks.c is the model. */
'''+d[j:]
r("(__tk('__TASK_ASK',1)|0):0","(__tk('__TASK_ASK',TASK_NMAX<=9?1:0)|0):0"); r("ASK_B=__tk('__TASK_ASKB',30)/1000, ",""); r("ASK_OWN=__tk('__TASK_ASKOWN',0)|0, ","")
i=d.index('/* ASK_OWN=1: INPUT goes on'); j=d.index('function askMove(',i); d=d[:i]+d[j:]
r("ASK_ON&&ASK_B>0&&ASK_SEX===0?rScore(i)*Math.exp(ASK_B*aSum[i]):rScore(i)","rScore(i)")
i=d.index("  if(t===0&&ASK_ON&&ASK_OWN!==0"); j=d.index('\n',i)+1; line=d[i:j]; assert line.count('\n')==1; d=d[:i]+d[j:]
r("if(ASK_ON&&ASK_SEX>0)askDon=","if(ASK_ON)askDon=")
d=d.replace("ASK_SEX=__tk('__TASK_ASKSEX',7)|0","ASK_SEX=Math.max(1,__tk('__TASK_ASKSEX',7)|0)")
assert 'ASK_OWN' not in d and 'ASK_B>' not in d and 'askOwn' not in d and '`' not in d[d.index('/* #704: TASK_ASK=1'):d.index('function askLoad')]
open(sys.argv[3],'w').write(d)
