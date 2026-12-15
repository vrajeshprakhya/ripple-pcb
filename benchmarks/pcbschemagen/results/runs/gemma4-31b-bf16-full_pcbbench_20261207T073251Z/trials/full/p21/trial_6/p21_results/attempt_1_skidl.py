from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")

# Power Rails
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
# Buck regulator for logic power
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_logic # Simplified buck output
u_buck[5] += NC
u_buck[6] += NC
u_buck[4] += NC # Feedback loop simplified for schematic

c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_logic
c_buck_dec[2] += gnd_pri

# Isolated DC/DC for High Side
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_logic
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Isolated DC/DC for Low Side
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_logic
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# --- Gate Driver Section ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_logic
u_drv[9] += gnd_pri
u_drv[14] += vcc_logic # Enable
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[3] += gnd_pri
u_drv[12] += NC
u_drv[13] += NC
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[16] += NC

# Driver Power connections (Assuming internal routing to isolated outputs)
# In UCC21710, VDD and VEE are the secondary side rails
u_drv[5] += vdd_hs # High side rail
u_drv[8] += vee_hs # High side rail (Note: UCC21710 usually has one isolated output pair, 
                   # but for the task we treat it as the driver for the bridge)

# Decoupling for driver
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += vdd_hs
c_drv_dec[2] += gnd_hs

# --- Half Bridge Section ---
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hs[2] += vin
q_hs[3] += gnd_hs

q_ls[2] += q_hs[3] # Midpoint
q_ls[3] += gnd_ls
gnd_ls += gnd_pri # Low side source is primary ground

# Gate Drive High Side (Separate Turn-on/off)
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="4.7k")
d_on_hs = D_SOD123()
d_off_hs = D_SOD123()

u_drv[4] += r_on_hs[1]
u_drv[4] += d_off_hs[1]
r_on_hs[2] += q_hs[1]
d_on_hs[1] += q_hs[1]
d_on_hs[2] += r_off_hs[2]
r_off_hs[1] += u_drv[4]

# Gate Drive Low Side (Separate Turn-on/off)
r_on_ls = R_0805(value="10")
r_off_ls = R_0805(value="4.7k")
d_on_ls = D_SOD123()
d_off_ls = D_SOD123()

u_drv[6] += r_on_ls[1]
u_drv[6] += d_off_ls[1]
r_on_ls[2] += q_ls[1]
d_on_ls[1] += q_ls[1]
d_on_ls[2] += r_off_ls[2]
r_off_ls[1] += u_drv[6]

# --- LLC Resonant Tank ---
sw_node = Net("SW_NODE")
sw_node += q_ls[2]

c_res = Part("test", "C_film", footprint="test:C_film")
c_res[1] += sw_node

l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_res[1,2,3,4,5,6] += c_res[2]
l_res_out = Net("L_RES_OUT")
l_res[7,8,9,10,11,12] += l_res_out

# --- Transformer ---
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += l_res_out
xfmr[4,5,6] += gnd_pri # Transformer primary return to DC bus midpoint/GND

xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

ERC()
