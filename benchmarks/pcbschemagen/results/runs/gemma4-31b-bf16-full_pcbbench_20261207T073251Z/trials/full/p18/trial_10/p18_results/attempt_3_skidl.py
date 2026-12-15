from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Power Rails
vdd_12v = Net("VDD_12V")
vdd_sec = Net("VDD_SEC")
vee_sec = Net("VEE_SEC")
sw_node = Net("SW_NODE")
buck_sw = Net("BUCK_SW")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Side Power (Buck Converter) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += buck_sw

# Explicitly handle unused pins with unique nets to avoid __NOCONNECT role conflicts
u_buck[5] += Net("NC_BUCK_EN") 
u_buck[6] += Net("NC_BUCK_BOOT")

# Buck Output Filter
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck[1] += buck_sw
l_buck[2] += vdd_12v

# Output capacitor for the buck converter
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_12v
c_buck_out[2] += gnd_pri

# Buck Feedback Divider
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="4.7k")
vdd_12v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Decoupling for Buck VIN
c_buck_vin = C_0805(value="100nF")
c_buck_vin[1] += vin
c_buck_vin[2] += gnd_pri

# --- Isolated DC/DC for Driver ---
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vdd_12v
u_iso[2] += gnd_pri
u_iso[7] += vdd_sec
u_iso[6] += gnd_sec
u_iso[5] += vee_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_12v    # VCC
u_drv[9] += gnd_pri     # GND
u_drv[5] += vdd_sec     # VDD
u_drv[8] += vee_sec     # VEE
u_drv[3] += gnd_sec     # COM
u_drv[10] += pwm_h      # IN+
u_drv[11] += pwm_l      # IN-
u_drv[14] += vdd_12v    # RST/EN

# Handle unused driver pins with unique nets
u_drv[1] += Net("NC_DRV_AIN")
u_drv[2] += Net("NC_DRV_OC")
u_drv[7] += Net("NC_DRV_CLMPI")
u_drv[12] += Net("NC_DRV_RDY")
u_drv[13] += Net("NC_DRV_FLT")
u_drv[16] += Net("NC_DRV_APWM")

c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vdd_12v
c_drv_pri[2] += gnd_pri
c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# --- Power Stage ---
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node
q_ls[3] += gnd_sec

q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vout
q_hs[3] += sw_node

# --- Gate Drive Networks ---
def add_gate_drive(drv_pin, mos_gate_pin):
    r_on = R_0805(value="10k")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    drv_pin += d_off[1]
    drv_pin += r_off[1]
    drv_pin += d_on[1]
    
    r_on[2] += d_on[2]
    r_on[2] += mos_gate_pin
    
    r_off[2] += d_off[2]
    r_off[2] += mos_gate_pin

add_gate_drive(u_drv[4], q_hs[1])
add_gate_drive(u_drv[6], q_ls[1])

c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
