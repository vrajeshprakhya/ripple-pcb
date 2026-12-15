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

# Components
# Resistor divider to scale 400V down to ~188mV
# R_high = 100k, R_low = 47 ohm
r_high = R_0805(value="100k")
r_low = R_0805(value="47")

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Decoupling capacitor for VDD2
c_dec = C_0805(value="100nF")

# Connections: Primary Side
vin += r_high[1]
r_high[2] += u1[2]  # INP
u1[2] += r_low[1]
r_low[2] += gnd_pri
u1[3] += gnd_pri     # INN

# Primary side power (provided externally as per prompt, but pins must be handled)
# Pins 1 (VDD1) and 4 (GND1) are assumed connected to external isolated supply
# We leave them as is or mark them if they were internal, but the prompt says 
# "do not need to model or provide the isolated VDD1/GND1 supply rails".
# However, for ERC, we ensure they aren't floating if the model requires it.
# Since we can't create the nets for them, we leave them for the external source.

# Connections: Secondary Side
u1[8] += vdd2       # VDD2
u1[5] += gnd_sec    # GND2
u1[7] += outp       # OUTP
u1[6] += outn       # OUTN

# Decoupling VDD2 to GND2
c_dec[1] += vdd2
c_dec[2] += gnd_sec

ERC()
