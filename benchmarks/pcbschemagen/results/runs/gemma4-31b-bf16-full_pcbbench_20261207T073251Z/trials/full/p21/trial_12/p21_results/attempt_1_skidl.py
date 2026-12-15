from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

gnd_pri = Net("GND_PRI")
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")

vcc_logic = Net("VCC_LOGIC")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Supply Section ---
# Buck regulator for primary logic
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
# Simple buck config: FB divider for 12V (approx)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[2] += vcc_logic # SW node as output for simplicity in this template
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri
u_buck[6] += NC # Boot

# Isolated DC/DC for High Side Driver
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_logic
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Isolated DC/DC for Low Side Driver
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_logic
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# Decoupling
c_buck = C_0805(value="100nF")
c_buck[1] += vcc_logic
c_buck[2] += gnd_pri

# --- Gate Driver Section ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_logic
u_drv[9] += gnd_pri
u_drv[14] += vcc_logic # Enable
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[2] += NC
u_drv[1] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

# High Side Driver Power
u_drv[5] += vdd_hs
u_drv[8] += vee_hs
u_drv[3] += gnd_hs # COM for HS

# Low Side Driver Power (Note: UCC21710 is a dual channel, 
# but for full isolation per side we usually use two. 
# However, based on the provided part, we use the OUTH/OUTL)
# Since the part is a single IC with two outputs, 
# we must be careful with the ground domains. 
# The UCC21710 typically has one primary GND and one secondary COM.
# To support two different secondary grounds (HS and LS), 
# we would normally use two UCC21710s. 
# Given the constraints, we will instantiate a second driver for the Low Side.

u_drv_ls = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv_ls[15] += vcc_logic
u_drv_ls[9] += gnd_pri
u_drv_ls[14] += vcc_logic
u_drv_ls[10] += pwm_l
u_drv_ls[11] += NC
u_drv_ls[5] += vdd_ls
u_drv_ls[8] += vee_ls
u_drv_ls[3] += gnd_ls
u_drv_ls[1,2,7,12,13,16] += NC

# --- MOSFETs and Gate Networks ---
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# MOSFET Parallel Pins
q_hs[1,2,3,4,5,6] += gnd_hs
q_hs[7] += gnd_hs # Kelvin Source
q_hs[9,10,11,12,13,14,15,16] += vin

q_ls[1,2,3,4,5,6] += gnd_pri
q_ls[7] += gnd_ls # Kelvin Source
q_ls[9,10,11,12,13,14,15,16] += gnd_hs # Midpoint

# Gate Drive HS: Separate On/Off
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="4.7k")
d_off_hs = D_SOD123()
u_drv[4] += r_on_hs[1]
u_drv[4] += d_off_hs[1] # Anode to driver
d_off_hs[2] += r_off_hs[1]
r_on_hs[2] += q_hs[8]
r_off_hs[2] += q_hs[8]

# Gate Drive LS: Separate On/Off
r_on_ls = R_0805(value="10")
r_off_ls = R_0805(value="4.7k")
d_off_ls = D_SOD123()
u_drv_ls[4] += r_on_ls[1]
u_drv_ls[4] += d_off_ls[1]
d_off_ls[2] += r_off_ls[1]
r_on_ls[2] += q_ls[8]
r_off_ls[2] += q_ls[8]

# --- LLC Resonant Tank ---
# Half-bridge midpoint
midpoint = Net("MIDPOINT")
q_ls[9,10,11,12,13,14,15,16] += midpoint

# Resonant components
cr = Part("test", "C_film", footprint="test:C_film")
lr = Part("test", "Inductor_power", footprint="test:Inductor_power")

midpoint += cr[1]
cr[2] += lr[1,2,3,4,5,6]
lr[7,8,9,10,11,12] += xfmr_pri_1

# Transformer
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr_pri_1 = Net("XFMR_PRI_1")
xfmr_pri_2 = Net("XFMR_PRI_2")
xfmr[1,2,3] += xfmr_pri_1
xfmr[4,5,6] += xfmr_pri_2
xfmr_pri_2 += midpoint

# Transformer Output
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

# Final Decoupling for drivers
c_hs = C_0805(value="100nF")
c_hs[1] += vdd_hs
c_hs[2] += gnd_hs

c_ls = C_0805(value="100nF")
c_ls[1] += vdd_ls
c_ls[2] += gnd_ls

ERC()
