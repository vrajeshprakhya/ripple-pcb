from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1") # Primary supply net
vdd2 = Net("VDD2") # Secondary supply net
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Voltage Divider for 400V -> ~200mV
r1 = R_0805(value="2M")
r2 = R_0805(value="1k")

# Decoupling capacitors
c_dec1 = C_0805(value="100nF")
c_dec2 = C_0805(value="100nF")

# Primary Side Connections
u1[1] += vdd1       # VDD1 (Primary supply)
u1[4] += gnd_pri    # GND1 (Primary ground)
u1[3] += gnd_pri    # INN tied to GND_PRI

vin += r1[1]        # VIN to divider top
r1[2] += u1[2]      # Divider midpoint to INP
u1[2] += r2[1]      # Divider midpoint to R2
r2[2] += gnd_pri    # Divider bottom to GND_PRI

# Primary Decoupling
c_dec1[1] += vdd1
c_dec1[2] += gnd_pri

# Secondary Side Connections
u1[8] += vdd2       # VDD2 (Secondary supply)
u1[5] += gnd_sec    # GND2 (Secondary ground)
u1[7] += outp       # OUTP
u1[6] += outn       # OUTN

# Secondary Decoupling
c_dec2[1] += vdd2
c_dec2[2] += gnd_sec

ERC()
