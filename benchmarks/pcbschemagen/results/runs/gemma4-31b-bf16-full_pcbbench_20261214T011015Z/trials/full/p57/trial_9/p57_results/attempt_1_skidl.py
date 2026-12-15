from skidl import *

# Define Nets
vdd_in = Net("VMOT")
gnd = Net("GND")
vdd_logic = Net("VDD")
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

# --- TPS54302 Buck Regulator (12V to 3.3V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[1] += gnd
u_buck[3] += vdd_in
u_buck[5] += NC  # EN floating defaults to enabled

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# LC Filter
l_out = L_0805(value="4.7uH")
l_out[1] += u_buck[2]
l_out[2] += vdd_logic

c_out = C_0805(value="10uF")
c_out[1] += vdd_logic
c_out[2] += gnd

# Feedback Divider (approx 3.1V - 3.3V)
r_fb_top = R_0805(value="10k")
r_fb_bot = R_0805(value="2.2k")
r_fb_top[1] += vdd_logic
r_fb_top[2] += u_buck[4]
r_fb_bot[1] += u_buck[4]
r_fb_bot[2] += gnd

# Buck Input Decoupling
c_in = C_0805(value="10uF")
c_in[1] += vdd_in
c_in[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")
u_drv[1] += gnd # Charge pump GND
u_drv[7] += gnd # Device GND
u_drv[8] += vdd_in # VMOT

# Logic Control
u_drv[15] += step_net
u_drv[16] += dir_net
u_drv[9] += vdd_logic  # EN (Active Low, so pull High to enable)
u_drv[13] += vdd_logic # RST (Active Low, pull High)
u_drv[14] += vdd_logic # SLP (Active Low, pull High)

# Microstepping (Full Step: M0=0, M1=0, M2=0)
u_drv[10] += gnd
u_drv[11] += gnd
u_drv[12] += gnd

# Motor Outputs
u_drv[4] += a1_net
u_drv[3] += a2_net
u_drv[5] += b1_net
u_drv[6] += b2_net

# Fault pin
u_drv[2] += NC

# Decoupling for DRV8825 (Logic side)
c_dec_drv = C_0805(value="100nF")
c_dec_drv[1] += vdd_logic
c_dec_drv[2] += gnd

# Decoupling for Buck Output
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_logic
c_dec_buck[2] += gnd

ERC()
