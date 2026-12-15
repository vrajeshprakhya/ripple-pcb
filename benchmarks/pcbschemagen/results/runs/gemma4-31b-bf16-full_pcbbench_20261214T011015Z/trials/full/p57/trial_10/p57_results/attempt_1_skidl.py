from skidl import *

# Define Nets
vdd_in = Net("VMOT") # 12V Input
gnd = Net("GND")
vdd_logic = Net("VDD") # 3.3V Logic rail
step_net = Net("STEP")
dir_net = Net("DIR")

# Output Nets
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
u_buck[5] += NC        # EN (floating = enabled)

# Buck Filter and Feedback
l1 = L_0805(value="4.7uH")
c_out = C_0805(value="10uF")
c_boot = C_0805(value="100nF")
c_in = C_0805(value="10uF")

u_buck[2] += l1[1]     # SW
l1[2] += vdd_logic     # VOUT
vdd_logic += c_out[1]
c_out[2] += gnd

u_buck[6] += c_boot[1] # BOOT
c_boot[2] += u_buck[2] # BOOT to SW

vdd_in += c_in[1]
c_in[2] += gnd

# Feedback divider for ~3.3V (Vref = 0.75V)
# Vout = 0.75 * (1 + R1/R2). R1=33k, R2=10k -> 3.225V
r_fb1 = R_0805(value="33k")
r_fb2 = R_0805(value="10k")
vdd_logic += r_fb1[1]
r_fb1[2] += u_buck[4]  # FB
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Decoupling for Buck
c_dec_buck = C_0805(value="100nF")
vdd_logic += c_dec_buck[1]
c_dec_buck[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")
u_drv[8] += vdd_in     # VMOT
u_drv[7] += gnd        # GND
u_drv[1] += gnd        # Charge Pump GND

# Control Interface
u_drv[15] += step_net  # STEP
u_drv[16] += dir_net   # DIR
u_drv[9] += gnd        # ~EN (Active Low, GND = Enabled)
u_drv[13] += vdd_logic # ~RST (Active Low, VDD = Run)
u_drv[14] += vdd_logic # ~SLP (Active Low, VDD = Run)

# Microstep Configuration (All GND = Full Step)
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
c_dec_drv = C_0805(value="100nF")
vdd_logic += c_dec_drv[1]
c_dec_drv[2] += gnd

ERC()
