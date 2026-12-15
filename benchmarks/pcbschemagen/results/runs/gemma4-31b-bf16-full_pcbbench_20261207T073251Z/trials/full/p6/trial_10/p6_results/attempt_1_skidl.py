from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC instantiation
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# IC Connections
u1[3] += vin        # VIN
u1[1] += gnd        # GND
u1[5] += NC         # EN (floating defaults to enabled)
u1[4] += Net("FB")  # FB

# Bootstrap circuit: Cap between SW and BOOT
c_boot = C_0805(value="100nF")
u1[2] += c_boot[1]  # SW
c_boot[2] += u1[6]  # BOOT

# Input Decoupling (Required 100nF + Bulk)
c_in_dec = C_0805(value="100nF")
c_in_bulk = C_0805(value="10uF")
c_in_dec[1] += vin
c_in_dec[2] += gnd
c_in_bulk[1] += vin
c_in_bulk[2] += gnd

# Output Filter
l1 = L_0805(value="4.7uH")
u1[2] += l1[1]       # SW to Inductor
l1[2] += vout        # Inductor to VOUT

c_out = C_0805(value="100uF")
c_out[1] += vout
c_out[2] += gnd

# Feedback Divider for 3.3V
# Vout = 0.8 * (1 + Rtop/Rbottom)
# 3.3 / 0.8 = 4.125 -> Rtop/Rbottom = 3.125
# Rtop = 47k, Rbottom = 15k (Approx 3.13 ratio)
r_top = R_0805(value="47k")
r_bottom = R_0805(value="15k")

vout += r_top[1]
r_top[2] += u1[4]    # FB
u1[4] += r_bottom[1]
r_bottom[2] += gnd

ERC()
