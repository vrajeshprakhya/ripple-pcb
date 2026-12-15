from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW_NODE")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Power Rails
vcc_12v = Net("VCC_12V")
vdd_sec = Net("VDD_SEC")
vee_sec = Net("VEE_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Auxiliary Power Supply (100V -> 12V)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_12v
u_buck[4] += vcc_12v # Simplified feedback
u_buck[5] += NC
u_buck[6] += NC

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri
c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vcc_12v
c_buck_out[2] += gnd_pri

# 2. Isolated DC/DC for Gate Driver
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += vcc_12v
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_sec
u_iso_pwr[6] += gnd_sec
u_iso_pwr[5] += vee_sec

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_12v
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_12v # Enable
u_drv[3] += gnd_pri
u_drv[5] += vdd_sec
u_drv[8] += vee_sec
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

# Decoupling
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vcc_12v
c_drv_pri[2] += gnd_pri
c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# 4. Power Stage
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low[2] += sw_node
q_low[3] += gnd_sec

q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_high[2] += vout
q_high[3] += sw_node

# 5. Gate Drive Circuits (Separate On/Off speed)
# Low Side Gate
r_low_on = R_0805(value="10")
r_low_off = R_0805(value="47")
d_low_on = D_SOD123()
d_low_off = D_SOD123()

u_drv[6] += r_low_on[1]
r_low_on[2] += d_low_on[1]
d_low_on[2] += q_low[1]

u_drv[6] += d_low_off[1]
d_low_off[2] += r_low_off[1]
r_low_off[2] += q_low[1]

# High Side Gate
r_high_on = R_0805(value="10")
r_high_off = R_0805(value="47")
d_high_on = D_SOD123()
d_high_off = D_SOD123()

u_drv[4] += r_high_on[1]
r_high_on[2] += d_high_on[1]
d_high_on[2] += q_high[1]

u_drv[4] += d_high_off[1]
d_high_off[2] += r_high_off[1]
r_high_off[2] += q_high[1]

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
