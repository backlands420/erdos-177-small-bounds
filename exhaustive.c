/* Exhaustive search without SAT: decides if there is a +-1 sequence x[0..N-1] in which every block of
   consecutive terms of every progression with difference d (d=1..m) has |sum| <= h[d].
   Usage: dfs h1 h2 ... hm N. */
int printf(const char*,...); int putchar(int); int puts(const char*); int atoi(const char*);
#define L 400
static int m,h[40],lim,best; static signed char x[L],bx[L];
static int S[40][40],lo[40][40],hi[40][40]; static unsigned long long nodes;
/* value forced at position p by the classes whose next term is p: 0 free, +-1, 2 conflict */
static int forced(int p){int f=0;
  for(int d=1;d<=m;d++){int r=p%d; if(hi[d][r]-lo[d][r]<h[d])continue;
    int g=0; if(S[d][r]==hi[d][r])g=-1; else if(S[d][r]==lo[d][r])g=1;
    if(g){ if(f==-g)return 2; f=g; } }
  return f;}
static int go(int n){
  nodes++;
  if(n>best){best=n;for(int i=0;i<n;i++)bx[i]=x[i]; if(n>=lim)return 1;}
  /* look ahead: only classes whose next term is exactly p count, i.e. p-d<n */
  int f=forced(n); if(f==2)return 0;
  for(int p=n+1;p<n+m&&p<lim;p++){int g=0;
    for(int d=p-n+1;d<=m;d++){int r=p%d; if(hi[d][r]-lo[d][r]<h[d])continue;
      int k=S[d][r]==hi[d][r]?-1:S[d][r]==lo[d][r]?1:0; if(k){if(g==-k)return 0; g=k;}}}
  for(int v=1;v>=-1;v-=2){ if(f==-v)continue; if(n==0&&v==-1)continue; /* global sign */
    int so[40],lo0[40],hi0[40],ok=1; x[n]=v;
    for(int d=1;d<=m;d++){int r=n%d; so[d]=S[d][r];lo0[d]=lo[d][r];hi0[d]=hi[d][r];
      S[d][r]+=v; if(S[d][r]<lo[d][r])lo[d][r]=S[d][r]; if(S[d][r]>hi[d][r])hi[d][r]=S[d][r];
      if(hi[d][r]-lo[d][r]>h[d])ok=0;}
    if(ok&&go(n+1))return 1;
    for(int d=1;d<=m;d++){int r=n%d;S[d][r]=so[d];lo[d][r]=lo0[d];hi[d][r]=hi0[d];}
  }
  return 0;}
int main(int c,char**v){m=c-2;for(int i=1;i<=m;i++)h[i]=atoi(v[i]);lim=atoi(v[c-1]);
  int r=go(0);printf("h=(");for(int i=1;i<=m;i++)printf("%d%s",h[i],i<m?",":")");
  printf(" N=%d %s  nodes %llu\n",lim,r?"YES":"NO",nodes);
  if(r){for(int i=0;i<lim;i++)putchar(bx[i]>0?'+':'-');puts("");}
  return 0;}
