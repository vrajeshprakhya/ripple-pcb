from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw_node = Net("SW")
fb_node = Net("FB")
boot_node = Net("BOOT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC instantiation
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# IC Connections
u1[1] += gnd        # GND
u1[2] += sw_node    # SW
u1[3] += vin        # VIN
u1[4] += fb_node    # FB
u1[5] += NC         # EN (floating defaults to enabled)
u1[6] += boot_node  # BOOT

# Decoupling capacitor for IC (100nF between VDD/VIN and GND)
c_dec = C_0805(value="100nF")
c_dec[1] += vin
c_dec[2] += gnd

# Input filter capacitor
c_in = C_0805(value="10uF")
c_in[1] += vin
c_in[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += boot_node
c_boot[2] += sw_node

# Power Inductor
l1 = L_0805(value="4.7uH")
l1[1] += sw_node
l1[2] += vout

# Output filter capacitor
c_out = C_0805(value="100uF")
c_out[1] += vout
c_out[2] += gnd

# Feedback network for 3.3V
# Vout = Vref * (1 + R1/R2). Vref = 0.75V.
# 3.3 = 0.75 * (1 + 33k/10k) => 3.3 = 0.75 * 4.3 = 3.225V (Close enough for E24)
rfb1 = R_0805(value="33k")
rfb2 = R_0805(value="10k")

vout += rfb1[1]
rfb1[2] += fb_node
fb_node += rfb2[1]
rfb2[2] += gnd

ERC()
