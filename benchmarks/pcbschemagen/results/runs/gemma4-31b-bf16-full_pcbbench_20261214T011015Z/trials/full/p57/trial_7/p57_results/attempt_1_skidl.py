from skidl import *

# Define Nets
vdd_in = Net("VMOT") # 12V Input
gnd = Net("GND")
vdd_logic = Net("VDD") # 3.3V Logic
step_net = Net("STEP")
dir_net = Net("DIR")
a1_net = Net("A1")
a2_net = Net("A2")
b1_net = Net("B1")
b2_net = Net("B2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- TPS54302 Buck Regulator (12V -> 3.3V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vdd_in    # VIN
u_buck[1] += gnd       # GND
u_buck[5] += NC        # EN (Floating = Enabled)

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

# Power Filter
l1 = L_0805(value="4.7uH")
l1[1] += u_buck[2]     # SW
l1[2] += vdd_logic     # VOUT

c_out = C_0805(value="10uF")
c_out[1] += vdd_logic
c_out[2] += gnd

# Feedback Network (Vout = 0.76 * (1 + R1/R2))
# For 3.3V: R1=3.3k, R2=1k
rfb1 = R_0805(value="3.3k")
rfb2 = R_0805(value="1k")
rfb1[1] += vdd_logic
rfb1[2] += u_buck[4]   # FB
rfb2[1] += u_buck[4]   # FB
rfb2[2] += gnd

# Input Decoupling for Buck
c_in = C_0805(value="10uF")
c_in[1] += vdd_in
c_in[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[8] += vdd_in    # VMOT
u_drv[7] += gnd       # GND
u_drv[1] += gnd       # Charge pump GND

# Logic Control
u_drv[15] += step_net # STEP
u_drv[16] += dir_net  # DIR
u_drv[9] += vdd_logic # EN (Active Low, pull high to enable)
u_drv[13] += vdd_logic # RST (Active Low, pull high to run)
u_drv[14] += vdd_logic # SLP (Active Low, pull high to run)

# Microstepping (Full Step: M0, M1, M2 = GND)
u_drv[10] += gnd
u_drv[11] += gnd
u_drv[12] += gnd

# Motor Outputs
u_drv[4] += a1_net
u_drv[3] += a2_net
u_drv[5] += b1_net
u_drv[6] += b2_net

# Unused
u_drv[2] += NC # FLT

# Decoupling for DRV8825 Logic
c_dec = C_0805(value="100nF")
c_dec[1] += vdd_logic
c_dec[2] += gnd

# Bulk capacitance for Motor Rail
c_bulk = C_0805(value="100uF")
c_bulk[1] += vdd_in
c_bulk[2] += gnd

ERC()
