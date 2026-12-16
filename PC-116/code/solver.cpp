// Propagate the left positive Hankel column forward in optical time.
// The Python caller inverts this SU(1,1) transfer after the right projection.
#include <cmath>
#include <complex>
#include <vector>
using Z=std::complex<double>;
struct Mesh { double q,u; };
struct AB {
    Z a,b;
    AB operator+(AB r) const {return {a+r.a,b+r.b};}
    AB operator*(double f) const {return {a*f,b*f};}
};
inline AB rhs(AB y,Mesh m,double invlam,Z phase){
    Z p(0,-m.u*invlam);
    Z r=(m.q-p)*phase;
    return {p*y.a+std::conj(r)*y.b,r*y.a-p*y.b};
}
extern "C" void solve(int nf,int steps,const double* qs,const double* us,
                      const double* lam,const double* inputs,double* outputs){
    std::vector<Mesh> grid(2*steps+1);
    for(int j=0;j<=2*steps;j++)grid[j]={qs[j],us[j]};
    double h=1./steps;
    #pragma omp parallel for schedule(static)
    for(int k=0;k<nf;k++){
        double l=lam[k], invlam=1./l;
        const double *v=inputs+4*k;
        AB y={{v[0],v[1]},{v[2],v[3]}};
        Z rot=std::polar(1.,l*h), phase=std::polar(1.,2*l);
        for(int i=0;i<steps;i++){
            AB a=rhs(y,grid[2*i],invlam,phase);
            phase*=rot;
            AB b=rhs(y+a*(h*.5),grid[2*i+1],invlam,phase);
            AB c=rhs(y+b*(h*.5),grid[2*i+1],invlam,phase);
            phase*=rot;
            AB d=rhs(y+c*h,grid[2*i+2],invlam,phase);
            y=y+(a+(b+c)*2.+d)*(h/6.);
        }
        double *o=outputs+4*k;
        o[0]=y.a.real();o[1]=y.a.imag();o[2]=y.b.real();o[3]=y.b.imag();
    }
}
