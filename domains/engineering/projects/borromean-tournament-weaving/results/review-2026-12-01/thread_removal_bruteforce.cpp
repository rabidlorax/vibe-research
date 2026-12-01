// Reviewer's independent brute force of Claim 8: no symmetry reduction, different connectivity test.
// Cohesive  <=>  no nonempty proper subset A of threads lifts off (Clapham), tested via
// strong connectivity computed by bitmask transitive closure (Warshall), not BFS.
#include <bits/stdc++.h>
using namespace std;
static inline bool strong(int N,const unsigned*adj,unsigned act){
  unsigned r[10]; for(int i=0;i<N;i++) r[i]=(adj[i]&act)|(1u<<i);
  for(int k=0;k<N;k++){ if(!(act>>k&1))continue; for(int i=0;i<N;i++) if((act>>i&1)&&(r[i]>>k&1)) r[i]|=r[k]; }
  for(int i=0;i<N;i++) if((act>>i&1)&&((r[i]&act)!=act)) return false; return true; }
int main(){
  for(int m=2;m<=5;m++)for(int n=m;n<=5;n++){ int N=m+n,bits=m*n; unsigned full=(1u<<N)-1; long long crit=0,nonperm=0,cohesive=0;
    for(unsigned long long mask=0;mask<(1ULL<<bits);mask++){ unsigned adj[10]={0};
      for(int i=0;i<m;i++)for(int j=0;j<n;j++){ if(mask>>(i*n+j)&1) adj[i]|=1u<<(m+j); else adj[m+j]|=1u<<i; }
      if(!strong(N,adj,full))continue; cohesive++; bool c=true;
      for(int v=0;v<N&&c;v++) if(strong(N,adj,full^(1u<<v))) c=false;
      if(!c)continue; crit++;
      bool p1=(m==n),p2=(m==n);
      if(m==n){ for(int i=0;i<m;i++){int rs=0,cs=0; for(int j=0;j<n;j++){rs+=mask>>(i*n+j)&1; cs+=mask>>(j*n+i)&1;} if(rs!=1||cs!=1)p1=false; if(rs!=n-1||cs!=n-1)p2=false;} }
      if(!(p1||p2)) nonperm++; }
    printf("%dx%d: cohesive=%lld critically_cohesive=%lld non_permutation=%lld\n",m,n,cohesive,crit,nonperm); fflush(stdout); } }
