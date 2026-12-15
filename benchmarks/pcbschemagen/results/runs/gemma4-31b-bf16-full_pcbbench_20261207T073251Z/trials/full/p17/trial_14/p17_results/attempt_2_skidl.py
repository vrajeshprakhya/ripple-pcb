from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Power Rails
vdd_pri = Net("VDD_PRI")
gnd_pri = Net("GND_PRI")
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
vee_sec = Net("VEE_SEC")
sw_node = Net("SW")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Isolated Power Supply ---
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vdd_pri
iso_pwr[2] += gnd_pri
iso_pwr[7] += vdd_sec
iso_pwr[6] += gnd_sec
iso_pwr[5] += vee_sec

# Decoupling for DC/DC
c_iso_pri = C_0805(value="1uF")
c_iso_pri[1] += vdd_pri
c_iso_pri[2] += gnd_pri

c_iso_sec = C_0805(value="1uF")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri    # VCC
u_drv[9] += gnd_pri     # GND
u_drv[3] += gnd_pri     # COM
u_drv[10] += pwm_h      # IN+
u_drv[11] += pwm_l      # IN-
u_drv[14] += vdd_pri    # RST/EN

# Secondary Power
u_drv[5] += vdd_sec     # VDD
u_drv[8] += vee_sec     # VEE

# Fix for Topology Error: Assign unused pins to unique nets to avoid role conflicts
u_drv[1] += Net("NC1") # AIN (sense_plus)
u_drv[2] += Net("NC2") # OC (sense_minus)
u_drv[7] += Net("NC3") # CLMPI (sense_minus)
u_drv[12] += Net("NC4") # RDY
u_drv[13] += Net("NC5") # FLT
u_drv[16] += Net("NC6") # APWM

# Decoupling for Driver
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vdd_pri
c_drv_pri[2] += gnd_pri

c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# --- Power Stage (Half-Bridge) ---
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

qh[2] += vin       # Drain
qh[3] += sw_node   # Source

ql[2] += sw_node   # Drain
ql[3] += gnd_sec   # Source

# --- Gate Drive Networks (Turn-on/off separation) ---
# High Side
r_on_h = R_0805(value="10")
r_off_h = R_0805(value="4.7k")
d_on_h = D_SOD123()
d_off_h = D_SOD123()

u_drv[4] += r_on_h[1]
u_drv[4] += r_off_h[1]
r_on_h[2] += qh[1]
r_off_h[2] += qh[1]
d_on_h[1] += qh[1]
d_on_h[2] += u_drv[4]
d_off_h[1] += u_drv[4]
d_off_h[2] += qh[1]

# Low Side
r_on_l = R_0805(value="10")
r_off_l = R_0805(value="4.7k")
d_on_l = D_SOD123()
d_off_l = D_SOD123()

u_drv[6] += r_on_l[1]
u_drv[6] += r_off_l[1]
r_on_l[2] += ql[1]
r_off_l[2] += ql[1]
d_on_l[1] += ql[1]
d_on_l[2] += u_drv[6]
d_off_l[1] += u_drv[6]
d_off_l[2] += ql[1]

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="10uF")
c_out[1] += vout
c_out[2] += gnd_sec

# Input Bulk Cap
c_in = C_film(value="100uF")
c_in[1] += vin
c_in[2] += gnd_sec

ERC()
