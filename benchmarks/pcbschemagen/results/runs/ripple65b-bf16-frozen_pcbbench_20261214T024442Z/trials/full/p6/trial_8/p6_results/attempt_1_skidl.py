from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC: TPS54302 buck regulator
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# Passives
r1 = R_0805(value="24k")      # top feedback resistor
r2 = R_0805(value="10k")      # bottom feedback resistor
l1 = L_0805(value="10uH")     # switching inductor
c_in = C_0805(value="100nF")  # input decoupling
c_out = C_0805(value="10uF")  # output capacitor
c_boot = C_0805(value="100nF")# bootstrap capacitor
c_dec = C_0805(value="100nF") # IC decoupling

# TPS54302 pin connections
u1[1] += gnd          # GND
u1[2] += l1[1]        # SW to inductor
u1[3] += vin          # VIN
u1[4] += r1[2]        # FB to top of divider
u1[4] += r2[1]        # FB to bottom of divider
u1[5] += NC           # EN floating -> NC (defaults enabled)
u1[6] += c_boot[1]    # BOOT to bootstrap cap

# Inductor to output
l1[2] += vout

# Feedback divider
r1[1] += vout
r2[2] += gnd

# Bootstrap capacitor other side to SW
c_boot[2] += u1[2]

# Input capacitor
c_in[1] += vin
c_in[2] += gnd

# Output capacitor
c_out[1] += vout
c_out[2] += gnd

# IC decoupling (VIN to GND)
c_dec[1] += u1[3]
c_dec[2] += u1[1]

ERC()
