// Exact verification of the certificate inequality of Section 4 of the paper:
//   c q_H - a_H + lambda (q_H - 2/21) + sum_j <M_j,P_j(H)> < 0
// for every 3-edge-coloured complete graph H on six vertices (see Appendix A).
// All input Gram matrices are integer squares. No numerical library is used.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using namespace std;using Z=__int128_t;
string str(Z v){if(v==0)return "0";bool neg=v<0;if(neg)v=-v;string s;while(v){s.push_back('0'+v%10);v/=10;}if(neg)s.push_back('-');reverse(s.begin(),s.end());return s;}
vector<vector<int>> perms(int n){vector<vector<int>> a;vector<int> p(n);iota(p.begin(),p.end(),0);do{a.push_back(p);}while(next_permutation(p.begin(),p.end()));return a;}
int pw[16];
vector<int> reps4(){auto vp=perms(4),cp=perms(3);vector<unsigned char> seen(pw[6]);vector<int> reps;int edge[4][4],pos=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)edge[i][j]=edge[j][i]=pos++;for(int code=0;code<pw[6];code++){if(seen[code])continue;reps.push_back(code);int dig[6],z=code;for(int i=0;i<6;i++){dig[i]=z%3;z/=3;}for(auto&p:vp)for(auto&c:cp){int s=0,pos=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)s+=pw[pos++]*c[dig[edge[p[i]][p[j]]]];seen[s]=1;}}return reps;}
int main(){pw[0]=1;for(int i=1;i<=15;i++)pw[i]=3*pw[i-1];ifstream in("factors.txt");long long D,C,F,L,E;in>>D>>C>>F>>L>>E;assert(D==1000000000&&C==2761&&F==100000&&L==1595922583&&E==1000000000);vector<vector<vector<Z>>> Q;for(int b=0;b<17;b++){int d;in>>d;assert(d==(b==0?10:(b==1?135:81)));vector<vector<long long>> R(d,vector<long long>(d));for(auto&r:R)for(auto&x:r){in>>x;assert(x>=-100000000000LL&&x<=100000000000LL);}assert(in.good());vector<vector<Z>> q(d,vector<Z>(d));for(int i=0;i<d;i++)for(int j=0;j<d;j++)for(int h=0;h<d;h++)q[i][j]+=Z(R[i][h])*R[j][h];Q.push_back(q);}
auto vp=perms(6),cp=perms(3);int edge[6][6],pos=0;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)edge[i][j]=edge[j][i]=pos++;vector<vector<int>> pm;for(auto&p:vp){vector<int> m;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)m.push_back(edge[p[i]][p[j]]);pm.push_back(m);}auto types4=reps4();assert(types4.size()==15);map<int,int> type_index;for(int i=0;i<15;i++)type_index[types4[i]]=i;map<int,int> f2;for(int z=0;z<243;z++){int a=z%3,b=(z/3)%3,c=(z/9)%3,d=(z/27)%3,e=z/81;int w=b+3*a+9*d+27*c+81*e;if(z<=w){int id=f2.size();f2[z]=id;}}assert(f2.size()==135);map<int,int> f0;for(int i=0;i<3;i++)for(int j=i;j<3;j++)for(int k=j;k<3;k++){int id=f0.size();f0[i+3*j+9*k]=id;}assert(f0.size()==10);
vector<unsigned char> seen(pw[15]);Z maxN=-(Z(1)<<120);int argmax=-1,nreps=0;long long covered=0;Z den=Z(30240)*D*D;assert(den%(15*F)==0&&den%270000==0&&den%(105*E)==0);
for(int code=0;code<pw[15];code++){if(seen[code])continue;nreps++;int dig[15],t=code,a[6][6];for(int j=0;j<15;j++){dig[j]=t%3;t/=3;}pos=0;for(int i=0;i<6;i++){a[i][i]=-1;for(int j=i+1;j<6;j++)a[i][j]=a[j][i]=dig[pos++];}for(auto&m:pm)for(auto&c:cp){int z=0;for(int j=0;j<15;j++)z+=pw[j]*c[dig[m[j]]];if(!seen[z]){seen[z]=1;covered++;}}
int nq=0,ng=0,ns=0,ne=0;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)for(int k=j+1;k<6;k++)for(int l=k+1;l<6;l++){int v[4]={i,j,k,l};bool ok=true;for(int x:v){int mask=0;for(int y:v)if(x!=y)mask|=1<<a[x][y];if(mask!=7)ok=false;}if(!ok)continue;nq++;int extra[2],ni=0;for(int x=0;x<6;x++)if(x!=i&&x!=j&&x!=k&&x!=l)extra[ni++]=x;int cl[2]={-1,-1};for(int h=0;h<2;h++)for(int u=0;u<4;u++){bool match=true;for(int w=0;w<4;w++)if(w!=u&&a[extra[h]][v[w]]!=a[v[u]][v[w]])match=false;if(match){assert(cl[h]==-1);cl[h]=u;}}ne+=(cl[0]<0)+(cl[1]<0);if(cl[0]>=0&&cl[1]>=0){if(cl[0]==cl[1])ns++;else if(a[extra[0]][extra[1]]==a[v[cl[0]]][v[cl[1]]])ng++;}}
Z S=0;
// Type empty, size 3, denominator 120: common Gram denominator is 4320 D^2.
for(int mask=0;mask<64;mask++)if(__builtin_popcount((unsigned)mask)==3){int vv[2][3],nn[2]={0,0};for(int i=0;i<6;i++){int b=(mask>>i)&1;vv[b][nn[b]++]=i;}for(auto&c:cp){int f[2];for(int b=0;b<2;b++){int e[3]={c[a[vv[b][0]][vv[b][1]]],c[a[vv[b][0]][vv[b][2]]],c[a[vv[b][1]][vv[b][2]]]};sort(e,e+3);f[b]=f0.at(e[0]+3*e[1]+9*e[2]);}S+=36*Q[0][f[0]][f[1]];}}
// Type an ordered edge of colour 0, size 4, denominator 360.
for(int r=0;r<6;r++)for(int s=0;s<6;s++)if(r!=s){int vv[4],ni=0;for(int t=0;t<6;t++)if(t!=r&&t!=s)vv[ni++]=t;for(auto&c:cp)if(c[a[r][s]]==0)for(int mask=0;mask<16;mask++)if(__builtin_popcount((unsigned)mask)==2){int v[2][2],nn[2]={0,0};for(int t=0;t<4;t++){int b=(mask>>t)&1;v[b][nn[b]++]=vv[t];}int f[2];for(int b=0;b<2;b++){int x=v[b][0],y=v[b][1];int z=c[a[r][x]]+3*c[a[r][y]]+9*c[a[s][x]]+27*c[a[s][y]]+81*c[a[x][y]];int w=c[a[r][y]]+3*c[a[r][x]]+9*c[a[s][y]]+27*c[a[s][x]]+81*c[a[x][y]];f[b]=f2.at(min(z,w));}S+=12*Q[1][f[0]][f[1]];}}
// Fifteen labelled four-vertex types, size 5, denominator 720*6=4320.
for(auto&p:vp)for(auto&c:cp){int tc=0,pos=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)tc+=pw[pos++]*c[a[p[i]][p[j]]];auto it=type_index.find(tc);if(it==type_index.end())continue;int fi=0,fj=0;for(int i=0;i<4;i++){fi+=pw[i]*c[a[p[i]][p[4]]];fj+=pw[i]*c[a[p[i]][p[5]]];}S+=Q[2+it->second][fi][fj];}
int anum=18000*ng-52000*ns+243*ne;Z N=Z(C)*nq*(den/(15*F))-Z(anum)*(den/270000)+Z(L)*(7*nq-10)*(den/(105*E))+7*S;
if(N>maxN){maxN=N;argmax=code;}if(N>=0){cerr<<"FAILED graph "<<code<<" exact lhs "<<str(N)<<"/"<<str(den)<<"\n";return 1;}}
assert(nreps==4300&&covered==pw[15]);assert(maxN==-Z(22538213787151536LL));assert(argmax==28539);for(auto v:seen)assert(v);cout<<"PASS: all "<<covered<<" labelled 3-colour K6 graphs in "<<nreps<<" orbits.\n";cout<<"Exact maximum lhs = "<<str(maxN)<<"/"<<str(den)<<" at base-3 graph code "<<argmax<<".\n";cout<<"Hence the certificate inequality holds for every 3-colour K6 graph.\n";
}
