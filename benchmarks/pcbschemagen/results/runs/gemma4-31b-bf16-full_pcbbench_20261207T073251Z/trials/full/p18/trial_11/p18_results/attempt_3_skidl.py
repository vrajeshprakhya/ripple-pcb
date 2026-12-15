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

# --- Primary Power Supply (Buck TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
# Pins 5 (EN) and 6 (BOOT) left unconnected to avoid __NOCONNECT net conflicts

# Buck Filter
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
u_buck[2] += l_buck[1] 
l_buck[2] += vcc_pri

# Buck Feedback (Divider for ~5V)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Decoupling and Bulk Capacitance for Buck
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri
c_vcc_dec = C_0805(value="100nF")
c_vcc_dec[1] += vcc_pri
c_vcc_dec[2] += gnd_pri
c_vcc_bulk = C_0805(value="10uF")
c_vcc_bulk[1] += vcc_pri
c_vcc_bulk[2] += gnd_pri

# --- Isolated Supplies ---
# LS Supply
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_pri
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_sec_ls
iso_ls[5] += vee_ls
c_vdd_ls_dec = C_0805(value="100nF")
c_vdd_ls_dec[1] += vdd_ls
c_vdd_ls_dec[2] += gnd_sec_ls

# HS Supply
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_pri
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_sec_hs
iso_hs[5] += vee_hs
c_vdd_hs_dec = C_0805(value="100nF")
c_vdd_hs_dec[1] += vdd_hs
c_vdd_hs_dec[2] += gnd_sec_hs

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[14] += vcc_pri # Enable
u_drv[10] += pwm_h
u_drv[11] += pwm_l
# Pins 1, 2, 7, 12, 13, 16 left unconnected to avoid __NOCONNECT net conflicts

# Driver Power (Secondary)
u_drv[5] += vdd_ls 
u_drv[8] += vee_ls

# --- Power Stage ---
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
q_hs[3] += sw_node
gnd_sec_hs += sw_node

# --- Gate Resistor Networks ---
# LS Gate Drive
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

# HS Gate Drive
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
