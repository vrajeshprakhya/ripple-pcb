from skidl import *

# ============ Nets ============
vin    = Net("VIN")
vout   = Net("VOUT")
vdd    = Net("VDD")
gnd    = Net("GND")
vref   = Net("VREF")

# ============ Templates ============
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============ OPA328 op-amp ============
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout              # OUT
u1[2] += gnd               # V-
u1[3] += vout              # +IN  (unity gain: tied to OUT)
u1[4] += vout              # -IN  (unity gain feedback)
u1[5] += vdd               # V+

# decoupling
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
# AC coupling from VIN
c_in = C_0805(value="1uF")
c_in[1] += vin
c_in[2] += vout            # +IN node (unity gain node)

# Series resistors
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c_in[2] += r1[1]
r1[2] += r2[1]
r2[2] += vout

# Shunt capacitors
c1 = C_0805(value="1nF")
c1[1] += r1[2]
c1[2] += gnd
c2 = C_0805(value="1nF")
c2[1] += r2[2]
c2[2] += gnd

# ============ DC bias network (VREF -> +IN node) ============
r_bias = R_0805(value="100k")
r_bias[1] += vref
r_bias[2] += vout
c_bias = C_0805(value="10uF")
c_bias[1] += vout
c_bias[2] += gnd

ERC()
