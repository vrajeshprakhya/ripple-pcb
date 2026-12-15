from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")
vdd_drv = Net("VDD_DRV")
vee_drv = Net("VEE_DRV")
gnd_drv = Net("GND_DRV")
vsw_1 = Net("VSW_1") 
vsw_2 = Net("VSW_2") 
sw_node = Net("SW_NODE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SCH = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# 1. Power Supply for Gate Driver
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[6] += Net("BOOT") 
u_buck[2] += vcc_pri 

# FB divider for TPS54302 to avoid floating pin
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vcc_pri
u_iso[2] += gnd_pri
u_iso[7] += vdd_drv
u_iso[6] += gnd_drv
u_iso[5] += vee_drv

# 2. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_pri 
u_drv[5] += vdd_drv
u_drv[8] += vee_drv
u_drv[3] += gnd_drv
u_drv[1] += NC # AIN
u_drv[2] += NC # OC
u_drv[7] += NC # CLMPI
u_drv[12] += NC # RDY
u_drv[13] += NC # FLT
u_drv[16] += NC # APWM

c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += vdd_drv
c_drv_dec[2] += gnd_drv

# 3. Half-Bridge MOSFETs
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_high[2] += vin
q_high[3] += sw_node

q_low[2] += sw_node
q_low[3] += gnd_drv

# Gate Drive with separate Turn-on/off resistors
# High Side: r_on path (R+D), r_off path (R)
r_on_h = R_0805(value="10")
d_on_h = D_SCH()
r_off_h = R_0805(value="47k")

u_drv[4] += r_on_h[1]
r_on_h[2] += d_on_h[1]
d_on_h[2] += q_high[1]

u_drv[4] += r_off_h[1]
r_off_h[2] += q_high[1]

# Low Side
r_on_l = R_0805(value="10")
d_on_l = D_SCH()
r_off_l = R_0805(value="47k")

u_drv[6] += r_on_l[1]
r_on_l[2] += d_on_l[1]
d_on_l[2] += q_low[1]

u_drv[6] += r_off_l[1]
r_off_l[2] += q_low[1]

# 4. LLC Resonant Tank
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")

sw_node += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += vsw_1

# Transformer
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += vsw_1
xfmr[4,5,6] += vsw_2
# Mark secondary pins NC to satisfy ERC
xfmr[7,8,9,10,11,12] += NC

# Midpoint connection for LLC
c_mid_1 = C_0805(value="10uF")
c_mid_2 = C_0805(value="10uF")
vin += c_mid_1[1]
c_mid_1[2] += vsw_2
vsw_2 += c_mid_2[1]
c_mid_2[2] += gnd_pri

ERC()
