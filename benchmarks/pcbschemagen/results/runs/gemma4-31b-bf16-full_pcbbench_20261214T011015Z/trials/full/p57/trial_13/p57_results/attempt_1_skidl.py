from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
vmot = Net("VMOT")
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
u_buck[3] += vmot
u_buck[5] += NC  # EN floating defaults to enabled

# Buck Output Circuit
l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += vdd

# Feedback Divider for ~3.2V (E24: 10k and 3.3k)
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="3.3k")
vdd += rfb1[1]
rfb1[2] += u_buck[4]
u_buck[4] += rfb2[1]
rfb2[2] += gnd

# Bootstrap Capacitor
cboot = C_0805(value="100nF")
cboot[1] += u_buck[6]
cboot[2] += u_buck[2]

# Buck Decoupling
cin = C_0805(value="10uF")
cin[1] += vmot
cin[2] += gnd

cout = C_0805(value="10uF")
cout[1] += vdd
cout[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[7] += gnd
u_drv[1] += gnd # Charge pump ground
u_drv[8] += vmot

# Motor Outputs
u_drv[4] += a1_net
u_drv[3] += a2_net
u_drv[5] += b1_net
u_drv[6] += b2_net

# Control Interface
u_drv[15] += step_net
u_drv[16] += dir_net

# Configuration Pins
u_drv[9] += vdd   # EN (Active Low, so VDD = Enabled)
u_drv[13] += vdd  # RST (Active Low, so VDD = Not Reset)
u_drv[14] += vdd  # SLP (Active Low, so VDD = Awake)
u_drv[10] += gnd  # M0: Full Step
u_drv[11] += gnd  # M1: Full Step
u_drv[12] += gnd  # M2: Full Step
u_drv[2] += NC    # FLT (Fault output)

# Decoupling for Driver
cvmot = C_0805(value="100nF")
cvmot[1] += vmot
cvmot[2] += gnd

cvdd = C_0805(value="100nF")
cvdd[1] += vdd
cvdd[2] += gnd

ERC()
