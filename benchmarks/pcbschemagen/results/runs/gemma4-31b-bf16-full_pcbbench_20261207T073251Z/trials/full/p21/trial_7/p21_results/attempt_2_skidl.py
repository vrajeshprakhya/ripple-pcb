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

vcc_pri = Net("VCC_PRI")
vdd_drv = Net("VDD_DRV")
vee_drv = Net("VEE_DRV")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Power Supply Section ---
# Buck regulator for primary logic
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri
u_buck[4] += vcc_pri 
u_buck[5] += NC
u_buck[6] += vcc_pri 
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

# Isolated DC/DC for gate drivers
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += vcc_pri
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_drv
u_iso_pwr[6] += gnd_ls 
u_iso_pwr[5] += vee_drv

# --- Gate Driver Section ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_pri 
u_drv[5] += vdd_drv
u_drv[8] += vee_drv
u_drv[3] += gnd_ls 
u_drv[2] += NC
u_drv[1] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += vdd_drv
c_drv_dec[2] += gnd_ls

# --- Half-Bridge Section ---
q_hi = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_lo = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

sw_node = Net("SW_NODE")

# High-side MOSFET connections
q_hi[9,10,11,12,13,14,15,16] += vin
q_hi[1,2,3,4,5,6] += sw_node
q_hi[7] += gnd_hs 

# Low-side MOSFET connections
q_lo[9,10,11,12,13,14,15,16] += sw_node
q_lo[1,2,3,4,5,6] += gnd_pri
q_lo[7] += gnd_ls 

# Gate Drive Networks (Turn-on/off separate)
# High Side Gate
r_on_h = R_0805(value="10")
r_off_h = R_0805(value="47")
d_on_h = D_BAT165()
d_off_h = D_BAT165()

u_drv[4] += r_on_h[1]
u_drv[4] += d_off_h[1]
r_on_h[2] += q_hi[8]
d_off_h[2] += q_hi[8]

u_drv[4] += r_off_h[1]
u_drv[4] += d_on_h[1]
r_off_h[2] += q_hi[8]
d_on_h[2] += q_hi[8]

# Low Side Gate
r_on_l = R_0805(value="10")
r_off_l = R_0805(value="47")
d_on_l = D_BAT165()
d_off_l = D_BAT165()

u_drv[6] += r_on_l[1]
u_drv[6] += d_off_l[1]
r_on_l[2] += q_lo[8]
d_off_l[2] += q_lo[8]

u_drv[6] += r_off_l[1]
u_drv[6] += d_on_l[1]
r_off_l[2] += q_lo[8]
d_on_l[2] += q_lo[8]

# --- LLC Resonant Tank ---
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

# Path: SW_NODE -> C_res -> L_res -> Xfmr_Pri1
sw_node += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += xfmr[1,2,3]

# Xfmr_Pri2 connects to DC bus midpoint (SW_NODE)
xfmr[4,5,6] += sw_node

# Secondary Output
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

ERC()
