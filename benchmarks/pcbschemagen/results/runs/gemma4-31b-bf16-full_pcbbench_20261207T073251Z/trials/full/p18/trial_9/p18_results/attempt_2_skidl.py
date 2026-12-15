from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Power Rails
vcc_pri = Net("VCC_PRI") 
gnd_pri = Net("GND_PRI")
vdd_sec = Net("VDD_SEC") 
gnd_sec = Net("GND_SEC") 

# Power Path Nets
sw_node = Net("SW_NODE")
buck_sw = Net("BUCK_SW")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Supply Section ---
# Buck regulator to create VCC_PRI (5V)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += buck_sw
u_buck[5] += Net("NC_BUCK_EN")
u_buck[6] += Net("NC_BUCK_BOOT")

# Buck Filter: SW -> L -> C -> VCC_PRI
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck[1] += buck_sw
l_buck[2] += vcc_pri

c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri

# Feedback Divider for Buck (Assuming 5V output, Vref=0.8V: R1=4.2k, R2=1k approx)
r_fb1 = R_0805(value="4.7k")
r_fb2 = R_0805(value="1k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Input Decoupling
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Isolated DC/DC for Gate Driver
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += vcc_pri
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_sec
u_iso_pwr[6] += gnd_sec
u_iso_pwr[5] += gnd_sec

# Decoupling for Isolated Supply
c_iso_sec = C_0805(value="1uF")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[14] += vcc_pri # Enable
u_drv[5] += vdd_sec
u_drv[8] += gnd_sec
u_drv[10] += pwm_h 
u_drv[11] += pwm_l 

# Mark unused pins as NC individually to avoid role conflicts
u_drv[1] += Net("NC_DRV1")
u_drv[2] += Net("NC_DRV2")
u_drv[7] += Net("NC_DRV7")
u_drv[12] += Net("NC_DRV12")
u_drv[13] += Net("NC_DRV13")
u_drv[16] += Net("NC_DRV16")

# Decoupling for Driver Primary
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vcc_pri
c_drv_pri[2] += gnd_pri

# --- Power Stage ---
# Input Inductor
l_in = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_in[1,2,3,4,5,6] += vin
l_in[7,8,9,10,11,12] += sw_node

# Low Side MOSFET
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node
q_ls[3] += gnd_pri

# High Side MOSFET
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vout
q_hs[3] += sw_node 

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_pri

# --- Gate Drive Networks ---
def create_gate_drive(drv_pin, mos_gate_pin):
    r_on = R_0805(value="4.7k")
    r_off = R_0805(value="10k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    drv_pin += r_off[1]
    
    r_on[2] += mos_gate_pin
    r_off[2] += mos_gate_pin
    
    # Diodes for speed control
    d_on[1] += r_on[1]
    d_on[2] += r_on[2]
    d_off[1] += r_off[2]
    d_off[2] += r_off[1]

create_gate_drive(u_drv[6], q_ls[1])
create_gate_drive(u_drv[4], q_hs[1])

ERC()
