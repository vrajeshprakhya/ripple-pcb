from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_12v = Net("VDD_12V")
vdd_drv = Net("VDD_DRV")
vee_drv = Net("VEE_DRV")
sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Auxiliary Power (100V -> 12V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vdd_12v
u_buck[4] += vdd_12v # Simplified feedback for demo: usually a divider
u_buck[5] += NC
u_buck[6] += vdd_12v
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vdd_12v
c_buck_dec[2] += gnd_pri

# --- Isolated DC/DC for Driver Supply ---
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vdd_12v
u_iso[2] += gnd_pri
u_iso[7] += vdd_drv
u_iso[6] += gnd_sec
u_iso[5] += vee_drv

# --- Isolated Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_12v
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vdd_12v # Enable high
u_drv[3] += gnd_pri
u_drv[5] += vdd_drv
u_drv[8] += vee_drv
u_drv[1, 2, 7, 12, 13, 16] += NC

# Decoupling for driver
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vdd_12v
c_drv_pri[2] += gnd_pri
c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_drv
c_drv_sec[2] += gnd_sec

# --- Power Stage ---
# Boost Inductor
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

# Low Side MOSFET
qs1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qs1[2] += sw_node
qs1[3] += gnd_sec

# High Side MOSFET
qs2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qs2[2] += vout
qs2[3] += sw_node

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

# --- Gate Drive Networks (Turn-on/off control) ---
# Low Side Gate
r_on_ls = R_0805(value="10")
r_off_ls = R_0805(value="4.7k")
d_on_ls = D_SOD123()
d_off_ls = D_SOD123()

u_drv[6] += r_on_ls[1]
u_drv[6] += d_off_ls[1]
r_on_ls[2] += qs1[1]
d_on_ls[1] += qs1[1]
d_on_ls[2] += r_off_ls[2]
r_off_ls[1] += u_drv[6]
d_off_ls[2] += qs1[1]

# High Side Gate
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="4.7k")
d_on_hs = D_SOD123()
d_off_hs = D_SOD123()

u_drv[4] += r_on_hs[1]
u_drv[4] += d_off_hs[1]
r_on_hs[2] += qs2[1]
d_on_hs[1] += qs2[1]
d_on_hs[2] += r_off_hs[2]
r_off_hs[1] += u_drv[4]
d_off_hs[2] += qs2[1]

ERC()
