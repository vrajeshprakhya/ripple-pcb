from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vcc_pri = Net("VCC_PRI")
vdd_sec = Net("VDD_SEC")
vee_sec = Net("VEE_SEC")
sw_node = Net("SW_NODE")
buck_sw = Net("BUCK_SW")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# 1. Primary Power Supply (Buck Regulator)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += buck_sw
u_buck[4] += vcc_pri # FB connected to output
u_buck[5] += Net("BUCK_EN") # Unique net instead of NC
u_buck[6] += Net("BUCK_BOOT") # Unique net instead of NC

# Buck Output Filter
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck[1] += buck_sw
l_buck[2] += vcc_pri

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri

c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri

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
u_drv[3] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_pri # Enable
u_drv[5] += vdd_sec
u_drv[8] += vee_sec
# Use unique nets for unused pins to avoid role conflicts
u_drv[1] += Net("DRV_AIN")
u_drv[2] += Net("DRV_OC")
u_drv[7] += Net("DRV_CLMPI")
u_drv[12] += Net("DRV_RDY")
u_drv[13] += Net("DRV_FLT")
u_drv[16] += Net("DRV_APWM")

# Decoupling for Driver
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

# MOSFETs
qs1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # Low side
qs2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") # High side

qs1[2] += sw_node
qs1[3] += gnd_sec

qs2[2] += vout
qs2[3] += sw_node

# 5. Gate Drive Networks (Separate On/Off speed)
def create_gate_network(driver_pin, mosfet_gate):
    r_on = R_0805(value="10")
    d_on = D_BAT165()
    r_off = R_0805(value="47")
    d_off = D_BAT165()
    
    # Driver output node
    node_drv = Net()
    driver_pin += node_drv
    
    # Turn-on path: Driver -> R_on -> Gate; D_off bypasses R_on
    node_drv += r_on[1]
    r_on[2] += mosfet_gate
    
    # Turn-off path: Driver -> R_off -> Gate; D_on bypasses R_off
    node_drv += r_off[1]
    r_off[2] += mosfet_gate
    
    # Anti-parallel diodes for speed control
    # D_off allows fast discharge (turn-off)
    node_drv += d_off[1]
    d_off[2] += mosfet_gate
    
    # D_on allows fast charge (turn-on)
    node_drv += d_on[1]
    d_on[2] += mosfet_gate

create_gate_network(u_drv[6], qs1[1]) # OUTL -> QS1
create_gate_network(u_drv[4], qs2[1]) # OUTH -> QS2

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
