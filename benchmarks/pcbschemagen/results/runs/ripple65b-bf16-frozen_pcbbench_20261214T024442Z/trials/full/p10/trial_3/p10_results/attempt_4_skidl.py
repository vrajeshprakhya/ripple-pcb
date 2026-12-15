from skidl import *

# ---------------- Nets ----------------
vbus    = Net("VBUS+")
vsw     = Net("VSW")
gnd     = Net("GND")
gate_h  = Net("GATE_H")
gate_l  = Net("GATE_L")
vsw_ks  = Net("VSW_KS")   # HS Kelvin-source return net (isolated)
gnd_ks  = Net("GND_KS")   # LS Kelvin-source return net (isolated)

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate series resistors ----------------
r_gh = R_0805(value="10k")     # GATE_H -> HS gate
r_gl = R_0805(value="10k")     # GATE_L -> LS gate

# ---------------- Gate pull-down resistors ----------------
r_pd1 = R_0805(value="10k")    # HS gate -> VSW (source)
r_pd2 = R_0805(value="10k")    # LS gate -> GND (source)

# ---------------- High-side TOLL SiC MOSFET ----------------
# IMT65R033M2H pinout: 1=G, 2=KS, 3-9=S, 10-12=D
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[10, 11, 12] += vbus                 # Drain pins -> VBUS+
q1[3, 4, 5, 6, 7, 8, 9] += vsw         # Source pins -> VSW
q1[2] += vsw_ks                        # Kelvin Source -> dedicated KS net
q1[1] += r_gh[2]                       # Gate through series resistor
q1[1] += r_pd1[1]                      # Gate pull-down to source

# ---------------- Low-side TOLL SiC MOSFET ----------------
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[10, 11, 12] += vsw                  # Drain pins -> VSW
q2[3, 4, 5, 6, 7, 8, 9] += gnd         # Source pins -> GND
q2[2] += gnd_ks                        # Kelvin Source -> dedicated KS net
q2[1] += r_gl[2]                       # Gate through series resistor
q2[1] += r_pd2[1]                      # Gate pull-down to GND

# ---------------- Gate drive connections ----------------
gate_h += r_gh[1]
gate_l += r_gl[1]
r_pd1[2] += vsw
r_pd2[2] += gnd

# ---------------- VBUS high-dv/dt decoupling (>=8 caps) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
