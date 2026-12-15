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
# High voltage divider to bring 400V down to ~187mV
# R_top = 1M, R_bottom = 470R
r_top = R_0805(value="1M")
r_bottom = R_0805(value="470")

# Isolated Amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# Decoupling for VDD2
c_dec = C_0805(value="100nF")

# Connections: Primary Side
vin += r_top[1]
r_top[2] += u1[2]      # INP
u1[2] += r_bottom[1]
r_bottom[2] += gnd_pri  # GND_PRI
u1[3] += gnd_pri        # INN connected to primary ground

# Connections: Secondary Side
u1[8] += vdd2          # VDD2
u1[5] += gnd_sec       # GND2
u1[7] += outp          # OUTP
u1[6] += outn          # OUTN

# Decoupling capacitor
c_dec[1] += vdd2
c_dec[2] += gnd_sec

# Power pins for Primary side (assumed external, but must be defined for ERC if required)
# As per prompt, we do not need to model VDD1/GND1 supply rails, 
# but we should ensure they are not floating if the part requires it.
# Since the prompt says "assume they are provided externally", we leave them.
# However, to avoid ERC errors on "must_be_connected" pins:
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
u1[1] += vdd1
u1[4] += gnd1

ERC()
