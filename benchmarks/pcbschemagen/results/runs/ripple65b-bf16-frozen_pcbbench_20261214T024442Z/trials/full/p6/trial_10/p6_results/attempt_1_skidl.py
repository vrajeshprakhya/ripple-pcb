from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
fb = Net("FB")
boot = Net("BOOT")

# IC: TPS54302 buck regulator
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += vout         # SW (switch node = output)
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN (floating = enabled)
u1[6] += boot         # BOOT

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")
r1[1] += vout
r1[2] += fb
r2[1] += fb
r2[2] += gnd

# Inductor: VIN -> L1 -> VOUT (SW)
l1 = L_0805(value="10uH")
l1[1] += vin
l1[2] += vout

# Input capacitor: VIN -> C_IN -> GND
c_in = C_0805(value="10uF")
c_in[1] += vin
c_in[2] += gnd

# Output capacitor: VOUT -> C_OUT -> GND
c_out = C_0805(value="10uF")
c_out[1] += vout
c_out[2] += gnd

# IC decoupling: VIN -> C_DEC -> GND (100nF)
c_dec = C_0805(value="100nF")
c_dec[1] += vin
c_dec[2] += gnd

# Bootstrap capacitor: BOOT -> C_BOOT -> VOUT (SW)
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += vout

ERC()
