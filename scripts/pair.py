"""Convert x y side triples into a matching, minimizing point-only contacts."""
from collections import deque
import sys

def assign(tiles,edge=False):
    a,b = [sorted(((x,y) for x,y,s in tiles if s==k),key=lambda t:t[::-1]) for k in (4,7)]
    assert len(a)==len(b) and len(a)*2==len(tiles)
    adj=[]
    for x,y in a:
        row={}
        for j,(u,v) in enumerate(b):
            dx=min(x+4,u+7)-max(x,u)
            dy=min(y+4,v+7)-max(y,v)
            if min(dx,dy)==0 and max(dx,dy)>=int(edge):
                row[j]=int(dx==dy)
        adj.append(row)
    # Minimum-cost augmenting paths in the residual bipartite graph.
    mate={}
    for root in range(len(a)):
        dist={root:0}
        prev={}
        todo=deque([root])
        best=(len(a)+1,None)
        while todo:
            i=todo.popleft()
            for j,w in adj[i].items():
                d=dist[i]+w
                if j not in mate:
                    if d<best[0]:best=d,(i,j)
                    continue
                k=mate[j]
                d-=adj[k][j]
                if k not in dist or d<dist[k]:
                    dist[k]=d
                    prev[k]=(i,j)
                    todo.append(k)
        if best[1] is None:raise ValueError(f"no matching at small square {root}")
        i,j=best[1]
        while True:
            mate[j]=i
            if i==root:break
            i,j=prev[i]
    print(len(mate),"pairs,",sum(adj[i][j] for j,i in mate.items()),"point contacts",file=sys.stderr)
    return [(*a[i],*b[j]) for j,i in sorted(mate.items(),key=lambda t:t[1])]

if __name__=="__main__":
    for i,pair in enumerate(assign([tuple(map(int,l.split())) for l in sys.stdin]),1):
        print(i,*pair)
