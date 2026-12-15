from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Power Rails
vcc_12v = Net("VCC_12V")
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
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += buck_sw

# Buck Output Filter
l_buck = L_0805(value="10uH")
l_buck[1] += buck_sw
l_buck[2] += vcc_12v

c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vcc_12v
c_buck_out[2] += gnd_pri

# Feedback Divider: VCC_12V -> R_fb1 -> FB -> R_fb2 -> GND
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="10k")
vcc_12v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Handle NC pins individually
u_buck[5] += Net("NC_BUCK_EN")
u_buck[6] += Net("NC_BUCK_BOOT")

# Input Decoupling
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri

# --- Isolated Power Supply ---
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vcc_12v
u_iso[2] += gnd_pri
u_iso[7] += vdd_sec
u_iso[6] += gnd_sec
u_iso[5] += gnd_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_12v
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[14] += vcc_12v 
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[5] += vdd_sec
u_drv[8] += gnd_sec

# Handle NC pins individually
u_drv[1] += Net("NC_DRV_AIN")
u_drv[2] += Net("NC_DRV_OC")
u_drv[7] += Net("NC_DRV_CLMPI")
u_drv[12] += Net("NC_DRV_RDY")
u_drv[13] += Net("NC_DRV_FLT")
u_drv[16] += Net("NC_DRV_APWM")

# Driver Decoupling
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vcc_12v
c_drv_pri[2] += gnd_pri

c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# --- Power Stage ---
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_high[2] += vout
q_high[3] += sw_node

q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low[2] += sw_node
q_low[3] += gnd_sec

# --- Gate Drive Networks ---
def create_gate_network(driver_pin, mosfet_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="47")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    net_drv = Net()
    driver_pin += net_drv
    
    net_drv += r_on[1]
    r_on[2] += mosfet_gate
    
    net_drv += r_off[1]
    r_off[2] += mosfet_gate
    
    d_on[1] += net_drv
    d_on[2] += mosfet_gate
    
    d_off[1] += mosfet_gate
    d_off[2] += net_drv

create_gate_network(u_drv[4], q_high[1])
create_gate_network(u_drv[6], q_low[1])

# --- Output Filter ---
# This capacitor ensures the output is decoupled to the power ground
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
