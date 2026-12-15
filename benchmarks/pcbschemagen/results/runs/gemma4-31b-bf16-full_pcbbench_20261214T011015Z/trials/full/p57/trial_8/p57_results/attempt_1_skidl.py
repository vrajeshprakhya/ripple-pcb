from skidl import *

# Define Nets
vdd_in = Net("VMOT") # 12V Input
gnd = Net("GND")
vdd_logic = Net("VDD_3V3") # Logic rail from Buck

# MCU Interface Nets
step_net = Net("STEP")
dir_net = Net("DIR")

# Motor Output Nets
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
u_buck[5] += NC # EN floating = enabled

# Buck LC Filter
l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += vdd_logic

c_out = C_0805(value="10uF")
vdd_logic += c_out[1]
c_out[2] += gnd

# Feedback Divider for 3.3V (Vref ~0.76V)
# Vout = 0.76 * (1 + R2/R1) -> 3.3 = 0.76 * (1 + 33k/10k) approx
rf1 = R_0805(value="10k")
rf2 = R_0805(value="33k")
vdd_logic += rf2[1]
rf2[2] += rf1[1]
rf1[2] += gnd
u_buck[4] += rf2[2] # FB connected to divider center

# Bootstrap Capacitor
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# Decoupling for Buck
c_in_buck = C_0805(value="10uF")
vdd_in += c_in_buck[1]
c_in_buck[2] += gnd

# --- DRV8825 Stepper Driver ---
u_drv = Part("test", "DRV8825", footprint="test:DRV8825")

# Power
u_drv[7] += gnd
u_drv[1] += gnd # Charge pump GND
u_drv[8] += vdd_in # VMOT

# Logic Control
u_drv[15] += step_net
u_drv[16] += dir_net
u_drv[9] += vdd_logic # ~EN (active low, tie high to enable)
u_drv[13] += vdd_logic # ~RST (active low, tie high)
u_drv[14] += vdd_logic # ~SLP (active low, tie high)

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

# Decoupling for DRV8825
c_dec_drv = C_0805(value="100nF")
vdd_logic += c_dec_drv[1]
c_dec_drv[2] += gnd

# Bulk capacitor for VMOT
c_bulk_vmot = C_0805(value="100uF")
vdd_in += c_bulk_vmot[1]
c_bulk_vmot[2] += gnd

ERC()
