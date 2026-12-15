from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")
boot  = Net("BOOT")

# IC: TPS54302
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd       # GND
u1[2] += sw        # SW
u1[3] += vin       # VIN
u1[4] += fb        # FB
u1[5] += NC        # EN (floating = enabled)
u1[6] += boot      # BOOT

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Inductor: SW -> VOUT
l1 = L_0805(value="10uH")
sw    += l1[1]
l1[2] += vout

# Output capacitors: VOUT -> GND
c_out1 = C_0805(value="10uF")
c_out1[1] += vout
c_out1[2] += gnd

c_out2 = C_0805(value="100nF")
c_out2[1] += vout
c_out2[2] += gnd

# Input capacitors: VIN -> GND
c_in1 = C_0805(value="10uF")
c_in1[1] += vin
c_in1[2] += gnd

c_in2 = C_0805(value="100nF")
c_in2[1] += vin
c_in2[2] += gnd

# IC decoupling: VIN -> GND
c_decoupling = C_0805(value="100nF")
c_decoupling[1] += vin
c_decoupling[2] += gnd

# Bootstrap capacitor: BOOT -> SW
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += sw

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
# VREF = 0.8V, VOUT = 3.3V => R1 = 7.5k, R2 = 2.4k
r1 = R_0805(value="7.5k")
r2 = R_0805(value="2.4k")
vout += r1[1]
r1[2] += fb
fb   += r2[1]
r2[2] += gnd

ERC()
