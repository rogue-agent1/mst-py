#!/usr/bin/env python3
"""Minimum spanning tree — Kruskal's algorithm."""
import argparse,json
class UF:
    def __init__(s,n): s.p=list(range(n));s.r=[0]*n
    def find(s,x):
        while s.p[x]!=x: s.p[x]=s.p[s.p[x]];x=s.p[x]
        return x
    def union(s,a,b):
        a,b=s.find(a),s.find(b)
        if a==b: return False
        if s.r[a]<s.r[b]: a,b=b,a
        s.p[b]=a;
        if s.r[a]==s.r[b]: s.r[a]+=1
        return True
def kruskal(n,edges):
    edges.sort(key=lambda e:e[2]);uf=UF(n);mst=[];cost=0
    for u,v,w in edges:
        if uf.union(u,v): mst.append((u,v,w));cost+=w
    return mst,cost
def main():
    p=argparse.ArgumentParser();p.add_argument("file")
    a=p.parse_args();data=json.load(open(a.file))
    mst,cost=kruskal(data["n"],data["edges"])
    for u,v,w in mst: print(f"  {u} -- {v} (weight {w})")
    print(f"Total cost: {cost}")
if __name__=="__main__": main()
