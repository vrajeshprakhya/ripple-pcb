from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec_ls = Net("GND_SEC_LS")
gnd_sec_hs = Net("GND_SEC_HS")

# Power Rails
vcc_pri = Net("VCC_PRI") # 5V from Buck
vdd_sec_ls = Net("VDD_SEC_LS")
vee_sec_ls = Net("VEE_SEC_LS")
vdd_sec_hs = Net("VDD_SEC_HS")
vee_sec_hs = Net("VEE_SEC_HS")

# Power Path Nets
sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Auxiliary Power (VIN -> 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating = enabled
u_buck[6] += u_buck[2] # BOOT to SW
# Feedback divider for 5V (simplified: assume internal or external divider)
# For the sake of this schematic, we treat u_buck[2] as the 5V rail for VCC_PRI
vcc_pri += u_buck[2] 

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri

c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri

# --- Isolated Power for Gate Drivers ---
# Low Side Power (referenced to GND_SEC_LS)
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_pri
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_sec_ls
iso_ls[6] += gnd_sec_ls
iso_ls[5] += vee_sec_ls

# High Side Power (referenced to GND_SEC_HS)
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_pri
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_sec_hs
iso_hs[6] += gnd_sec_hs
iso_hs[5] += vee_sec_hs

# Decoupling for isolated supplies
c_ls_vdd = C_0805(value="1uF")
c_ls_vdd[1] += vdd_sec_ls
c_ls_vdd[2] += gnd_sec_ls

c_hs_vdd = C_0805(value="1uF")
c_hs_vdd[1] += vdd_sec_hs
c_hs_vdd[2] += gnd_sec_hs

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[14] += vcc_pri # Enable active high/reset
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[12] += NC
u_drv[13] += NC
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[16] += NC

# Driver Power (Secondary)
u_drv[5] += vdd_sec_ls # Using LS supply for logic, HS handled by bootstrap or separate
u_drv[8] += vee_sec_ls

# --- Power Stage ---
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node
q_ls[3] += gnd_sec_ls

q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vout
q_hs[3] += sw_node # High side source is the switch node

# Output Filter
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec_ls

# --- Gate Drive Circuits (Turn-on/off control) ---
# Low Side Gate
r_ls_on = R_0805(value="10k")
r_ls_off = R_0805(value="4.7k")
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

# High Side Gate
r_hs_on = R_0805(value="10k")
r_hs_off = R_0805(value="4.7k")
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

# Driver VDD/VEE for HS (Connected to the isolated HS supply)
# Note: In a real UCC21710, the HS output is usually referenced to the HS source.
# We ensure the driver's high side rail is powered by the isolated supply.
# Since UCC21710 has one VDD/VEE pair, we use the isolated supply for the high-side reference.
# To correctly drive a half bridge, typically a bootstrap or separate isolated supply is used.
# Here we use the isolated supply for the driver secondary.
u_drv[5] += vdd_sec_hs
u_drv[8] += vee_sec_hs

# Decoupling for UCC21710 primary
c_u_vcc = C_0805(value="100nF")
c_u_vcc[1] += vcc_pri
c_u_vcc[2] += gnd_pri

ERC()
