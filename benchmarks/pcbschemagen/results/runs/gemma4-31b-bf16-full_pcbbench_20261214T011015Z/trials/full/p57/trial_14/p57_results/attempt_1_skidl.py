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
u_buck[3] += vdd_in    # VIN
u_buck[1] += gnd       # GND
u_buck[5] += NC        # EN (Floating defaults to enabled)

# Output Filter
l_out = L_0805(value="4.7uH")
c_out = C_0805(value="100uF")
u_buck[2] += l_out[1]  # SW -> L
l_out[2] += vdd_logic
vdd_logic += c_out[1]
c_out[2] += gnd

# Feedback Network (Vout = 0.76 * (1 + R2/R1))
rf1 = R_0805(value="10k")
rf2 = R_0805(value="33k")
vdd_logic += rf2[1]
rf2[2] += rf1[1]
rf1[2] += u_buck[4]    # FB

# Bootstrap
cb = C_0805(value="100nF")
cb[1] += u_buck[6]     # BOOT
cb[2] += u_buck[2]     # SW

# Input Decoupling
cin = C_0805(value="10uF")
cin[1] += vdd_in
cin[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[8] += vdd_in     # VMOT
u_drv[7] += gnd        # GND
u_drv[1] += gnd        # Charge pump GND

# Logic Control
u_drv[15] += step_net  # STEP
u_drv[16] += dir_net   # DIR
u_drv[9] += vdd_logic  # EN (Active Low, tie High to enable)
u_drv[13] += vdd_logic # RST (Active Low, tie High to run)
u_drv[14] += vdd_logic # SLP (Active Low, tie High to wake)

# Microstep Configuration (Full Step: M0=0, M1=0, M2=0)
u_drv[10] += gnd       # M0
u_drv[11] += gnd       # M1
u_drv[12] += gnd       # M2

# Outputs
u_drv[4] += a1_net     # A1
u_drv[3] += a2_net     # A2
u_drv[5] += b1_net     # B1
u_drv[6] += b2_net     # B2

# Fault output
u_drv[2] += NC         # FLT

# Decoupling for DRV8825 (Logic supply)
# Note: DRV8825 logic is usually internal or via VDD. 
# Adding a 100nF cap to the logic rail near the driver.
c_dec = C_0805(value="100nF")
c_dec[1] += vdd_logic
c_dec[2] += gnd

ERC()
