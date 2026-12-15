from skidl import *

# Define Nets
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

# Components
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Resistor Divider for 400V -> ~400mV
r_top = R_0805(value="1M")
r_bottom = R_0805(value="1k")

# Decoupling Capacitors (One for each VDD pin as per requirements)
c_dec1 = C_0805(value="100nF")
c_dec2 = C_0805(value="100nF")

# --- Primary Side Connections ---
# Power and Decoupling
u1[1] += vdd1
u1[4] += gnd_pri
c_dec1[1] += vdd1
c_dec1[2] += gnd_pri

# Signal Path
vin += r_top[1]
r_top[2] += u1[2]      # VIN_DIV -> INP
u1[2] += r_bottom[1]   # INP -> Divider bottom
r_bottom[2] += u1[3]   # Divider bottom -> INN
u1[3] += gnd_pri       # INN -> GND_PRI

# --- Secondary Side Connections ---
# Power and Decoupling
u1[8] += vdd2
u1[5] += gnd_sec
c_dec2[1] += vdd2
c_dec2[2] += gnd_sec

# Output Path
u1[7] += outp          # OUTP
u1[6] += outn          # OUTN

ERC()
