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

# --- TPS54302 Buck Regulator (12V -> VDD) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[1] += gnd
u_buck[3] += vmot
u_buck[5] += NC # EN floating defaults to enabled

# Buck Input/Output Filter
cin = C_0805(value="10uF")
cin[1] += vmot
cin[2] += gnd

l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += vdd

cout = C_0805(value="10uF")
cout[1] += vdd
cout[2] += gnd

# Bootstrap
cb = C_0805(value="100nF")
cb[1] += u_buck[6] # BOOT
cb[2] += u_buck[2] # SW

# Feedback Divider for ~3.3V (R1=10k, R2=2.2k)
rf1 = R_0805(value="10k")
rf2 = R_0805(value="2.2k")
vdd += rf1[1]
rf1[2] += u_buck[4] # FB
u_buck[4] += rf2[1]
rf2[2] += gnd

# Decoupling for Buck
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd
c_dec_buck[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[1] += gnd # Charge pump GND
u_drv[7] += gnd # Device GND
u_drv[8] += vmot # VMOT

# Logic Control
u_drv[15] += step_net
u_drv[16] += dir_net
u_drv[9] += vdd  # EN (active low, tie high to enable)
u_drv[13] += vdd # RST (active low, tie high to run)
u_drv[14] += vdd # SLP (active low, tie high to run)

# Microstepping (Full Step: M0=0, M1=0, M2=0)
u_drv[10] += gnd
u_drv[11] += gnd
u_drv[12] += gnd

# Outputs
u_drv[4] += a1_net
u_drv[3] += a2_net
u_drv[5] += b1_net
u_drv[6] += b2_net

# Fault output
u_drv[2] += NC

# Decoupling for Driver Logic
c_dec_drv = C_0805(value="100nF")
c_dec_drv[1] += vdd
c_dec_drv[2] += gnd

# Bulk capacitor for VMOT
cvmot = C_0805(value="100uF")
cvmot[1] += vmot
cvmot[2] += gnd

ERC()
