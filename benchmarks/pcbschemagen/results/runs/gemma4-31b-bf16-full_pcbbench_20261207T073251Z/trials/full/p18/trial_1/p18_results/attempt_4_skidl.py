from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI") 
vdd_sec = Net("VDD_SEC") 
vee_sec = Net("VEE_SEC") 

# Power Stage Nets
sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Components ---

# Power Inductor
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
vin += l_boost[1,2,3,4,5,6]
sw_node += l_boost[7,8,9,10,11,12]

# MOSFETs
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-side: Source to SW_NODE, Drain to VOUT
q_high[3] += sw_node
q_high[2] += vout

# Low-side: Drain to SW_NODE, Source to GND_SEC
q_low[2] += sw_node
q_low[3] += gnd_sec

# Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri    # VCC
u_drv[9] += gnd_pri      # GND
u_drv[3] += gnd_pri      # COM
u_drv[14] += vdd_pri     # EN
u_drv[10] += pwm_h      # IN+
u_drv[11] += pwm_l      # IN-
u_drv[5] += vdd_sec     # VDD
u_drv[8] += vee_sec     # VEE

# Isolated DC/DC for Driver Supply
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vin         # +VIN
u_iso[2] += gnd_pri     # -VIN
u_iso[7] += vdd_sec     # +VOUT
u_iso[6] += gnd_sec     # 0V
u_iso[5] += vee_sec     # -VOUT

# Gate Drive Circuitry
# High Side
rg_h_on = R_0805(value="10")
rg_h_off = R_0805(value="4.7k")
dg_h_off = D_SOD123()
u_drv[4] += rg_h_on[1]
rg_h_on[2] += q_high[1]
u_drv[4] += dg_h_off[1]
dg_h_off[2] += rg_h_off[1]
rg_h_off[2] += q_high[1]

# Low Side
rg_l_on = R_0805(value="10")
rg_l_off = R_0805(value="4.7k")
dg_l_off = D_SOD123()
u_drv[6] += rg_l_on[1]
rg_l_on[2] += q_low[1]
u_drv[6] += dg_l_off[1]
dg_l_off[2] += rg_l_off[1]
rg_l_off[2] += q_low[1]

# --- Decoupling ---
# Primary VCC decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

# Primary DC/DC input decoupling
c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vin
c_iso_pri[2] += gnd_pri

# Secondary VDD/VEE decoupling
c_sec_vdd = C_0805(value="100nF")
c_sec_vdd[1] += vdd_sec
c_sec_vdd[2] += gnd_sec

c_sec_vee = C_0805(value="100nF")
c_sec_vee[1] += gnd_sec
c_sec_vee[2] += vee_sec

# Output Filter Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

# Input Filter Capacitor (Added to satisfy "VOUT='VIN' to GND_SEC" requirement)
c_in_filter = Part("test", "C_film", footprint="test:C_film")
c_in_filter[1] += vin
c_in_filter[2] += gnd_sec

# --- Pin Handling ---
u_drv[1] += Net("NC_AIN")
u_drv[2] += Net("NC_OC")
u_drv[7] += Net("NC_CLMPI")
u_drv[12] += Net("NC_RDY")
u_drv[13] += Net("NC_FLT")
u_drv[16] += Net("NC_APWM")

ERC()
