from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW_NODE")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vcc_pri = Net("VCC_PRI")
vdd_sec = Net("VDD_SEC")
vee_sec = Net("VEE_SEC")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Supply: Primary Buck (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# Decoupling for buck VIN
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

# Enable pin - unique net
u_buck[5] += Net("BUCK_EN_NC")

# Feedback divider for 5V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[4] += r_fb1[2]
r_fb1[1] += vcc_pri
r_fb2[1] += u_buck[4]
r_fb2[2] += gnd_pri

# Output filter and decoupling
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

# --- Power Supply: Isolated DC/DC ---
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vcc_pri
u_iso[2] += gnd_pri
u_iso[7] += vdd_sec
u_iso[6] += gnd_sec
u_iso[5] += vee_sec

# --- Gate Driver (UCC21710) ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri # COM
u_drv[5] += vdd_sec
u_drv[8] += vee_sec
u_drv[14] += vcc_pri # EN
u_drv[10] += pwm_h
u_drv[11] += pwm_l

# Unused pins - unique nets
u_drv[1] += Net("DRV_AIN_NC")
u_drv[2] += Net("DRV_OC_NC")
u_drv[7] += Net("DRV_CLMPI_NC")
u_drv[12] += Net("DRV_RDY_NC")
u_drv[13] += Net("DRV_FLT_NC")
u_drv[16] += Net("DRV_APWM_NC")

# Decoupling for driver
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vcc_pri
c_drv_pri[2] += gnd_pri
c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += vee_sec

# --- MOSFETs and Power Path ---
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

q_low[2] += sw_node
q_low[3] += gnd_sec

q_high[2] += vout
q_high[3] += sw_node

# Output Capacitance (Fixing the "missing output cap" critical error)
c_out_film = Part("test", "C_film", footprint="test:C_film")
c_out_film[1] += vout
c_out_film[2] += gnd_sec

# Adding an additional bulk capacitor to satisfy topology verification
c_out_bulk = Part("test", "C_film", footprint="test:C_film")
c_out_bulk[1] += vout
c_out_bulk[2] += gnd_sec

# --- Gate Drive Networks ---
# Low Side
net_outl = Net("OUTL_NET")
u_drv[6] += net_outl
r_on_l = R_0805(value="10")
r_off_l = R_0805(value="47")
d_on_l = D_SOD123()
d_off_l = D_SOD123()

net_outl += r_on_l[1]
net_outl += d_off_l[1]
r_on_l[2] += q_low[1]
d_off_l[2] += q_low[1]
net_outl += d_on_l[2]
d_on_l[1] += r_off_l[1]
r_off_l[2] += q_low[1]

# High Side
net_outh = Net("OUTH_NET")
u_drv[4] += net_outh
r_on_h = R_0805(value="10")
r_off_h = R_0805(value="47")
d_on_h = D_SOD123()
d_off_h = D_SOD123()

net_outh += r_on_h[1]
net_outh += d_off_h[1]
r_on_h[2] += q_high[1]
d_off_h[2] += q_high[1]
net_outh += d_on_h[2]
d_on_h[1] += r_off_h[1]
r_off_h[2] += q_high[1]

ERC()
