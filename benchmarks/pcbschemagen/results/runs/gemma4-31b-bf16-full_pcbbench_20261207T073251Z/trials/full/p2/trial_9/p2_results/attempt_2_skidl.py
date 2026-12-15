from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
# High voltage divider: 400V -> ~187mV
r_top = R_0805(value="1M")
r_bottom = R_0805(value="470")

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Decoupling capacitors (100nF required for every VDD/GND pair)
c_dec1 = C_0805(value="100nF")
c_dec2 = C_0805(value="100nF")

# Connections: Primary Side
vin += r_top[1]
r_top[2] += u1[2]      # INP
u1[2] += r_bottom[1]
r_bottom[2] += gnd1     # GND1 (Primary Ground)
u1[3] += gnd1          # INN connected to primary ground

# Primary Power and Decoupling
u1[1] += vdd1          # VDD1
u1[4] += gnd1          # GND1
c_dec1[1] += vdd1
c_dec1[2] += gnd1

# Connections: Secondary Side
u1[8] += vdd2          # VDD2
u1[5] += gnd_sec       # GND2
u1[7] += outp          # OUTP
u1[6] += outn          # OUTN

# Secondary Power Decoupling
c_dec2[1] += vdd2
c_dec2[2] += gnd_sec

ERC()
