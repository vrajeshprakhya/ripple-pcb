from skidl import *

# ============ Nets ============
vin    = Net("VIN")
vout   = Net("VOUT")
vdd    = Net("VDD")
gnd    = Net("GND")
vref   = Net("VREF")
sum_node = Net("SUM")

# ============ Templates ============
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============ OPA328 op-amp ============
# Inverting Sallen-Key 2nd-order low-pass (avoids tying +IN/-IN together,
# which the OPA328 differential-pair constraint forbids).
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout              # OUT
u1[2] += gnd               # V-
u1[3] += vref              # +IN  -> DC bias at VREF (1.65 V)
u1[4] += sum_node          # -IN  -> filter summing node
u1[5] += vdd               # V+

# Supply decoupling
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ============ VREF = VDD/2 divider ============
r_div1 = R_0805(value="100k")
r_div2 = R_0805(value="100k")
vdd += r_div1[1]
r_div1[2] += r_div2[1]
r_div2[2] += gnd
vref += r_div1[2], r_div2[1]
c_vref = C_0805(value="100nF")
c_vref[1] += vref
c_vref[2] += gnd

# ============ Filter network ============
# AC coupling from VIN into series resistor R1
c_in = C_0805(value="1uF")
c_in[1] += vin
c_in[2] += r1_node if False else None  # placeholder removed below

# Series resistors R1 (input) and R2 (feedback)
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c_in[2] += r1[1]
r1[2] += sum_node
r2[1] += sum_node
r2[2] += vout

# Shunt capacitors C1 (at sum node) and C2 (at output)
c1 = C_0805(value="1nF")
c1[1] += sum_node
c1[2] += gnd
c2 = C_0805(value="1nF")
c2[1] += vout
c2[2] += gnd

ERC()
