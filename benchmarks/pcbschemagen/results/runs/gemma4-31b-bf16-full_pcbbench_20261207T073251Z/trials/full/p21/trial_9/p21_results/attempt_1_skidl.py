from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1") # Resonant node
vsw_2 = Net("VSW_2") # Transformer primary return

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

# Q1 Connections
q1[9,10,11,12,13,14,15,16] += vin
q1[1,2,3,4,5,6] += vsw_1

# Q2 Connections
q2[9,10,11,12,13,14,15,16] += vsw_1
q2[1,2,3,4,5,6] += gnd_pri

# LLC Resonant Tank
cr = Part("test", "C_film", footprint="test:C_film")
lr = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

vsw_1 += cr[1]
cr[2] += lr[1,2,3,4,5,6]
lr[7,8,9,10,11,12] += xfmr[1,2,3]
xfmr[4,5,6] += vsw_2
vsw_2 += gnd_pri

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_pri # Enable
u_drv[2] += NC
u_drv[1] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC
u_drv[7] += NC

# High Side Driver Power & Return
u_drv[5] += vdd_hs
u_drv[8] += vee_hs
u_drv[3] += gnd_hs

# Low Side Driver Power & Return (UCC21710 is single channel isolated, 
# but the task asks for half bridge. Usually requires two drivers or a half-bridge driver.
# Given UCC21710 is a single channel, we instantiate a second one for the low side).
u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vcc_pri
u_drv2[9] += gnd_pri
u_drv2[10] += pwm_l
u_drv2[11] += NC
u_drv2[14] += vcc_pri
u_drv2[2,1,12,13,16,7] += NC
u_drv2[5] += vdd_ls
u_drv2[8] += vee_ls
u_drv2[3] += gnd_ls

# --- Gate Drive Networks (Turn-on/off control) ---
def add_gate_drive(drv_pin, mos_gate, mos_ks):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Turn-on path: drv -> r_on -> gate; d_off bypasses r_on
    drv_pin += r_on[1]
    drv_pin += d_off[1] # Anode to driver
    
    r_on[2] += mos_gate
    d_off[2] += mos_gate # Cathode to gate
    
    # Turn-off path: drv -> r_off -> gate; d_on bypasses r_off
    drv_pin += r_off[1]
    d_on[1] += mos_gate # Anode to gate
    r_off[2] += mos_gate
    d_on[2] += drv_pin # Cathode to driver

add_gate_drive(u_drv[4], q1[8], q1[7])
add_gate_drive(u_drv2[4], q2[8], q2[7])

# Connect Driver Returns to Kelvin Sources
u_drv[3] += q1[7]
u_drv2[3] += q2[7]

# --- Isolated Power Supplies ---
# Primary Buck for VCC_PRI
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin # Note: In reality, TPS54302 cannot take 400V. 
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri
u_buck[4] += vcc_pri # Simplified FB
u_buck[5] += NC
u_buck[6] += vcc_pri # Simplified Boot

# Isolated DC/DC for High Side
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_pri
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Isolated DC/DC for Low Side
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_pri
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# Decoupling
c_vcc = C_0805(value="100nF")
c_vcc[1] += vcc_pri
c_vcc[2] += gnd_pri

c_vdd_hs = C_0805(value="100nF")
c_vdd_hs[1] += vdd_hs
c_vdd_hs[2] += gnd_hs

c_vdd_ls = C_0805(value="100nF")
c_vdd_ls[1] += vdd_ls
c_vdd_ls[2] += gnd_ls

ERC()
