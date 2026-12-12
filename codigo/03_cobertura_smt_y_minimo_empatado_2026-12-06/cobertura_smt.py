#!/usr/bin/env python3
"""E01: SMT of coverage of parameter reductions, NOT coefficient identities.
Uses the system Z3 C API through ctypes; no third-party Python module.
Replays each query with proof production. No finite height bound in queries.
"""
from pathlib import Path
import ctypes as C
import json,sys
base=Path(__file__).resolve().parent
out=base/'smt';out.mkdir(exist_ok=True)
z=C.CDLL('libz3.so.4')
z.Z3_mk_config.restype=C.c_void_p
z.Z3_del_config.argtypes=[C.c_void_p]
z.Z3_mk_context.argtypes=[C.c_void_p];z.Z3_mk_context.restype=C.c_void_p
z.Z3_del_context.argtypes=[C.c_void_p]
z.Z3_eval_smtlib2_string.argtypes=[C.c_void_p,C.c_char_p];z.Z3_eval_smtlib2_string.restype=C.c_char_p
z.Z3_get_full_version.restype=C.c_char_p

def evaluate(s):
 cfg=z.Z3_mk_config();ctx=z.Z3_mk_context(cfg);z.Z3_del_config(cfg)
 try:return z.Z3_eval_smtlib2_string(ctx,s.encode()).decode()
 finally:z.Z3_del_context(ctx)

def And(*xs):return '(and '+' '.join(xs)+')'
def Or(*xs):return '(or '+' '.join(xs)+')'
def Not(x):return f'(not {x})'
def eq(a,b):return f'(= {a} {b})'
def mn(a,b):return f'(ite (<= {a} {b}) {a} {b})'
def mx(a,b):return f'(ite (>= {a} {b}) {a} {b})'
def decl(vars):return '\n'.join(f'(declare-const {v} Int)' for v in vars.split())+'\n'
def define(name,expr,sort='Int'):return f'(define-fun {name} () {sort} {expr})\n'
def defs(mapping):return ''.join(define(n,e) for n,e in mapping.items())

def query(name,pre,assumptions,conclusion,negative_control=False):
 source='(set-option :produce-proofs true)\n(set-logic QF_LIA)\n'+pre+''.join(f'(assert {x})\n' for x in assumptions)+f'(assert {Not(conclusion)})\n(check-sat)\n'
 result=evaluate(source).strip()
 if result not in ('sat','unsat','unknown'):raise RuntimeError(result)
 suffix={'unsat':'(get-proof)\n','sat':'(get-model)\n','unknown':''}[result]
 proof=evaluate(source+suffix)
 (out/(name+'.smt2')).write_text(source+suffix)
 (out/(name+'.log')).write_text(proof)
 print(name,result,flush=True)
 results.append({'name':name,'result':result,'negative_control':negative_control})
 if (not negative_control and result!='unsat') or (negative_control and result!='sat'):
  print(proof);(base/'resultados_smt.json').write_text(json.dumps(results,indent=2));sys.exit(2)

results=[]
# Tied: highs (u,u,C,B,A). S is weight of two u and four 1.
pre=decl('u C B A Cp Bp Ap')+defs({'S':'(+ (* 2 u) 4)','G':'(- (+ B C) A)','k':'(+ S G)','d':'(- A B)','T':mx('u','(+ k 1)'),'cap':mx('(+ C 1)','(div (- (+ S C 8) d) 2)'),'Gp':'(- (+ Bp Cp) Ap)','kp':'(+ S Gp)','measure':'(+ A B C)','measurep':'(+ Ap Bp Cp)'})
D=And('(<= 2 u 12)','(<= u C B A)')
Dp=And('(<= u Cp Bp Ap)','(>= kp 0)')
N='(< k 0)'
rep0=And('(>= k 0)','(<= C (+ u 2))','(<= B cap)')
rep1=And('(<= 0 k (+ (* 2 S) 7))','(>= C (+ u 3))','(>= C (- k S))','(<= C B (+ k 1))')
rep=Or(rep0,rep1)
g3=And('(>= C (+ u 3))','(>= G (+ S 8))')
g2=And('(>= k 0)','(<= C (+ u 2))','(> B cap)')
gc=And('(>= C (+ u 3))','(<= 0 k (+ (* 2 S) 7))','(> B T)')
rel3=And(eq('Ap','(- A 2)'),eq('Bp','(- B 2)'),eq('Cp','(- C 2)'))
rel2=And(eq('Ap','(- A 1)'),eq('Bp','(- B 1)'),eq('Cp','C'))
relc=And(eq('Cp',mn('C','T')),eq('Bp',mn('B','T')),eq('Ap','(- (+ Bp Cp S) k)'))
query('T01_progress',pre,[D],Or(N,rep,g3,g2,gc))
query('T02_terminal',pre,[D,Not(N),Not(Or(g3,g2,gc))],rep)
query('T03_termination_measure_nonnegative',pre,[D], '(>= measure 0)')
query('T04_three_valid',pre,[D,g3,rel3],And(Dp,'(> Cp u)','(>= Gp (+ S 6))',eq('kp','(- k 2)')))
query('T05_three_decreases',pre,[D,g3,rel3],And('(>= measurep 0)','(< measurep measure)'))
query('T06_two_valid',pre,[D,g2,rel2],And(Dp,'(> Bp Cp)','(>= (+ Ap Bp) (+ S C 7))',eq('kp','k'),eq('(- Ap Bp)','d')))
query('T07_two_decreases',pre,[D,g2,rel2],And('(>= measurep 0)','(< measurep measure)'))
query('T08_cut_valid',pre,[D,gc,relc],And(Dp,'(>= T (+ k 1))',eq('kp','k'),'(<= Cp C)','(<= Bp B)','(<= Ap A)'))
query('T09_cut_decreases',pre,[D,gc,relc],And('(>= measurep 0)','(< measurep measure)'))
query('T10_cut_lands',pre,[D,gc,relc],Or('(<= Cp (+ u 2))',And('(<= 0 kp (+ (* 2 S) 7))','(>= Cp (+ u 3))','(>= Cp (- kp S))','(<= Cp Bp (+ kp 1))')))
query('T11_small_rep_bound',pre,[D,rep0], '(<= A (+ (* 3 S) 9))')
query('T12_large_rep_bound',pre,[D,rep1], '(<= A (+ (* 3 S) 9))')
query('T13_low_tie_included',pre,[D,'(>= k 0)','(= B C)','(<= C (+ u 2))'],rep0)
# Unique: NEW symbolic obligations only, never enumerate profiles.
pre=decl('u D C B A Dp Cp Bp Ap j')+defs({'S':'(+ u 4)','G':'(- (+ B C D) A)','k':'(+ S G)','K':'(+ (* 2 S) (* 2 u) 9)','T':mx('(+ u 1)','(+ k 1)'),'Gp':'(- (+ Bp Cp Dp) Ap)','kp':'(+ S Gp)','measure':'(+ A B C D)','measurep':'(+ Ap Bp Cp Dp)','N':'(+ (* 2 A) k)','h':'(+ k A (- j) 1)'})
D=And('(<= 2 u 12)','(< u D)','(<= D C B A)')
Dp=And('(< u Dp)','(<= Dp Cp Bp Ap)','(>= kp 0)')
N='(< k 0)'
rep=And('(<= 0 k K)','(<= D C B T)')
# Stop the descent as soon as k is bounded by K; all those high-k reps
# are already covered by the original affine-ray test.
g4=And('(> k K)','(> D (+ u 1))')
g3=And('(> k K)','(= D (+ u 1))')
gc=And('(<= 0 k K)','(> B T)')
rel4=And(eq('Ap','(- A 1)'),eq('Bp','(- B 1)'),eq('Cp','(- C 1)'),eq('Dp','(- D 1)'))
rel3=And(eq('Ap','(- A 2)'),eq('Bp','(- B 2)'),eq('Cp','(- C 2)'),eq('Dp','D'))
relc=And(eq('Dp',mn('D','T')),eq('Cp',mn('C','T')),eq('Bp',mn('B','T')),eq('Ap','(- (+ Bp Cp Dp S) k)'))
query('U01_progress',pre,[D],Or(N,rep,g4,g3,gc))
query('U02_terminal',pre,[D,Not(N),Not(Or(g4,g3,gc))],rep)
query('U03_measure_nonnegative',pre,[D],'(>= measure 0)')
query('U04_four_valid',pre,[D,g4,rel4],And(Dp,'(>= Gp (+ S 6))','(>= G (+ S 6))',eq('kp','(- k 2)')))
query('U05_four_decreases',pre,[D,g4,rel4],And('(>= measurep 0)','(< measurep measure)'))
query('U06_three_valid',pre,[D,g3,rel3],And(Dp,'(> Cp Dp)','(>= (- Gp Dp) (+ S Dp 6))','(>= Gp (+ S 6))',eq('kp','(- k 2)')))
query('U07_three_decreases',pre,[D,g3,rel3],And('(>= measurep 0)','(< measurep measure)'))
query('U08_cut_valid',pre,[D,gc,relc],And(Dp,'(>= T (+ k 1))',eq('kp','k'),'(<= Ap A)','(<= Bp B)','(<= Cp C)','(<= Dp D)'))
query('U09_cut_decreases',pre,[D,gc,relc],And('(>= measurep 0)','(< measurep measure)'))
query('U10_cut_lands',pre,[D,gc,relc],And('(<= 0 kp K)','(<= Dp Cp Bp T)'))
query('U11_rep_bound',pre,[D,rep], '(<= A (+ (* 9 u) 41))')
query('U12_high_k_J_in_peak',pre,[D,'(>= k (+ (* 2 S) 6))','(> j (div (+ N 1) 2))','(<= j (div (+ N 9) 2))'],And('(>= h 0)','(<= (* 2 h) k)'))
# Negative control, intentionally omit the target guard for three-high translation:
# a source with C=u+1 cannot be lowered by 2 while retaining the two minima.
pre2=decl('u C B A Cp Bp Ap')+defs({'S':'(+ (* 2 u) 4)','G':'(- (+ B C) A)'})
query('NC01_missing_strict_separation',pre2,['(<= 2 u 12)','(<= u C B A)','(= C (+ u 1))',eq('Cp','(- C 2)'),eq('Bp','(- B 2)'),eq('Ap','(- A 2)')],'(> Cp u)',True)
(base/'resultados_smt.json').write_text(json.dumps({'z3':z.Z3_get_full_version().decode(),'queries':results},indent=2))
