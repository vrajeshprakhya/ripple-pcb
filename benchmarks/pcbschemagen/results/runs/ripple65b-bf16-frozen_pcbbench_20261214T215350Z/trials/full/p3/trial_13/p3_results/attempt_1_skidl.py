from skidl import *

# ==================== Nets ====================
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")
in_p = Net("IN_P")     # op-amp non-inverting input node
in_n = Net("IN_N")     # op-amp inverting input node

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Op-amp (OPA328) ====================
# Pinout: 1=OUT, 2=V-, 3=+IN, 4=-IN, 5=V+
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout      # OUT
u1[2] += gnd       # V-  (negative supply)
u1[3] += in_p      # +IN (non-inverting)
u1[4] += in_n      # -IN (inverting)
u1[5] += vdd       # V+  (positive supply)

# ==================== Differential amplifier network ====================
# R1: VINP -> +IN  (15k)
r1 = R_0805(value="15k")
vinp += r1[1]
r1[2] += in_p

# R2: +IN -> VOUT  (feedback, 10k)
r2 = R_0805(value="10k")
in_p += r2[1]
r2[2] += vout

# R3: VINN -> -IN  (15k)
r3 = R_0805(value="15k")
vinn += r3[1]
r3[2] += in_n

# R4: -IN -> VREF  (10k)
r4 = R_0805(value="10k")
in_n += r4[1]
r4[2] += vref

# ==================== VREF = 1.65V (VDD/2 divider) ====================
# R5: VDD -> VREF  (10k)
r5 = R_0805(value="10k")
vdd += r5[1]
r5[2] += vref

# R6: VREF -> GND  (10k)
r6 = R_0805(value="10k")
vref += r6[1]
r6[2] += gnd

# ==================== Decoupling ====================
# 100nF between VDD and GND for the op-amp
c1 = C_0805(value="100nF")
vdd += c1[1]
c1[2] += gnd

ERC()
