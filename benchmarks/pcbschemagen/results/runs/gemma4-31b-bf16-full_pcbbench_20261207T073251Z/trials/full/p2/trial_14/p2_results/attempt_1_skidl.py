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
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Voltage Divider for 400V -> ~200mV
# R1 = 2M (High side), R2 = 1k (Low side)
r1 = R_0805(value="2M")
r2 = R_0805(value="1k")

# Decoupling for VDD2
c_dec = C_0805(value="100nF")

# Primary Side Connections
vin += r1[1]
r1[2] += u1[2]  # INP
u1[2] += r2[1]
r2[2] += gnd_pri
u1[3] += gnd_pri # INN connected to primary ground
u1[4] += gnd_pri # GND1

# Secondary Side Connections
u1[8] += vdd2    # VDD2
u1[5] += gnd_sec # GND2
u1[7] += outp    # OUTP
u1[6] += outn    # OUTN

# Decoupling Capacitor
c_dec[1] += vdd2
c_dec[2] += gnd_sec

# Note: VDD1 (Pin 1) is provided externally as per requirements.
# Since it must be connected for ERC but not modeled as a net here, 
# we leave it for the external supply.

ERC()
