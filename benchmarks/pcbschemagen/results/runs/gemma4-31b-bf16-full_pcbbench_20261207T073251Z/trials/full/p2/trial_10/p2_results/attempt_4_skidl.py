from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd2 = Net("VDD2")
gnd_sec = Net("GND_SEC")

# Primary side power nets
vdd1 = Net("VDD1")
gnd_pri = Net("GND_PRI")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
# Resistor divider to scale 400V down to ~188mV
r_high = R_0805(value="100k")
r_low = R_0805(value="47")

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Decoupling capacitors (100nF required for each VDD pin)
c_dec1 = C_0805(value="100nF") # Primary side decoupling
c_dec2 = C_0805(value="100nF") # Secondary side decoupling

# Connections: Primary Side
u1[1] += vdd1       # VDD1: Primary-side supply
u1[4] += gnd_pri    # GND1: Primary-side ground

# Primary decoupling
c_dec1[1] += vdd1
c_dec1[2] += gnd_pri

# Input signal path
vin += r_high[1]
r_high[2] += u1[2]  # INP (Input +)
u1[2] += r_low[1]
r_low[2] += gnd_pri
u1[3] += gnd_pri    # INN (Input -)

# Connections: Secondary Side
u1[8] += vdd2       # VDD2: Secondary-side supply
u1[5] += gnd_sec    # GND2: Secondary-side ground
u1[7] += outp       # OUTP (Output +)
u1[6] += outn       # OUTN (Output -)

# Secondary decoupling
c_dec2[1] += vdd2
c_dec2[2] += gnd_sec

ERC()
