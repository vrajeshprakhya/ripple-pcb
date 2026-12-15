from skidl import *

# Define nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd = Net("VDD")
gnd = Net("GND")

# Internal nodes
non_inv = Net("NON_INV")
inv = Net("INV")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Op-amp instance
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout          # OUT
u1[2] += gnd           # V-
u1[3] += non_inv       # +IN
u1[4] += inv           # -IN
u1[5] += vdd           # V+

# Power supply decoupling
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Differential amplifier resistors
# R1: VREF to non-inverting input
r1 = R_0805(value="36k")
r1[1] += vref
r1[2] += non_inv

# R2: VINP to non-inverting input
r2 = R_0805(value="24k")
r2[1] += vinp
r2[2] += non_inv

# R3: VOUT to inverting input (feedback)
r3 = R_0805(value="36k")
r3[1] += vout
r3[2] += inv

# R4: VINN to inverting input
r4 = R_0805(value="24k")
r4[1] += vinn
r4[2] += inv

ERC()
