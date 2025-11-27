import argparse
from sys import argv

def calc(years=20, periods=2, cagr=0.1, capgains=0.15, start=100000.0):
    print(f"{years} years, {periods} sales (including at end), {cagr} CAGR, {capgains} Capital Gains tax, {start} invested.")
    
    current = 1.0
    basis = 1.0
    growth_per_period = (1.0+cagr)**(years/periods)
    for period in range(periods):
        newval = current * growth_per_period
        newtax = (newval - basis) * capgains
        newbasis = newval - newtax
        #print(f"Period {period}: {newval:.2f} presale value. {newtax:.2f} tax on sale. {newbasis:.2f} realized. {years * (period / periods):.1f} years passed")
        basis = newbasis
        current = newbasis

    print(f"End result: ROI of {current} for return of {current * start} on {start} dollars. Nominal CAGR {((cagr)*100):.2f} Effective CAGR {(current**(1/years)-1)*100.0:.2f}%")
    print("===========")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--cagr", default=0.1, type=float)
    parser.add_argument("--years", default=20, type=float)
    parser.add_argument('--capgains', default=0.15, type=float)
    args = parser.parse_args(argv[1:])
 
    for periods in [1,2,5,10,15,18,19,20,100]:
        calc(periods=periods, cagr = args.cagr, years = args.years, capgains=args.capgains)

   
