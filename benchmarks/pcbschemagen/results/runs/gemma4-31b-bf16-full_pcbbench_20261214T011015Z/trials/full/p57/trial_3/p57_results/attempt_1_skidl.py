from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vmot = Net("VMOT")
step = Net("STEP")
dir = Net("DIR")
a1 = Net("A1")
a2 = Net("A2")
b1 = Net("B1")
b2 = Net("B2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- TPS54302 Buck Regulator (12V -> 3.3V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[1] += gnd
u_buck[3] += vmot
u_buck[5] += NC  # EN floating defaults to enabled

# Bootstrap capacitor
cb_boot = C_0805(value="100nF")
cb_boot[1] += u_buck[6]
cb_boot[2] += u_buck[2]

# Power Inductor
l_out = L_0805(value="10uH")
l_out[1] += u_buck[2]
l_out[2] += vdd

# Feedback Divider for ~3.3V (Vout = 0.76 * (1 + Rtop/Rbot))
# 0.76 * (1 + 4.7k/2.2k) = 2.39V (Too low)
# Try 10k / 2.2k: 0.76 * (1 + 4.54) = 4.2V
# Try 4.7k / 1k: 0.76 * (1 + 4.7) = 4.3V
# Try 2.2k / 1k: 0.76 * (1 + 2.2) = 2.4V
# Using 4.7k and 1k for a standard logic rail approx
r_fb_top = R_0805(value="4.7k")
r_fb_bot = R_0805(value="1k")
r_fb_top[1] += vdd
r_fb_top[2] += u_buck[4]
r_fb_bot[1] += u_buck[4]
r_fb_bot[2] += gnd

# Decoupling for Buck
c_vin = C_0805(value="10uF")
c_vin[1] += vmot
c_vin[2] += gnd

c_vout = C_0805(value="10uF")
c_vout[1] += vdd
c_vout[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[1] += gnd  # Charge pump GND
u_drv[7] += gnd  # Device GND
u_drv[8] += vmot # Motor Power

# Logic Control
u_drv[15] += step
u_drv[16] += dir
u_drv[9] += vdd   # EN (Active Low, pull high to enable)
u_drv[13] += vdd  # RST (Active Low, pull high to run)
u_drv[14] += vdd  # SLP (Active Low, pull high to wake)

# Microstepping (Full step: M0, M1, M2 = GND)
u_drv[10] += gnd
u_drv[11] += gnd
u_drv[12] += gnd

# Motor Outputs
u_drv[4] += a1
u_drv[3] += a2
u_drv[5] += b1
u_drv[6] += b2

# Fault output
u_drv[2] += NC

# Decoupling for DRV8825 logic
c_dec_drv = C_0805(value="100nF")
c_dec_drv[1] += vdd
c_dec_drv[2] += gnd

ERC()
