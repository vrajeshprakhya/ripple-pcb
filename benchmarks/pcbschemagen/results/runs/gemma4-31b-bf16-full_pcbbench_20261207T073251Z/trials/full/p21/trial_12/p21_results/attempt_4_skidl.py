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
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[2] += vcc_logic 
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri
u_buck[6] += NC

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

c_buck = C_0805(value="100nF")
c_buck[1] += vcc_logic
c_buck[2] += gnd_pri

# --- Gate Driver Section ---
u_drv_hs = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv_hs[15] += vcc_logic
u_drv_hs[9] += gnd_pri
u_drv_hs[14] += vcc_logic
u_drv_hs[10] += pwm_h
u_drv_hs[11] += NC
u_drv_hs[5] += vdd_hs
u_drv_hs[8] += vee_hs
u_drv_hs[3] += gnd_hs
u_drv_hs[1,2,7,12,13,16] += NC
u_drv_hs[6] += NC # Mark OUTL as NC to satisfy ERC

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
u_drv_ls[6] += NC # Mark OUTL as NC to satisfy ERC

# --- MOSFETs and Gate Networks ---
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

midpoint = Net("MIDPOINT")

# High Side MOSFET
q_hs[1,2,3,4,5,6] += midpoint
q_hs[7] += gnd_hs
q_hs[9,10,11,12,13,14,15,16] += vin

# Low Side MOSFET
q_ls[1,2,3,4,5,6] += gnd_pri
q_ls[7] += gnd_ls
q_ls[9,10,11,12,13,14,15,16] += midpoint

# Gate Drive HS: Separate On/Off
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="4.7k")
d_off_hs = D_SOD123()
u_drv_hs[4] += r_on_hs[1]
u_drv_hs[4] += d_off_hs[1]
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
cr = Part("test", "C_film", footprint="test:C_film")
lr = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

xfmr_pri_1 = Net("XFMR_PRI_1")
xfmr_pri_2 = Net("XFMR_PRI_2")

midpoint += cr[1]
cr[2] += lr[1,2,3,4,5,6]
lr[7,8,9,10,11,12] += xfmr_pri_1

xfmr[1,2,3] += xfmr_pri_1
xfmr[4,5,6] += xfmr_pri_2
xfmr_pri_2 += midpoint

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
