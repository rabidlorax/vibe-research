// Reviewer's independent check of Claim 4, extended from tournaments to all semicomplete digraphs
// (each pair has an arc one way, the other way, or both), which is what the written proof covers.
#include <bits/stdc++.h>
using namespace std;
static inline bool strong(int N,const unsigned*adj,unsigned act){ unsigned r[8]; for(int i=0;i<N;i++) r[i]=(adj[i]&act)|(1u<<i);
  for(int k=0;k<N;k++){ if(!(act>>k&1))continue; for(int i=0;i<N;i++) if((act>>i&1)&&(r[i]>>k&1)) r[i]|=r[k]; }
  for(int i=0;i<N;i++) if((act>>i&1)&&((r[i]&act)!=act)) return false; return true; }
int main(){ for(int k=3;k<=6;k++){ int E=k*(k-1)/2; long long tot=1; for(int e=0;e<E;e++) tot*=3;
    long long nstrong=0,brunnian=0,tstrong=0,tbrun=0,purelock[7]={0}; int maxkappa=0; unsigned full=(1u<<k)-1;
    for(long long code=0;code<tot;code++){ unsigned adj[8]={0}; long long c=code; bool tour=true;
      for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){ int t=c%3; c/=3; if(t==0)adj[i]|=1u<<j; else if(t==1)adj[j]|=1u<<i; else {adj[i]|=1u<<j;adj[j]|=1u<<i;tour=false;} }
      if(!strong(k,adj,full))continue; nstrong++; if(tour)tstrong++;
      bool allsplit=true; for(int v=0;v<k;v++) if(strong(k,adj,full^(1u<<v))){allsplit=false;break;}
      if(allsplit){brunnian++; if(tour)tbrun++;}
      if(tour){ // pure (k,t) threshold: every removal of <t layers stays strong, every removal of exactly t layers is not strong
        int kap=0; for(int t=1;t<=k-2;t++){ bool allstrong_lt=true, allsplit_t=true;
          for(unsigned S=0;S<(1u<<k);S++){ int pc=__builtin_popcount(S); if(pc<t&&!strong(k,adj,full^S))allstrong_lt=false; if(pc==t&&strong(k,adj,full^S))allsplit_t=false; }
          if(allstrong_lt&&allsplit_t)purelock[t]++; if(allstrong_lt)kap=t; } maxkappa=max(maxkappa,kap); } }
    printf("k=%d: semicomplete digraphs=%lld strong=%lld critically-cohesive(Brunnian)=%lld | tournaments strong=%lld Brunnian=%lld max_kappa=%d pure(k,t) counts:",k,tot,nstrong,brunnian,tstrong,tbrun,maxkappa);
    for(int t=1;t<=k-2;t++) printf(" t=%d:%lld",t,purelock[t]); printf("\n"); fflush(stdout);} }
