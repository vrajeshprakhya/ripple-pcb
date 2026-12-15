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

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# 1. Primary Power Supply (Buck Regulator)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri # Simplified: using SW as output for logic rail
u_buck[4] += vcc_pri # Feedback loop simplified for schematic
u_buck[5] += NC
u_buck[6] += NC
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri
c_buck_out = C_0805(value="100nF")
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
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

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
    # Turn-on path
    r_on = R_0805(value="10")
    d_on = D_BAT165()
    # Turn-off path
    r_off = R_0805(value="47")
    d_off = D_BAT165()
    
    # Driver to resistors
    driver_pin += r_on[1]
    driver_pin += d_off[1]
    
    # Resistors to Gate
    r_on[2] += mosfet_gate
    d_on[2] += mosfet_gate
    
    r_off[1] += driver_pin
    d_off[2] += mosfet_gate
    r_off[2] += mosfet_gate
    d_on[1] += driver_pin

create_gate_network(u_drv[6], qs1[1]) # OUTL -> QS1
create_gate_network(u_drv[4], qs2[1]) # OUTH -> QS2

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
