from skidl import *

# ---------- Nets ----------
vin     = Net("VIN")
vdd     = Net("VDD")
gnd     = Net("GND")
vref    = Net("VREF")
vref_raw = Net("VREF_RAW")
vout    = Net("VOUT")
n1      = Net("N1")   # first filter node (R1/C1 junction)
n2      = Net("N2")   # second filter node (+IN of op-amp)

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# 1) VREF generation: VDD/2 divider + unity-gain buffer
# ============================================================
r_div1 = R_0805(value="10k")
r_div2 = R_0805(value="10k")
vdd     += r_div1[1]
r_div1[2] += vref_raw
vref_raw += r_div2[1]
r_div2[2] += gnd

u_vref = Part("test", "OPA328", footprint="test:OPA328")
u_vref[5] += vdd          # V+
u_vref[2] += gnd          # V-
u_vref[3] += vref_raw     # +IN
u_vref[4] += vref         # -IN (unity gain)
u_vref[1] += vref         # OUT

# Decoupling for VREF buffer op-amp
c_vref_dec = C_0805(value="100nF")
c_vref_dec[1] += vdd
c_vref_dec[2] += gnd

# Bulk capacitance on the VREF rail
c_vref_bulk = C_0805(value="10uF")
c_vref_bulk[1] += vref
c_vref_bulk[2] += gnd

# ============================================================
# 2) Second-order Sallen-Key low-pass filter
# ============================================================
r1 = R_0805(value="10k")   # series input resistor
r2 = R_0805(value="10k")   # +IN bias resistor
c1 = C_0805(value="10nF")  # first pole capacitor (to VREF = AC ground)
c2 = C_0805(value="10nF")  # second pole capacitor (feedback)

# Input network: VIN -> R1 -> N1 -> R2 -> N2 (+IN)
vin  += r1[1]
r1[2] += n1
n1   += r2[1]
r2[2] += n2

# First pole: C1 from N1 to VREF (AC ground)
c1[1] += n1
c1[2] += vref

# Op-amp (Sallen-Key unity-gain configuration)
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[5] += vdd          # V+
u1[2] += gnd          # V-
u1[3] += n2           # +IN
u1[1] += vout         # OUT
u1[4] += u1[1]        # -IN tied to OUT (unity gain)

# Second pole: C2 from +IN node (N2) to op-amp output
c2[1] += n2
c2[2] += u1[1]

# Decoupling for filter op-amp
c_u1_dec = C_0805(value="100nF")
c_u1_dec[1] += vdd
c_u1_dec[2] += gnd

ERC()
