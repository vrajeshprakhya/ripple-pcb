from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1") 

# Power Rails
vcc_pri = Net("VCC_PRI")
vdd_hs = Net("VDD_HS")
gnd_hs = Net("GND_HS")
vee_hs = Net("VEE_HS")
vdd_ls = Net("VDD_LS")
gnd_ls = Net("GND_LS")
vee_ls = Net("VEE_LS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Stage ---
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H") # High Side
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H") # Low Side

# Q1: Drain (9-16) to VIN, Source (1-6) to VSW_1
for p in range(9, 17): q1[p] += vin
for p in range(1, 7): q1[p] += vsw_1

# Q2: Drain (9-16) to VSW_1, Source (1-6) to GND_PRI
for p in range(9, 17): q2[p] += vsw_1
for p in range(1, 7): q2[p] += gnd_pri

# LLC Resonant Tank
cr = Part("test", "C_film", footprint="test:C_film")
lr = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

vsw_1 += cr[1]
cr[2] += lr[1]
for p in range(1, 7): lr[p] += cr[2]
for p in range(7, 13): lr[p] += xfmr[1]
for p in range(1, 4): xfmr[p] += lr[7]
for p in range(4, 7): xfmr[p] += gnd_pri

# --- Gate Driver ---
u_drv_h = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv_h[15] += vcc_pri
u_drv_h[9] += gnd_pri
u_drv_h[10] += pwm_h
u_drv_h[14] += vcc_pri 
u_drv_h[1] += NC
u_drv_h[2] += NC
u_drv_h[7] += NC
u_drv_h[12] += NC
u_drv_h[13] += NC
u_drv_h[16] += NC
u_drv_h[5] += vdd_hs
u_drv_h[8] += vee_hs
u_drv_h[3] += gnd_hs

u_drv_l = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv_l[15] += vcc_pri
u_drv_l[9] += gnd_pri
u_drv_l[10] += pwm_l
u_drv_l[14] += vcc_pri 
u_drv_l[1] += NC
u_drv_l[2] += NC
u_drv_l[7] += NC
u_drv_l[11] += NC
u_drv_l[12] += NC
u_drv_l[13] += NC
u_drv_l[16] += NC
u_drv_l[5] += vdd_ls
u_drv_l[8] += vee_ls
u_drv_l[3] += gnd_ls

# --- Gate Drive Networks ---
def add_gate_drive(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    drv_pin += d_off[1]
    r_on[2] += mos_gate
    d_off[2] += mos_gate
    
    drv_pin += r_off[1]
    d_on[1] += mos_gate
    r_off[2] += mos_gate
    d_on[2] += drv_pin

add_gate_drive(u_drv_h[4], q1[8])
add_gate_drive(u_drv_l[4], q2[8])

# Kelvin Source connections
u_drv_h[3] += q1[7]
u_drv_l[3] += q2[7]

# --- Isolated Power Supplies ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri
u_buck[4] += vcc_pri
u_buck[5] += NC
u_buck[6] += vcc_pri

iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_pri
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_pri
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# Decoupling
c1 = C_0805(value="100nF")
c1[1] += vcc_pri
c1[2] += gnd_pri

c2 = C_0805(value="100nF")
c2[1] += vdd_hs
c2[2] += gnd_hs

c3 = C_0805(value="100nF")
c3[1] += vdd_ls
c3[2] += gnd_ls

ERC()
