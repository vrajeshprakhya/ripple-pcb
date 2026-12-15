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

# --- TPS54302 Buck Regulator (12V -> 3.3V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[1] += gnd
u_buck[3] += vdd_in
u_buck[5] += NC  # EN floating = enabled

# Buck Filter and Bootstrap
cin = C_0805(value="10uF")
cin[1] += vdd_in
cin[2] += gnd

l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += vdd_logic

cout = C_0805(value="100uF")
cout[1] += vdd_logic
cout[2] += gnd

cboot = C_0805(value="100nF")
cboot[1] += u_buck[6] # BOOT
cboot[2] += u_buck[2] # SW

# Feedback Network for ~3.3V
rfb1 = R_0805(value="3.3k")
rfb2 = R_0805(value="1k")
vdd_logic += rfb1[1]
rfb1[2] += u_buck[4] # FB
u_buck[4] += rfb2[1]
rfb2[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[1] += gnd # Charge pump GND
u_drv[7] += gnd # Device GND
u_drv[8] += vdd_in # VMOT

# Motor Outputs
u_drv[4] += a1_net
u_drv[3] += a2_net
u_drv[5] += b1_net
u_drv[6] += b2_net

# Control Inputs
u_drv[15] += step_net
u_drv[16] += dir_net

# Configuration Pins
u_drv[9] += vdd_logic  # EN (Active Low, so tie High to enable)
u_drv[13] += vdd_logic # RST (Active Low)
u_drv[14] += vdd_logic # SLP (Active Low)
u_drv[10] += gnd       # M0 - Full Step
u_drv[11] += gnd       # M1 - Full Step
u_drv[12] += gnd       # M2 - Full Step

# Fault Output
u_drv[2] += NC

# Decoupling for Logic
cdec = C_0805(value="100nF")
cdec[1] += vdd_logic
cdec[2] += gnd

ERC()
