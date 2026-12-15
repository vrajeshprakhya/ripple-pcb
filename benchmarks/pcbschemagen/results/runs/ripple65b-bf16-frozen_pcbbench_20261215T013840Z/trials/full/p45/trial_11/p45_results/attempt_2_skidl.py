from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
sw = Net("SW")
fb = Net("FB")
boot = Net("BOOT")

# ICs
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd
u1[2] += sw
u1[3] += vin12
u1[4] += fb
u1[5] += NC          # EN floating (defaults to enabled)
u1[6] += boot

u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd
u2[2] += v3p3_ana
u2[3] += vin12
u2[4] += v3p3_ana

# Passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="16k")
r2 = R_0805(value="5.1k")

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")   # TPS54302 VIN decoupling
c2 = C_0805(value="100nF")   # TLV1117-33 INPUT decoupling
c3 = C_0805(value="10uF")    # Buck output bulk
c4 = C_0805(value="100nF")   # Buck output decoupling
c5 = C_0805(value="10uF")    # LDO output bulk
c6 = C_0805(value="100nF")   # LDO output decoupling
c7 = C_0805(value="100nF")   # Bootstrap

L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
l1 = L_0805(value="10uH")

D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
d1 = D_SOD123()

# Connections
# Feedback divider for TPS54302: Vout = 0.8 * (1 + R1/R2)
v3p3_dig += r1[1]
r1[2] += fb
r2[1] += fb
r2[2] += gnd

# Inductor from SW to digital output
l1[1] += sw
l1[2] += v3p3_dig

# Catch diode: cathode to SW, anode to GND
d1[1] += sw
d1[2] += gnd

# Bootstrap capacitor
c7[1] += boot
c7[2] += sw

# Decoupling and output capacitors
c1[1] += vin12
c1[2] += gnd

c2[1] += vin12
c2[2] += gnd

c3[1] += v3p3_dig
c3[2] += gnd

c4[1] += v3p3_dig
c4[2] += gnd

c5[1] += v3p3_ana
c5[2] += gnd

c6[1] += v3p3_ana
c6[2] += gnd

ERC()
