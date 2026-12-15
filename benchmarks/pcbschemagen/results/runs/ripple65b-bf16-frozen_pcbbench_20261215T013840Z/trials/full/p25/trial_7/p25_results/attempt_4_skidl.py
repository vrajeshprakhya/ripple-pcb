from skidl import *

# ---- Nets ----
vin  = Net("VIN")
vdd  = Net("VDD")
gnd  = Net("GND")
vref = Net("VREF")
vout = Net("VOUT")

node_a = Net("NODE_A")
node_b = Net("NODE_B")

# ---- Internal VREF bias divider (VDD/2) ----
r_vref1 = Part("test", "R", value="100k", footprint="test:R_0805")
r_vref2 = Part("test", "R", value="100k", footprint="test:R_0805")
c_vref  = Part("test", "C", value="1uF", footprint="test:C_0805")

vdd    += r_vref1[1]
r_vref1[2] += vref
vref   += r_vref2[1]
r_vref2[2] += gnd
vref   += c_vref[1]
c_vref[2]  += gnd

# ---- Op amp (Sallen-Key active stage) ----
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout      # OUT
u1[2] += gnd       # V-
u1[3] += node_b    # +IN
u1[4] += vref      # -IN  (biased at VDD/2 for single supply)
u1[5] += vdd       # V+

# ---- Op amp decoupling (100nF) ----
c_dec = Part("test", "C", value="100nF", footprint="test:C_0805")
vdd  += c_dec[1]
c_dec[2] += gnd

# ---- Sallen-Key RC network ----
r1 = Part("test", "R", value="1k", footprint="test:R_0805")
r2 = Part("test", "R", value="1k", footprint="test:R_0805")
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")

# VIN -> R1 -> node_A
vin += r1[1]
r1[2] += node_a

# node_A -> R2 -> node_B (+IN)
node_a += r2[1]
r2[2] += node_b

# node_A -> C1 -> GND
node_a += c1[1]
c1[2]  += gnd

# node_B -> C2 -> GND
node_b += c2[1]
c2[2]  += gnd

ERC()
