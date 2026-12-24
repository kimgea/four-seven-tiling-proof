// Usage: skyline width height larger-side. Height 0 searches for an
// infinite upward extension. Hitting a storage or search limit exits 2.
// Each column stores its filled height. Grid cells above it are stale.
#include <stdio.h>
#include <stdlib.h>
enum { MAX=1100, K=18000, LIMIT=150000000 };
#ifndef SLOPE
#define SLOPE 2
#endif
#if SLOPE < 0
#error The boundary checks require a nonnegative slope
#endif
static int w,h,big,possible[MAX+1],top[MAX],grid[MAX][MAX],highest,unbounded;
static int X[K],Y[K],S[K],neighbor[K][24],degree[K],left[K],mate[K];
static long long seen[K],stamp;
static int changes[K*24],previous[K*24],used,nodes,peak;
// Check a failed augment independently of edge lists, mate and left.
// For each visited demand, read its entire perimeter on the grid.
#ifdef AUDIT
static int demands[K],nd;
static long long counted[K],failures;
static int contact(int i,int a,int b){
    if(a<0 || a>=w || b<0 || b>=h)return 0;
    if(b>=top[a])abort();
    int j=grid[b][a];
    if(X[j]>a || X[j]+S[j]<=a || Y[j]>b || Y[j]+S[j]<=b)abort();
    if(S[j]==S[i] || counted[j]==stamp)return 0;
    counted[j]=stamp;
    return 1;
}
static void audit(void){
    int available=0;
    for(int k=0;k<nd;k++){
        int i=demands[k],a=X[i],b=Y[i],s=S[i];
        if(s!=S[demands[0]])abort();
        for(int t=0;t<s;t++)
            available+=contact(i,a+t,b-1)+contact(i,a+t,b+s)
                +contact(i,a-1,b+t)+contact(i,a+s,b+t);
    }
    if(available>=nd)abort();
    failures++;
}
#endif
// Two separate injections, one in each direction. A vertex may appear
// once as a demand and once as a resource. Only sealed demands are added.
static int augment(int i){
    if(seen[i]==stamp)return 0;
    seen[i]=stamp;
#ifdef AUDIT
    demands[nd++]=i;
#endif
    for(int k=0;k<degree[i];k++){
        int j=neighbor[i][k];
        if(!mate[j] || augment(mate[j])){
            if(used==K*24)exit(2);
            changes[used]=j;
            previous[used++]=mate[j];
            mate[j]=i;
            return 1;
        }
    }
    return 0;
}
static int visit(int n){
    if(++nodes>LIMIT){fprintf(stderr,"cutoff peak %d\n",peak);exit(2);}
    int x=-1,y=h,mask=0,low=h;
    // Each valley floor must be tiled by whole sides. Prefer the least
    // weighted lower-left coordinate after filling the entire bottom.
    for(int a=0,b;a<w;a=b){
        int t=top[a];
        if(t<low)low=t;
        for(b=a+1;b<w && top[b]==t;b++);
        if(t==h || (a && top[a-1]<t) || (b<w && top[b]<t))continue;
        int m=0;
        for(int s=4;s<=big;s+=big-4)
            if(b-a>=s && possible[b-a-s] && (unbounded || (h-t>=s && possible[h-t-s])))
                m|=1<<s;
        if(!m)return 0;
        if(x<0 || (y && (!t || 2*t+a*SLOPE<2*y+x*SLOPE))){x=a;y=t;mask=m;}
    }
    if(low>peak)peak=low;
    if(x<0){
        for(int i=1;i<n;i++)printf("%d %d %d\n",X[i],Y[i],S[i]);
        return 1;
    }
    for(int s=big;s>=4;s-=big-4)if(mask&(1<<s)){
        if(y+s>=MAX && unbounded){fprintf(stderr,"depth cutoff\n");exit(2);}
        if(y+s>highest)highest=y+s;
        if(big==7){
            // Finish the entire bottom before moving up. Reflect a
            // completed bottom word so its first unequal digit is 4.
            if(!y && x+s==w){
                int j=1;
                while(j<=n/2 && S[j]==(j==1?s:S[n+1-j]))j++;
                if(j<=n/2 && S[j]==7)continue;
            }
            if(y==0 && (s==4 || x+s==w)){
                int r=0;
                while(r<n-1 && S[n-r-1]==7)r++;
                if(s==4 && (x+s==w || (r==n-1 ? r!=1 && r<4 : r!=2 && r<5)))continue;
                if(s==7 && r<n-1 && r!=0 && r<3)continue;
            }
            if(s==4 && y && ((!x && S[grid[y-1][0]]==4) ||
                    (x+s==w && S[grid[y-1][w-1]]==4)))continue;
            if(x && x<28 && S[grid[y][0]]==4 && (s!=4 || Y[grid[y][0]]!=y))continue;
            if(x+s==w && s==4){
                int valid=1;
                for(int i=x-24;i<x;i+=4)
                    if(i<0 || S[grid[y][i]]!=4 || Y[grid[y][i]]!=y || X[grid[y][i]]!=i)valid=0;
                if(!valid)continue;
            }
        }
        X[n]=x;Y[n]=y;S[n]=s;
        int adj[21],m=0;
        for(int i=0;i<s;i++){
            if(y)adj[m++]=grid[y-1][x+i];
            if(x && top[x-1]>y+i)adj[m++]=grid[y+i][x-1];
            if(x+s<w && top[x+s]>y+i)adj[m++]=grid[y+i][x+s];
        }
        // Count perimeter units still facing empty interior cells.
        left[n]=s*((y>0)+(y+s<h)+(x>0)+(x+s<w))-m;
        degree[n]=0;
        int sealed[22],z=0;
        for(int i=0;i<m;i++){
            int p=adj[i];
            if(!--left[p])sealed[z++]=p;
            if(S[p]==s)continue;
            if(degree[p] && neighbor[p][degree[p]-1]==n)continue;
            neighbor[n][degree[n]++]=p;
            neighbor[p][degree[p]++]=n;
        }
        if(!left[n])sealed[z++]=n;
        for(int i=x;i<x+s;i++){
            top[i]=y+s;
            for(int j=y;j<y+s;j++)grid[j][i]=n;
        }
        int saved=used,ok=1;
        for(int j=0;j<z;j++){
            stamp++;
#ifdef AUDIT
            nd=0;
#endif
            if(!augment(sealed[j])){
#ifdef AUDIT
                audit();
#endif
                ok=0;break;
            }
        }
        if(ok && visit(n+1))return 1;
        for(int i=x;i<x+s;i++)top[i]=y;
        while(used>saved){used--;mate[changes[used]]=previous[used];}
        for(int i=0;i<degree[n];i++)degree[neighbor[n][i]]--;
        for(int i=0;i<m;i++)left[adj[i]]++;
    }
    return 0;
}
int main(int argc,char **argv){
    if(argc!=4)return 2;
    w=atoi(argv[1]);h=atoi(argv[2]);big=atoi(argv[3]);
    if(w<1 || h<0 || w>256 || h>MAX || (big!=5 && big!=7))return 2;
    if(!h){unbounded=1;h=MAX;}
    possible[0]=1;
    for(int t=4;t<=MAX;t++)possible[t]=possible[t-4] || (t>=big && possible[t-big]);
    int ok=visit(1);
#ifdef AUDIT
    fprintf(stderr,"Hall checks %lld ",failures);
#endif
    fprintf(stderr,"%dx%d %s nodes %d peak %d highest %d\n",w,unbounded?0:h,ok?"YES":"NO",nodes,peak,highest);
}
