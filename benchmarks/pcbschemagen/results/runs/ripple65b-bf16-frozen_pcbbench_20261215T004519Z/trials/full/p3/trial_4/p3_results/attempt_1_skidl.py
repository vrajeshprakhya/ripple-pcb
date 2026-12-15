from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vinp = Net("VINP")     # differential input, positive
vinn = Net("VINN")     # differential input, negative
vref = Net("VREF")     # 1.65 V offset reference
vout = Net("VOUT")     # single-ended output
vdd  = Net("VDD")      # 3.3 V supply
gnd  = Net("GND")      # ground

# Internal summing nodes
n_inv = Net("N_INV")   # inverting input node (pin 4 of U1)
n_non = Net("N_NON")   # non-inverting input node (pin 3 of U1)

# ------------------------------------------------------------------
# Op-amp
# ------------------------------------------------------------------
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout          # OUT
u1[2] += gnd           # V-  (negative supply / GND)
u1[3] += n_non         # +IN (non-inverting input)
u1[4] += n_inv         # -IN (inverting input)
u1[5] += vdd           # V+  (positive supply)

# ------------------------------------------------------------------
# Resistor template (0805)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Differential amplifier: R1 = R3 = 15k, R2 = R4 = 10k  -> Gain = 10k/15k = 0.667
r1 = R_0805(value="15k")   # VINP  -> inverting node
r2 = R_0805(value="10k")   # VOUT  -> inverting node (feedback)
r3 = R_0805(value="15k")   # VINN  -> non-inverting node
r4 = R_0805(value="10k")   # VREF  -> non-inverting node

# ------------------------------------------------------------------
# Connections
# ------------------------------------------------------------------
# R1: VINP to inverting input
vinp += r1[1]
r1[2] += n_inv

# R2: VOUT to inverting input (feedback)
vout += r2[1]
r2[2] += n_inv

# R3: VINN to non-inverting input
vinn += r3[1]
r3[2] += n_non

# R4: VREF to non-inverting input
vref += r4[1]
r4[2] += n_non

# ------------------------------------------------------------------
# Decoupling capacitor (100 nF across VDD / GND)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ------------------------------------------------------------------
ERC()
