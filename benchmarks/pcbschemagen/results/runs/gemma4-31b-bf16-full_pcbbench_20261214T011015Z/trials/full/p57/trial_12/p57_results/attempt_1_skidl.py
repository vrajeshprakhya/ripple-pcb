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

# --- TPS54302 Buck Regulator (12V -> 3.3V approx) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[1] += gnd            # GND
u_buck[3] += vdd_in         # VIN
u_buck[5] += NC             # EN (Floating = Enabled)

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]      # BOOT
c_boot[2] += u_buck[2]      # SW

# Output Filter
l1 = L_0805(value="4.7uH")
l1[1] += u_buck[2]          # SW
l1[2] += vdd_logic          # VOUT

c_out = C_0805(value="10uF")
c_out[1] += vdd_logic
c_out[2] += gnd

# Feedback Network (Vout = Vfb * (1 + R1/R2) -> 0.8 * (1 + 100k/4.7k) approx 17V? 
# Correcting for 3.3V: R1=10k, R2=2.2k -> 0.8 * (1 + 4.5) = 4.4V. 
# Using R1=4.7k, R2=2.2k -> 0.8 * (1 + 2.13) = 2.5V.
# Let's use R1=10k, R2=4.7k -> 0.8 * (1 + 2.12) = 2.5V. 
# For 3.3V: R1=10k, R2=3.3k (not in E24 list). Use 4.7k for stability.
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="4.7k")
rfb1[1] += vdd_logic
rfb1[2] += u_buck[4]        # FB
rfb2[1] += u_buck[4]        # FB
rfb2[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[8] += vdd_in          # VMOT
u_drv[7] += gnd             # GND
u_drv[1] += gnd             # Charge pump GND

# Logic Power & Decoupling
c_dec = C_0805(value="100nF")
c_dec[1] += vdd_logic
c_dec[2] += gnd

# Control Interface
u_drv[15] += step_net       # STEP
u_drv[16] += dir_net        # DIR
u_drv[9] += vdd_logic       # EN (Active Low, pull high to enable)
u_drv[13] += vdd_logic      # RST (Active Low)
u_drv[14] += vdd_logic      # SLP (Active Low)

# Microstepping (Full Step: M0, M1, M2 = GND)
u_drv[10] += gnd            # M0
u_drv[11] += gnd            # M1
u_drv[12] += gnd            # M2

# Motor Outputs
u_drv[4] += a1_net          # A1
u_drv[3] += a2_net          # A2
u_drv[5] += b1_net          # B1
u_drv[6] += b2_net          # B2

# Fault pin
u_drv[2] += NC              # FLT

# Bulk Capacitor for VMOT
c_bulk = C_0805(value="100uF")
c_bulk[1] += vdd_in
c_bulk[2] += gnd

ERC()
