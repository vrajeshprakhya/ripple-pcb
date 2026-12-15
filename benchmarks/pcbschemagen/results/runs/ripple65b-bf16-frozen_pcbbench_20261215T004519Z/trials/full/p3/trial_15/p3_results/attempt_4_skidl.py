from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vinp = Net("VINP")     # Differential input positive
vinn = Net("VINN")     # Differential input negative
vref = Net("VREF")     # 1.65 V reference / offset
vout = Net("VOUT")     # Single-ended output
vdd  = Net("VDD")      # 3.3 V supply
gnd  = Net("GND")      # Ground

# ------------------------------------------------------------------
# Op-amp: OPA328 (single supply, rail-to-rail)
#   Pin 1 = OUT, 2 = V-, 3 = +IN, 4 = -IN, 5 = V+
# ------------------------------------------------------------------
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout          # OUT  -> VOUT
u1[2] += gnd           # V-   -> GND
u1[5] += vdd           # V+   -> VDD

# ------------------------------------------------------------------
# Resistor template (0805)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Differential amplifier network
#   Gain G = R2/R1 = 68k/100k = 0.68
#   VOUT = G*(VINP - VINN) + VREF
r1 = R_0805(value="100k")   # VINP -> +IN
r2 = R_0805(value="68k")    # VREF -> +IN
r3 = R_0805(value="100k")   # VINN -> -IN
r4 = R_0805(value="68k")    # VOUT -> -IN

# --- Connections ---------------------------------------------------
# +IN node: R1 (from VINP) and R2 (from VREF)
vinp += r1[1]
r1[2] += u1[3]
vref += r2[1]
r2[2] += u1[3]

# -IN node: R3 (from VINN) and R4 (from VOUT)
vinn += r3[1]
r3[2] += u1[4]
vout += r4[1]
r4[2] += u1[4]

# ------------------------------------------------------------------
# Decoupling: 100 nF from VDD to GND (required for every IC)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
