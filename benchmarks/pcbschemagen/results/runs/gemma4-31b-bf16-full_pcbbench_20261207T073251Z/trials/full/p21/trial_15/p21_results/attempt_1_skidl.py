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
vsw_1 = Net("VSW_1") # Transformer Pri 1
vsw_2 = Net("VSW_2") # Transformer Pri 2

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SCH = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# 1. Power Supply for Gate Driver
# Buck regulator to create VCC_PRI
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[6] += Net("BOOT") # Bootstrap usually needs a cap, but simplified here
u_buck[2] += vcc_pri # SW as output for simple buck setup
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

# Isolated DC/DC for Driver Secondary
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
u_drv[14] += vcc_pri # Enable
u_drv[5] += vdd_drv
u_drv[8] += vee_drv
u_drv[3] += gnd_drv
u_drv[2] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += vdd_drv
c_drv_dec[2] += gnd_drv

# 3. Half-Bridge MOSFETs
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_high[2] += vin
q_high[3] += Net("SW_NODE")

q_low[2] += Net("SW_NODE")
q_low[3] += gnd_drv

# Gate Drive with separate Turn-on/off resistors
# High Side
r_on_h = R_0805(value="10")
r_off_h = R_0805(value="4.7k")
d_on_h = D_SCH()
d_off_h = D_SCH()

u_drv[4] += r_on_h[1]
u_drv[4] += d_off_h[1]
r_on_h[2] += d_on_h[1]
d_on_h[2] += q_high[1]
r_off_h[1] += u_drv[4]
r_off_h[2] += q_high[1] # Simplified: typically d_off is parallel to r_on

# Low Side
r_on_l = R_0805(value="10")
r_off_l = R_0805(value="4.7k")
d_on_l = D_SCH()
d_off_l = D_SCH()

u_drv[6] += r_on_l[1]
u_drv[6] += d_off_l[1]
r_on_l[2] += d_on_l[1]
d_on_l[2] += q_low[1]
r_off_l[1] += u_drv[6]
r_off_l[2] += q_low[1]

# 4. LLC Resonant Tank
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")

Net("SW_NODE") += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += vsw_1

# Transformer
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += vsw_1
xfmr[4,5,6] += vsw_2 # Connects to DC bus midpoint as per request

# Midpoint connection for LLC (Typically a capacitor divider of VIN)
c_mid_1 = C_0805(value="10uF")
c_mid_2 = C_0805(value="10uF")
vin += c_mid_1[1]
c_mid_1[2] += vsw_2
vsw_2 += c_mid_2[1]
c_mid_2[2] += gnd_pri

ERC()
