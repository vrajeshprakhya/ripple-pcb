from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
sw_node = Net("SW")
vcc_5v = Net("VCC_5V")
vdd_sec = Net("VDD_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film_part = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# 1. Primary Power Supply (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_5v
u_buck[5] += NC  # EN floating defaults to enabled
u_buck[6] += NC  # BOOT not used in this basic config

# Feedback loop for TPS54302 to fix ERC unconnected pin 4
rfb_top = R_0805(value="100k")
rfb_bot = R_0805(value="10k")
vcc_5v += rfb_top[1]
rfb_top[2] += u_buck[4]
u_buck[4] += rfb_bot[1]
rfb_bot[2] += gnd_pri

c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_5v
c_buck_dec[2] += gnd_pri

# 2. Isolated DC/DC for Gate Driver
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vcc_5v
u_iso[2] += gnd_pri
u_iso[7] += vdd_sec
u_iso[6] += gnd_sec
u_iso[5] += gnd_sec # -VOUT tied to 0V

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_5v
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_5v # Enable high
u_drv[5] += vdd_sec
u_drv[8] += gnd_sec
u_drv[3] += gnd_sec
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

# Decoupling for Driver
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vcc_5v
c_drv_pri[2] += gnd_pri
c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# 4. Power Stage
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

# Low Side MOSFET
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node
q_ls[3] += gnd_pri

# High Side MOSFET
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vout
q_hs[3] += sw_node

# Gate Resistors
rg_ls = R_0805(value="10")
u_drv[6] += rg_ls[1]
rg_ls[2] += q_ls[1]

rg_hs = R_0805(value="10")
u_drv[4] += rg_hs[1]
rg_hs[2] += q_hs[1]

# Output Capacitor
c_out = C_film_part(value="1uF")
c_out[1] += vout
c_out[2] += gnd_pri

ERC()
