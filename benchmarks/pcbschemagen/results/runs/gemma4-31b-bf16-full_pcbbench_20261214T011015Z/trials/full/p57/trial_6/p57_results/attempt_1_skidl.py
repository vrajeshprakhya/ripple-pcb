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

# Buck LC Filter
l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += vdd_logic

# Feedback Network for ~3.3V
# Vout = Vref * (1 + R1/R2) -> 0.76 * (1 + 10k/2.2k) approx 4.2V. 
# For 3.3V: R1=10k, R2=2.4k. Using E24 2.2k.
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
vdd_logic += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Bootstrap Capacitor
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
u_buck[2] += c_boot[2]

# Input/Output Decoupling for Buck
c_in = C_0805(value="10uF")
c_in[1] += vdd_in
c_in[2] += gnd

c_out = C_0805(value="10uF")
c_out[1] += vdd_logic
c_out[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")
u_drv[1] += gnd  # Charge pump GND
u_drv[7] += gnd  # Device GND
u_drv[8] += vdd_in # VMOT

# Logic Control
u_drv[15] += step_net
u_drv[16] += dir_net
u_drv[9] += vdd_logic  # ~EN (Active Low) -> High to enable
u_drv[13] += vdd_logic # ~RST (Active Low) -> High to run
u_drv[14] += vdd_logic # ~SLP (Active Low) -> High to wake

# Microstepping (Full Step: M0=0, M1=0, M2=0)
u_drv[10] += gnd
u_drv[11] += gnd
u_drv[12] += gnd

# Outputs
u_drv[4] += a1_net
u_drv[3] += a2_net
u_drv[5] += b1_net
u_drv[6] += b2_net

# Fault pin
u_drv[2] += NC

# Decoupling for DRV8825 Logic
c_dec = C_0805(value="100nF")
c_dec[1] += vdd_logic
c_dec[2] += gnd

ERC()
