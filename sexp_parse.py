#!/usr/bin/env python3
"""S-expression parser and formatter."""
import sys,re
def parse(s):
    tokens=re.findall(r'\(|\)|[^\s()]+',s); return _parse(iter(tokens))
def _parse(it):
    for tok in it:
        if tok=="(":
            lst=[]
            for tok2 in it:
                if tok2==")": return lst
                elif tok2=="(":
                    it2=_wrap(tok2,it); lst.append(_parse(it2))
                else: lst.append(_atom(tok2))
            return lst
        return _atom(tok)
def _wrap(first,it):
    yield first
    yield from it
def _atom(s):
    try: return int(s)
    except ValueError:
        try: return float(s)
        except ValueError: return s
def fmt(obj,indent=0):
    if isinstance(obj,list):
        if all(not isinstance(x,list) for x in obj): return "("+(" ".join(str(x) for x in obj))+")"
        parts=["("]
        for i,x in enumerate(obj): parts.append(("" if i==0 else " "*(indent+1))+fmt(x,indent+1))
        return "\n".join(parts)+")"
    return str(obj)
if __name__=="__main__":
    s="(define (square x) (* x x))"
    tree=parse(s)
    print(f"Parsed: {tree}")
    print(f"Formatted:\n{fmt(tree)}")
    assert tree==["define",["square","x"],["*","x","x"]]
    print("S-expression parser OK")
