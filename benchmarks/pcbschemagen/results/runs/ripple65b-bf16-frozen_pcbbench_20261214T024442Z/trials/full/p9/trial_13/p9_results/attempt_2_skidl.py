from skidl import *

# ==================== Nets ====================
vbus   = Net("VBUS+")     # 400 V input bus
vsw    = Net("VSW")       # 400 V switching output
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
ks_hs  = Net("KS_HS")     # High-side Kelvin source return (driver VS, isolated)
ks_ls  = Net("KS_LS")     # Low-side Kelvin source return (driver VS, isolated)

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Gate resistors ====================
r_gh = R_0805(value="10k")   # High-side series gate resistor
r_gl = R_0805(value="10k")   # Low-side series gate resistor

# ==================== High-side SiC MOSFET (TO-247-4) ====================
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_hs[1] += vbus          # Drain    -> VBUS+  (power path)
q_hs[2] += vsw           # Source   -> VSW    (power path)
q_hs[3] += ks_hs         # Kelvin Source -> isolated driver return (NOT VSW)
q_hs[4] += r_gh[2]       # Gate     -> series gate resistor

# ==================== Low-side SiC MOSFET (TO-247-4) ====================
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls[1] += vsw           # Drain    -> VSW    (power path)
q_ls[2] += gnd           # Source   -> GND    (power path)
q_ls[3] += ks_ls         # Kelvin Source -> isolated driver return (NOT GND)
q_ls[4] += r_gl[2]       # Gate     -> series gate resistor

# ==================== Gate drive inputs ====================
gate_h += r_gh[1]        # External GATE_H -> high-side gate resistor
gate_l += r_gl[1]        # External GATE_L -> low-side gate resistor

# ==================== VBUS high-dv/dt decoupling (8x 100nF) ====================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
