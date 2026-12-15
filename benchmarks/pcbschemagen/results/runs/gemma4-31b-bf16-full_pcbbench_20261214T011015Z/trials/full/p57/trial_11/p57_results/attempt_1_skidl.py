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
u_buck[5] += NC  # EN floating = enabled

# Buck Output Circuit
l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += vdd_logic

c_out = C_0805(value="10uF")
vdd_logic += c_out[1]
c_out[2] += gnd

# Feedback Network for ~3.3V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="33k")
vdd_logic += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Bootstrap Capacitor
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[8] += vdd_in
u_drv[7] += gnd
u_drv[1] += gnd

# Control Inputs
u_drv[15] += step_net
u_drv[16] += dir_net
u_drv[9] += vdd_logic   # EN (Active Low) -> High = Enabled
u_drv[13] += vdd_logic  # RST (Active Low) -> High = Not Reset
u_drv[14] += vdd_logic  # SLP (Active Low) -> High = Awake

# Microstepping (Full Step: M0=0, M1=0, M2=0)
u_drv[10] += gnd
u_drv[11] += gnd
u_drv[12] += gnd

# Motor Outputs
u_drv[4] += a1_net
u_drv[3] += a2_net
u_drv[5] += b1_net
u_drv[6] += b2_net

# Fault output
u_drv[2] += NC

# Decoupling for DRV8825 (Logic side)
c_dec = C_0805(value="100nF")
vdd_logic += c_dec[1]
c_dec[2] += gnd

# Bulk capacitor for VMOT
c_bulk = C_0805(value="100uF")
vdd_in += c_bulk[1]
c_bulk[2] += gnd

ERC()
