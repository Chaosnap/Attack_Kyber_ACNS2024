import trsfile
from trsfile.parametermap import TraceSetParameterMap
import matplotlib.pyplot as plt
import sys

parameters = TraceSetParameterMap()
zoomS=0
zoomE=200000
fig = plt.figure()
start = 0
number = 1
displayLabels = 10

with trsfile.open(sys.argv[1], 'r') as traces:
    print(traces.get_headers())
    # Show all headers
    for header, value in traces.get_headers().items():
        print(header, '=', value)
    print()
    
    # Iterate over the first 25 traces
    for i, trace in enumerate(traces[start:]):
        print('Trace {0:d} contains {1:d} samples'.format((i+start), len(trace)))
        coefficients_str = trace.parameters['COEFFICIENTS'].value.split()[:-28]  # remove last 28 coefficients - data is transfered in chunks of 30 coefficients
        coefficients_str = [coefficients_str[i] + coefficients_str[i + 1] for i in range(0, len(coefficients_str), 2)]  # merge pairs of strings - 2 per coefficient
        coefficients = [int(x, 16) for x in coefficients_str]  # convert to int
        # store coefficients in text file
        with open("coefficients.txt", "a") as f:
            f.write(str(coefficients)+"\n")


plt.xlabel("Time")
plt.ylabel("Values")
plt.title("Traces ("+str(start)+"-"+str(number)+")")
plt.legend()
plt.show()
