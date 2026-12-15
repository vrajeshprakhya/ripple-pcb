from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
sw_node = Net("SW_NODE")

# Power Rails
buck_sw_node = Net("BUCK_SW_NODE")
vcc_pri = Net("VCC_PRI") # Clean 12V supply
vdd_sec = Net("VDD_SEC") # Isolated +15V
vee_sec = Net("VEE_SEC") # Isolated -VOUT

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# 1. Primary Power Supply (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += buck_sw_node # Switching node

# Fix NC conflicts by giving each unused pin a unique net
u_buck[4] += Net("BUCK_FB_NC")
u_buck[5] += Net("BUCK_EN_NC")
u_buck[6] += Net("BUCK_BOOT_NC")

# Buck Output Filter (LC) to create VCC_PRI from buck_sw_node
l_buck_out = L_0805(value="10uH")
buck_sw_node += l_buck_out[1]
l_buck_out[2] += vcc_pri

c_vcc_filt = C_0805(value="10uF")
c_vcc_filt[1] += vcc_pri
c_vcc_filt[2] += gnd_pri

# Decoupling for Buck VIN
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# 2. Isolated DC/DC for Gate Driver
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += vcc_pri
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_sec
u_iso_pwr[6] += gnd_sec
u_iso_pwr[5] += vee_sec

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[5] += vdd_sec
u_drv[8] += vee_sec
u_drv[3] += gnd_sec
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_pri # Enable

# Fix NC conflicts for Driver
u_drv[1] += Net("DRV_AIN_NC")
u_drv[2] += Net("DRV_OC_NC")
u_drv[7] += Net("DRV_CLMPI_NC")
u_drv[12] += Net("DRV_RDY_NC")
u_drv[13] += Net("DRV_FLT_NC")
u_drv[16] += Net("DRV_APWM_NC")

c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vcc_pri
c_drv_pri[2] += gnd_pri
c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# 4. Power Stage
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_high[2] += vout
q_high[3] += sw_node

q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low[2] += sw_node
q_low[3] += gnd_sec

# 5. Gate Drive Circuits (Turn-on/off speed control)
def add_gate_drive(drv_pin, mos_gate_pin):
    r_on = R_0805(value="4.7k")
    r_off = R_0805(value="10k")
    d_on = D_SOD123() 
    d_off = D_SOD123() 
    
    node_drv = Net()
    drv_pin += node_drv
    
    node_gate = Net()
    mos_gate_pin += node_gate
    
    node_drv += r_on[1]
    r_on[2] += node_gate
    
    node_drv += r_off[1]
    r_off[2] += node_gate
    
    d_on[1] += node_gate
    d_on[2] += node_drv
    
    d_off[1] += node_drv
    d_off[2] += node_gate

add_gate_drive(u_drv[4], q_high[1])
add_gate_drive(u_drv[6], q_low[1])

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
