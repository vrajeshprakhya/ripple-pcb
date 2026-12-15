from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")           # Power Ground
gnd_ks = Net("GND_KS")     # Kelvin Signal Ground
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_high = Net("KS_HIGH")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
# Pinout: 1:D, 2:S, 3:KS, 4:G
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# --- High-Side Connections ---
q_high[1] += vbus_p    # Drain to VBUS+
q_high[2] += vsw       # Source to VSW (Power)
q_high[3] += ks_high   # Kelvin Source (Signal return for GATE_H)

rg_h = R_0805(value="4.7")
gate_h += rg_h[1]
rg_h[2] += q_high[4]

# --- Low-Side Connections ---
q_low[1] += vsw        # Drain to VSW (Power)
q_low[2] += gnd        # Source to GND (Power)
q_low[3] += gnd_ks     # Kelvin Source to GND_KS (Signal return for GATE_L)

rg_l = R_0805(value="4.7")
gate_l += rg_l[1]
rg_l[2] += q_low[4]

# --- High dv/dt Decoupling Loop ---
# 8 capacitors placed across the main power rails (VBUS+ to GND)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
