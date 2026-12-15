from skidl import *

# --- Nets ---
vbus   = Net("VBUS+")     # 400 V input rail
vsw    = Net("VSW")       # switching node output
gnd    = Net("GND")       # power ground
gate_h = Net("GATE_H")    # high-side gate drive input
gate_l = Net("GATE_L")    # low-side gate drive input

# --- High-side MOSFET (TO-247-3, 650V SiC) ---
# Pins: 1=G, 2=D, 3=S
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += gate_h           # Gate  <- GATE_H
q1[2] += vbus             # Drain -> VBUS+
q1[3] += vsw              # Source -> VSW

# --- Low-side MOSFET (TO-247-3, 650V SiC) ---
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += gate_l           # Gate  <- GATE_L
q2[2] += vsw              # Drain -> VSW
q2[3] += gnd              # Source -> GND

# --- High dv/dt decoupling bank: >= 8 caps on VBUS+ to GND ---
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
