from skidl import *

# ---------------- Nets ----------------
vbus   = Net("VBUS+")     # 400 V input bus
vsw    = Net("VSW")       # 400 V switching node (output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# Driver-return (Kelvin) nets: reserved for the gate driver GND2/VS return.
# These MUST be distinct net objects from the power source nets.
drv_ret_hs = Net("DRV_RET_HS")   # High-side driver return (Kelvin source of Q1)
drv_ret_ls = Net("DRV_RET_LS")   # Low-side driver return (Kelvin source of Q2)

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- High-side SiC MOSFET (TO-247-4) ----------------
# IMZA65R015M2H pinout: 1=D, 2=S, 3=KS, 4=G
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus            # Drain -> VBUS+
q1[2] += vsw             # Source -> VSW (power source node)
q1[3] += drv_ret_hs      # Kelvin Source -> driver return (NOT the power source)
q1[4] += gate_h          # Gate -> GATE_H

# ---------------- Low-side SiC MOSFET (TO-247-4) ----------------
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw             # Drain -> VSW
q2[2] += gnd             # Source -> GND (power source node)
q2[3] += drv_ret_ls      # Kelvin Source -> driver return (NOT the power source)
q2[4] += gate_l          # Gate -> GATE_L

# ---------------- Gate resistors ----------------
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += q1[4]
gate_l += rg_l[1]
rg_l[2] += q2[4]

# ---------------- VBUS high-dv/dt decoupling (>= 8 caps) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
