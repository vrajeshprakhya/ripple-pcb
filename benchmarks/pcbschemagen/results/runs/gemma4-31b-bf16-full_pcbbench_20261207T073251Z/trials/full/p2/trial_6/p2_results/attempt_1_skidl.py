from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd2 = Net("VDD2")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor Divider for 400V -> ~200mV
# Ratio approx 2000:1
r_high = R_0805(value="1M")
r_low = R_0805(value="470")

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Primary Side Connections
vin += r_high[1]
r_high[2] += u1[2]  # INP
u1[2] += r_low[1]
r_low[2] += gnd_pri
u1[3] += gnd_pri     # INN

# Primary Power (Assuming external as per prompt, but pins must be handled)
# VDD1 (Pin 1) and GND1 (Pin 4) are provided externally. 
# We leave them unconnected or assign to implicit nets if required, 
# but here we follow the prompt's "do not model" for the supply rails themselves.

# Secondary Side Connections
u1[7] += outp       # OUTP
u1[6] += outn       # OUTN
u1[8] += vdd2       # VDD2
u1[5] += gnd_sec    # GND2

# Decoupling for VDD2
c_dec = C_0805(value="100nF")
c_dec[1] += vdd2
c_dec[2] += gnd_sec

# Mark unused pins as NC (if any existed and were not used)
# AMC1350 pins 1-8 are all utilized or handled by external supply assumption.

ERC()
