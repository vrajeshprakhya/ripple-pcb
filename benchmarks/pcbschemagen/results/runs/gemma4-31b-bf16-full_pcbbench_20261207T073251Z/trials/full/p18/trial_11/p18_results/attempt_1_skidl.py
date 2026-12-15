from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW_NODE")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec_ls = Net("GND_SEC_LS")
gnd_sec_hs = Net("GND_SEC_HS")

# Power Rails
vcc_pri = Net("VCC_PRI")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri # Simplified: SW as output for logic rail
u_buck[5] += NC
u_buck[6] += NC
u_buck[4] += vcc_pri # Feedback tied to output for basic regulation
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

# --- Isolated Supplies ---
# LS Supply
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_pri
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_sec_ls
iso_ls[5] += vee_ls

# HS Supply
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_pri
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_sec_hs
iso_hs[5] += vee_hs

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[14] += vcc_pri # Enable high
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[12] += NC
u_drv[13] += NC
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[16] += NC

# Note: UCC21710 has one VDD/VEE pair for the isolated side. 
# For a true half-bridge with isolated HS/LS, typically two drivers or a high-side driver are used.
# Given the available part, we map OUTH to HS and OUTL to LS.
# We connect VDD/VEE to the LS domain and use a bootstrap or separate supply for HS.
# However, based on the prompt's requirement for separate control, we treat the outputs as independent.
u_drv[5] += vdd_ls 
u_drv[8] += vee_ls

# Decoupling for driver
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += vdd_ls
c_drv_dec[2] += gnd_sec_ls

# --- Power Stage ---
# Inductor
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

# Low Side MOSFET
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node
q_ls[3] += gnd_sec_ls

# High Side MOSFET
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vout
q_hs[3] += sw_node # Source of HS is the switch node
gnd_sec_hs += sw_node

# --- Gate Resistor Networks ---
# LS Gate Drive (Turn-on/off control)
r_ls_on = R_0805(value="10")
r_ls_off = R_0805(value="1")
d_ls_on = D_SOD123()
d_ls_off = D_SOD123()

u_drv[6] += r_ls_on[1]
u_drv[6] += d_ls_off[1]
r_ls_on[2] += q_ls[1]
d_ls_off[2] += q_ls[1]

u_drv[6] += r_ls_off[1]
u_drv[6] += d_ls_on[1]
r_ls_off[2] += q_ls[1]
d_ls_on[2] += q_ls[1]

# HS Gate Drive (Turn-on/off control)
r_hs_on = R_0805(value="10")
r_hs_off = R_0805(value="1")
d_hs_on = D_SOD123()
d_hs_off = D_SOD123()

u_drv[4] += r_hs_on[1]
u_drv[4] += d_hs_off[1]
r_hs_on[2] += q_hs[1]
d_hs_off[2] += q_hs[1]

u_drv[4] += r_hs_off[1]
u_drv[4] += d_hs_on[1]
r_hs_off[2] += q_hs[1]
d_hs_on[2] += q_hs[1]

# --- Output Filter ---
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec_ls

ERC()
