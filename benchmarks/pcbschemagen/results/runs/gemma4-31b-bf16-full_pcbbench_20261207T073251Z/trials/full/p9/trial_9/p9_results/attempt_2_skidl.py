from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
pgnd = Net("PGND")   # Power Ground
sgnd = Net("SGND")   # Signal Ground (Driver Return)
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# --- High-side MOSFET ---
q_high[1] += vbus_p    # Drain -> VBUS+
q_high[2] += vsw       # Source -> VSW (Power path)
# Gate path
rg_h = R_0805(value="4.7k")
gate_h += rg_h[1]
rg_h[2] += q_high[4]    # Gate
# Kelvin Source (Driver return for high-side)
ks_high = Net("KS_HIGH")
q_high[3] += ks_high

# --- Low-side MOSFET ---
q_low[1] += vsw        # Drain -> VSW (Power path)
q_low[2] += pgnd       # Source -> PGND (Power path)
# Gate path
rg_l = R_0805(value="4.7k")
gate_l += rg_l[1]
rg_l[2] += q_low[4]    # Gate
# Kelvin Source (Driver return for low-side)
q_low[3] += sgnd       # Kelvin Source -> SGND (Strict separation from PGND)

# --- High dv/dt Decoupling ---
# 8 capacitors across the power rails (VBUS+ to PGND)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus_p
    c_dec[2] += pgnd

ERC()
