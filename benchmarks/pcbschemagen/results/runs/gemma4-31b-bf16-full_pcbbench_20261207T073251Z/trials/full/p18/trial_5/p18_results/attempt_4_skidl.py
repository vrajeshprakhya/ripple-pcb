from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_12v = Net("VDD_12V")
sw_buck = Net("SW_BUCK")
fb_buck = Net("FB_BUCK")
vdd_drv = Net("VDD_DRV")
vee_drv = Net("VEE_DRV")
sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Auxiliary Power (100V -> 12V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin        # VIN
u_buck[1] += gnd_pri    # GND
u_buck[2] += sw_buck    # SW
u_buck[4] += fb_buck    # FB
u_buck[5] += Net("NC_BUCK_EN") 
u_buck[6] += Net("BOOT_BUCK")

# Buck Input Decoupling (Required by ERC)
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Buck Bootstrap Cap
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += sw_buck

# Buck Output Filter
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck[1] += sw_buck
l_buck[2] += vdd_12v

# Buck Output Capacitor (Explicitly tied to vdd_12v and gnd_pri)
c_out_buck = C_0805(value="10uF")
c_out_buck[1] += vdd_12v
c_out_buck[2] += gnd_pri

# Buck Feedback Divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_12v += r_fb1[1]
r_fb1[2] += fb_buck
fb_buck += r_fb2[1]
r_fb2[2] += gnd_pri

# Buck VDD Decoupling
c_vdd_dec = C_0805(value="100nF")
c_vdd_dec[1] += vdd_12v
c_vdd_dec[2] += gnd_pri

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
u_drv[14] += vdd_12v # Enable
u_drv[3] += gnd_pri
u_drv[5] += vdd_drv
u_drv[8] += vee_drv

# Unique nets for unused pins to avoid role conflicts
u_drv[1] += Net("NC_DRV_1")
u_drv[2] += Net("NC_DRV_2")
u_drv[7] += Net("NC_DRV_7")
u_drv[12] += Net("NC_DRV_12")
u_drv[13] += Net("NC_DRV_13")
u_drv[16] += Net("NC_DRV_16")

# Driver Decoupling
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vdd_12v
c_drv_pri[2] += gnd_pri
c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_drv
c_drv_sec[2] += gnd_sec

# --- Power Stage ---
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

qs1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qs1[2] += sw_node
qs1[3] += gnd_sec

qs2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qs2[2] += vout
qs2[3] += sw_node

c_out_main = Part("test", "C_film", footprint="test:C_film")
c_out_main[1] += vout
c_out_main[2] += gnd_sec

# --- Gate Drive Networks ---
# Low Side Gate (QS1)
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

# High Side Gate (QS2)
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
