from skidl import *

# Define Nets
vdd_in = Net("VMOT") # 12V Input
gnd = Net("GND")
vdd_logic = Net("VDD_3V3") # Logic supply from Buck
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

# Buck components
cin = C_0805(value="10uF")
cin[1] += vdd_in
cin[2] += gnd

l1 = L_0805(value="4.7uH")
l1[1] += u_buck[2]     # SW
l1[2] += vdd_logic     # VOUT

cout = C_0805(value="100uF")
cout[1] += vdd_logic
cout[2] += gnd

# Feedback network for 3.3V: Vout = 0.76 * (1 + Rtop/Rbot)
# Rtop = 100k, Rbot = 3.3k -> ~3.3V
r_fb_top = R_0805(value="100k")
r_fb_bot = R_0805(value="3.3k")
r_fb_top[1] += vdd_logic
r_fb_top[2] += u_buck[4] # FB
r_fb_bot[1] += u_buck[4] # FB
r_fb_bot[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]  # BOOT
c_boot[2] += u_buck[2]  # SW

# Decoupling for Buck
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vdd_in
c_buck_dec[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[8] += vdd_in     # VMOT
u_drv[1] += gnd       # Charge pump GND
u_drv[7] += gnd       # Device GND

# Logic Control
u_drv[15] += step_net  # STEP
u_drv[16] += dir_net   # DIR
u_drv[9] += vdd_logic  # ~EN (Active Low, tie High to enable)
u_drv[13] += vdd_logic # ~RST (Active Low, tie High to run)
u_drv[14] += vdd_logic # ~SLP (Active Low, tie High to wake)

# Microstepping (Full Step: M0=0, M1=0, M2=0)
u_drv[10] += gnd       # M0
u_drv[11] += gnd       # M1
u_drv[12] += gnd       # M2

# Motor Outputs
u_drv[4] += a1_net     # A1
u_drv[3] += a2_net     # A2
u_drv[5] += b1_net     # B1
u_drv[6] += b2_net     # B2

# Fault output
u_drv[2] += NC         # ~FLT

# Decoupling for Driver Logic
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += vdd_logic
c_drv_dec[2] += gnd

ERC()
