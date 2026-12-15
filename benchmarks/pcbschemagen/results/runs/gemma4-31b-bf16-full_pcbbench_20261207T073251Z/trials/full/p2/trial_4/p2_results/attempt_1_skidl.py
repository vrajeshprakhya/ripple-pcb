from skidl import *

# Define Nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd2 = Net("VDD2")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Note: VDD1 and GND1 are assumed provided externally per requirements, 
# but we define them for the IC connectivity.
vdd1 = Net("VDD1")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Resistor Divider for 400V -> ~188mV
# R_top = 1M, R_bottom = 470R
r_top = R_0805(value="1M")
r_bottom = R_0805(value="470")

# Decoupling capacitors
c_dec_pri = C_0805(value="100nF")
c_dec_sec = C_0805(value="100nF")

# Primary Side Connections
vin += r_top[1]
r_top[2] += u1[2]      # INP
r_top[2] += r_bottom[1]
r_bottom[2] += gnd_pri
u1[3] += gnd_pri       # INN
u1[4] += gnd_pri       # GND1
u1[1] += vdd1          # VDD1

# Primary Decoupling
c_dec_pri[1] += vdd1
c_dec_pri[2] += gnd_pri

# Secondary Side Connections
u1[8] += vdd2          # VDD2
u1[5] += gnd_sec       # GND2
u1[7] += outp          # OUTP
u1[6] += outn          # OUTN

# Secondary Decoupling
c_dec_sec[1] += vdd2
c_dec_sec[2] += gnd_sec

ERC()
