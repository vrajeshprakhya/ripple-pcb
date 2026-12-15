from skidl import *

# Define nets
vin = Net("VIN")
outp = Net("OUTP")
outn = Net("OUTN")
vdd1 = Net("VDD1")
vdd2 = Net("VDD2")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor Divider for 400V -> ~188mV
r_top = R_0805(value="1M")
r_bottom = R_0805(value="470")

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Primary Side Signal Path
vin += r_top[1]
r_top[2] += u1[2]      # INP
u1[3] += gnd_pri       # INN
r_bottom[1] += u1[2]    # INP
r_bottom[2] += gnd_pri

# Primary Side Power (Required for ERC and Decoupling Rule)
u1[1] += vdd1          # VDD1
u1[4] += gnd_pri       # GND1
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd1
c_dec1[2] += gnd_pri

# Secondary Side Power
u1[8] += vdd2          # VDD2
u1[5] += gnd_sec       # GND2
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd2
c_dec2[2] += gnd_sec

# Secondary Side Outputs
u1[7] += outp          # OUTP
u1[6] += outn          # OUTN

ERC()
