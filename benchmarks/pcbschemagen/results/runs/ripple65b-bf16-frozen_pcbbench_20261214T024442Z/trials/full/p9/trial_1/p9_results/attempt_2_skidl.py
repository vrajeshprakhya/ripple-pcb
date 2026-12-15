from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p  = Net("VBUS+")     # 400 V DC bus input
vsw     = Net("VSW")       # Switch node output (power path)
gnd     = Net("GND")       # Power ground (power path)
gate_h  = Net("GATE_H")    # High-side gate drive input
gate_l  = Net("GATE_L")    # Low-side gate drive input

# Kelvin source reference nets (low-inductance return pads for gate driver GND2/VS)
vsw_ks  = Net("VSW_KS")    # High-side Kelvin source reference (driver return)
gnd_ks  = Net("GND_KS")    # Low-side Kelvin source reference (driver return)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Gate resistors (series gate drive)
# ------------------------------------------------------------------
r_gh = R_0805(value="10k")   # High-side gate resistor
r_gl = R_0805(value="10k")   # Low-side gate resistor

# ------------------------------------------------------------------
# High-side SiC MOSFET (TO-247-4)
# ------------------------------------------------------------------
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p        # Drain -> VBUS+ (power path)
q1[2] += vsw           # Source -> VSW (power path)
q1[3] += vsw_ks        # Kelvin Source -> VSW_KS (separate HF return reference)
q1[4] += r_gh[2]       # Gate -> gate resistor

# ------------------------------------------------------------------
# Low-side SiC MOSFET (TO-247-4)
# ------------------------------------------------------------------
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw           # Drain -> VSW (power path)
q2[2] += gnd           # Source -> GND (power path)
q2[3] += gnd_ks        # Kelvin Source -> GND_KS (separate HF return reference)
q2[4] += r_gl[2]       # Gate -> gate resistor

# ------------------------------------------------------------------
# Gate drive inputs
# ------------------------------------------------------------------
gate_h += r_gh[1]      # GATE_H -> high-side gate resistor
gate_l += r_gl[1]      # GATE_L -> low-side gate resistor

# ------------------------------------------------------------------
# VBUS decoupling: 8x 100 nF for high dv/dt loop
# ------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
