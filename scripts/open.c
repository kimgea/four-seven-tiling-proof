// Positive argument: open right edge. Keep the last square whole.
// =W: close both walls. +47 =150: search the paired-panel construction.
// Same tile encoding as check.c. Search logs go to stderr.
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>
enum { BIG=7, USED=16, N=48, MAXW=N*4, CAP=8000000, HASH=1<<24, LINKS=30000000 };
typedef unsigned char Tile;
typedef struct { Tile a[N+1]; } State;
static State queue[CAP];
static int table[HASH], count, width, possible[MAXW+1];
static int side(Tile a){return (a&8)?BIG:4;}
static int life(Tile a){return a&7;}
static Tile old[N+1],line[N+1];
static int start[N+1],left[N+1],n,stop,closed,panel,reset,twin;
typedef uint64_t Mask;
static int end[CAP+1], to[LINKS], links, owner[CAP], source;
static int cut;
enum { FILTER=1<<23 };
typedef unsigned __int128 Key;
static Key allow[FILTER];
static int allowed(const Tile *a,int insert){
    // Project to the next event within cut. Ignore the final matched bit
    // because a partner to the right may disappear under projection.
    if(!cut)return 1;
    int k=0,t=7,x=0;
    while(x<cut){
        if(life(a[k])<t)t=life(a[k]);
        x+=side(a[k++]);
    }
    Key v=0;
    for(int i=0;i<k;i++)v=(v<<5)|(a[i]-t+1);
    v&=~(Key)USED;
    uint32_t h=(((uint64_t)v^(uint64_t)(v>>64))*11400714819323198485ull)>>(64-23);
    for(int j=0;j<FILTER;j++){
        if(allow[h]==v)return 1;
        if(!allow[h]){
            if(insert)allow[h]=v;
            return insert;
        }
        h=(h+1)&(FILTER-1);
    }
    exit(2);
}
static unsigned char color[CAP];
static int parent[CAP],level[CAP];
static void recover(int u){
    fprintf(stderr,"rectangle %d x %d\n",width,level[u]);
    while(u>=0){
        int p=parent[u],base=p<0?0:level[p],x=0;
        for(int j=0;queue[u].a[j];j++){
            Tile a=queue[u].a[j];
            int s=side(a);
            if(level[u]+life(a)-1-s==base)printf("%d %d %d\n",x,base,s);
            x+=s;
        }
        u=p;
    }
}
static int finish(Mask need){
    if(!need)return 1;
    int i=__builtin_ctzll(need);
    if(i==n-1)return !closed;
    return (need&(2ull<<i)) && side(old[i])!=side(old[i+1]) &&
        finish(need^(3ull<<i));
}
static void push(int k){
    if(!allowed(line,0))return;
    if(closed){
        Tile rev[N+1]={0};
        for(int i=0;i<k;i++)rev[i]=line[k-1-i];
        if(!allowed(rev,0))return;
    }
    int t=7;
    for(int i=0;i<k;i++) if(life(line[i])<t)t=life(line[i]);
    State st={0};
    uint32_t h=0;
    for(int i=0;i<k;i++){
        st.a[i]=line[i]-t+1;
        h=(h^st.a[i])*16777619u;
    }
    h^=h>>16;
    for(unsigned p=h&(HASH-1);;p=(p+1)&(HASH-1)){
        if(!table[p]){
            if(count==CAP){stop=2;return;}
            queue[count]=st;
            if(closed){
                parent[count]=source;
                level[count]=(source<0?0:level[source])+t;
            }
            table[p]=++count;
        }
        int v=table[p]-1;
        if(memcmp(&st,&queue[v],sizeof st))continue;
        if(!closed && source>=0 && owner[v]!=source+1){
            if(links==LINKS){stop=2;return;}
            to[links++]=v;
            owner[v]=source+1;
        }
        return;
    }
}

static void generate(int x,int k,Mask keep,Mask need){
    if(stop)return;
    if(need){
        int i=__builtin_ctzll(need);
        if(x>=width || start[i+1]<x){
            need&=need-1;
            if(i==n-1 && !closed)generate(x,k,keep,need);
            if((need & (2ull<<i)) && side(old[i+1])!=side(old[i]))
                generate(x,k,keep,need^(2ull<<i));
            for(int j=k-1;j>=0;j--){
                int r=left[j]+side(line[j]);
                if(r<start[i])break;
                if(left[j]<=start[i+1] && !(line[j]&USED) && side(line[j])!=side(old[i])){
#ifdef EDGE_ONLY
                    // A survivor shares a vertical edge. A new square
                    // needs strictly positive horizontal overlap.
                    if(life(line[j])==side(line[j]) &&
                       (r==start[i] || left[j]==start[i+1]))continue;
#endif
                    line[j]+=USED;
                    generate(x,k,keep,need);
                    line[j]-=USED;
                }
            }
            return;
        }
    }
    if(x>=width){push(k);return;}
    // A pending square can still change flags as far as seven units back.
    if(x>=cut+7 && x<cut+14 && !allowed(line,0))return;
    left[k]=x;
    int i=keep?__builtin_ctzll(keep):n;
    if(i<n && start[i]==x){
        line[k]=old[i]-1;
        generate(start[i+1],k+1,keep&(keep-1),need);
    }else for(int s=4;s<=BIG;s+=BIG-4){
        if(twin){
            // Union of the three live slab patterns and their reflections.
            if(x<47 || x>=103){
                int a=x<47?x:150-x-s;
                if(s==7 && a!=0 && a!=11 && a!=18 && a!=22 && a!=29 && a!=36 && a!=40)continue;
                if(s==4 && a!=7 && a!=18 && a!=25 && a!=36 && a!=43)continue;
            }else if(x+s>103 || (x<75 && x+s>75))continue;
        }
        if(panel){
            if(x+s>width || (x<panel && x+s>panel))continue;
            if(x<panel && !reset && side(old[k])!=s)continue;
        }
        if(closed && (x+s>width || !possible[width-x-s]))continue;
        // On a genuine bottom wall the first two A columns need
        // at least two B columns between them. Three B would strand
        // the middle B. Apply only to the unrestricted rectangle tests.
        if(closed && !twin && source<0 && (s==4 || x+s==width)){
            int r=0;
            while(r<k && side(line[k-r-1])==7)r++;
            if(s==4 && (x+s==width || (r==k ? r!=1 && r<4 : r<2 || r==3)))continue;
            if(s==7 && r<k && r!=0 && r<3)continue;
        }
        if(source<0 && s==4 && (!k || (k>=2 && side(line[k-1])==4 && side(line[k-2])==4)))continue;
        if(i<n && (x+s>start[i] || !possible[start[i]-x-s]))continue;
        line[k]=s==4?4:8+BIG;
        generate(x+s,k+1,keep,need);
    }
}
#ifdef REPORT_HEIGHTS
static unsigned char is_top[CAP];
// Each normalized state represents the instant of its next retirement.
// Recover the elapsed time from the leftmost tile and its successor.
static void report_heights(int initial){
    unsigned char *reach=calloc(8*count,1);
    if(!reach)exit(2);
    int live=0;
    for(int q=0;q<count;q++)if(color[q])level[live++]=q;
    for(int q=0;q<initial;q++)if(color[q]){
        Tile a=queue[q].a[0];
        reach[(side(a)-life(a)+1)*count+q]=1;
    }
    for(int y=1;y<=REPORT_HEIGHTS;y++){
        int success=0;
        for(int i=0;i<live;i++){
            int u=level[i];
            unsigned char *slot=&reach[(y%8)*count+u];
            if(!*slot)continue;
            *slot=0;
            success|=is_top[u];
            int r=life(queue[u].a[0]);
            for(int j=end[u];j<end[u+1];j++){
                int v=to[j];
                if(!color[v])continue;
                Tile a=queue[v].a[0];
                int delta=(r==1?side(a)+1:r)-life(a);
                if(delta<1 || delta>7)exit(3);
                reach[((y+delta)%8)*count+v]=1;
            }
        }
        printf("height %d %s\n",y,success?"possible":"excluded");
    }
    free(reach);
}
#endif
int main(int argc,char **argv){
    if(argc<2)return 2;
    possible[0]=1;
    for(int x=4;x<=MAXW;x++)possible[x]=possible[x-4] || (x>=BIG && possible[x-BIG]);
    for(int arg=1;arg<argc;arg++){
    closed=argv[arg][0]=='=';
    panel=argv[arg][0]=='+'?atoi(argv[arg]+1):0;
    width=panel?panel+28:atoi(argv[arg]+closed);
    if(width<1 || width>(closed||panel?MAXW:48) || width<=cut)return 2;
    twin=closed && cut==75 && width==150;
    if(panel && panel!=47 && panel!=65)return 2;
    if(panel && argc!=2 && (panel!=47 || argc!=3 || strcmp(argv[2],"=150")))return 2;
    reset=1;
    memset(table,0,sizeof table);
    memset(owner,0,sizeof(int)*count);
    memset(color,0,count);
    count=links=n=0;
    source=-1;
    generate(0,0,0,0);
    int initial=count;
    int tops=0;
    for(source=0;source<count && !stop;source++){
        memcpy(old,queue[source].a,sizeof old);
        Mask keep=0,need=0;
        reset=1;
        for(n=0;old[n];n++){
            start[n+1]=start[n]+side(old[n]);
            if(life(old[n])!=1)keep|=1ull<<n;
            else if(!(old[n]&USED))need|=1ull<<n;
            if(start[n]<panel && life(old[n])!=1)reset=0;
        }
        if(!keep && finish(need)){tops++;color[source]=1;if(closed)break;}
#ifdef REPORT_HEIGHTS
        is_top[source]=color[source];
#endif
        generate(0,0,keep,need);
        end[source+1]=links;
    }
    fprintf(stderr,"width %d initial %d states %d edges %d tops %d ",width,initial,count,links,tops);
    if(stop){fputs("cutoff\n",stderr);return 2;}
    if(twin && tops){recover(source);return 0;}
    if(closed){fprintf(stderr,"%s\n",tops?"YES":"NO");continue;}
    // Backward reachability from every possible termination at a flat top.
    int live=0, longest=0, roots=0,change;
    do{
        change=0;longest++;
        for(int q=count-1;q>=0;q--)if(!color[q])
            for(int j=end[q];j<end[q+1];j++)if(color[to[j]]){
                color[q]=change=1;break;
            }
    }while(change);
    for(int q=0;q<count;q++){
        if(color[q]){live++;roots+=q<initial;}
    }
    fprintf(stderr,"live %d roots %d passes %d\n",live,roots,longest);
#ifdef REPORT_HEIGHTS
    if(arg==argc-1)report_heights(initial);
#endif
    if(panel){
        unsigned char pat[4096]={0};
        for(int q=0;q<count;q++)if(color[q]){
            int v=1;
            for(int x=0,k=0;x<panel && v<2048;k++){
                int s=side(queue[q].a[k]);
                x+=s;
                v=2*v+(s==7);
            }
            if(!pat[v]){
                pat[v]=1;
                int x=0;
                for(int k=0;x<panel;k++){
                    int s=side(queue[q].a[k]);
                    fprintf(stderr,"%d ",x+=s);
                }
                fputc('\n',stderr);
            }
        }
    }
    if(arg+1<argc){
        cut=width;
        memset(allow,0,sizeof allow);
        for(int q=0;q<count;q++)if(color[q])allowed(queue[q].a,1);
    }
    }
    return 0;
}
