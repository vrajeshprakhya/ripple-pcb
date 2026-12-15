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

# Resistor Divider for 400V -> ~400mV
# R_top = 1M, R_bottom = 1k
r_top = R_0805(value="1M")
r_bottom = R_0805(value="1k")

# Decoupling for VDD2
c_dec = C_0805(value="100nF")

# Primary Side Connections
vin += r_top[1]
r_top[2] += u1[2]      # VIN_DIV -> INP
u1[2] += r_bottom[1]   # INP -> Divider bottom
r_bottom[2] += u1[3]   # Divider bottom -> INN
u1[3] += gnd_pri       # INN -> GND_PRI
u1[4] += gnd_pri       # GND1 -> GND_PRI

# Secondary Side Connections
u1[8] += vdd2          # VDD2
u1[5] += gnd_sec       # GND2 -> GND_SEC
u1[7] += outp          # OUTP
u1[6] += outn          # OUTN

# Decoupling Capacitor
c_dec[1] += vdd2
c_dec[2] += gnd_sec

# Primary VDD1 is provided externally, but we mark the pin if needed.
# Since we are not modeling the VDD1 rail net, we leave it as is or connect to a dummy net.
vdd1 = Net("VDD1")
u1[1] += vdd1

ERC()
