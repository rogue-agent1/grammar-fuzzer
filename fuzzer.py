#!/usr/bin/env python3
"""fuzzer - Grammar-based test input generator."""
import argparse, random

class Grammar:
    def __init__(self): self.rules={}
    def rule(self,name,*alts): self.rules[name]=list(alts)
    def generate(self,start="<start>",max_depth=10,depth=0):
        if depth>max_depth: return self._shortest(start)
        if start not in self.rules: return start
        alt=random.choice(self.rules[start])
        return "".join(self.generate(sym,max_depth,depth+1) for sym in alt)
    def _shortest(self,sym):
        if sym not in self.rules: return sym
        for alt in self.rules[sym]:
            if all(s not in self.rules for s in alt): return "".join(alt)
        return ""

def json_grammar():
    g=Grammar()
    g.rule("<start>",["<value>"])
    g.rule("<value>",["<object>"],["<array>"],["<string>"],["<number>"],["true"],["false"],["null"])
    g.rule("<object>",["{}"],['{"k":',"<value>","}"])
    g.rule("<array>",["[]"],["[","<value>","]"])
    g.rule("<string"],['"abc"'],['"test"'],['"x"'])
    g.rule("<number>",["0"],["42"],["3.14"],["-1"])
    return g

def url_grammar():
    g=Grammar()
    g.rule("<start>",["<scheme>","://","<host>","<path>"])
    g.rule("<scheme>",["http"],["https"])
    g.rule("<host>",["example.com"],["test.org"],["localhost"])
    g.rule("<path>",[""],["/"],["/<seg>"],["/<seg>/<seg>"])
    g.rule("<seg>",["api"],["v1"],["users"],["data"])
    return g

def main():
    p=argparse.ArgumentParser(description="Grammar fuzzer")
    p.add_argument("--grammar",choices=["json","url"],default="url")
    p.add_argument("-n",type=int,default=10)
    p.add_argument("--seed",type=int,default=42)
    args=p.parse_args(); random.seed(args.seed)
    gs={"json":json_grammar,"url":url_grammar}
    g=gs[args.grammar]()
    print(f"Grammar: {args.grammar} ({len(g.rules)} rules)\n")
    for i in range(args.n):
        print(f"  [{i+1}] {g.generate(max_depth=5)}")

if __name__=="__main__":
    main()
