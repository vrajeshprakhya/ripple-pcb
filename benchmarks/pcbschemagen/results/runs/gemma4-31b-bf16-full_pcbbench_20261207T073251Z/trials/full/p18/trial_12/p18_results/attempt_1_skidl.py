from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Power Rails
vdd_pri = Net("VDD_PRI") # 5V from Buck
gnd_pri = Net("GND_PRI")
vdd_sec = Net("VDD_SEC") # Isolated +15V
gnd_sec = Net("GND_SEC") # Isolated Return
vee_sec = Net("VEE_SEC") # Isolated -V

# Switch Node
sw_node = Net("SW_NODE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Primary Power Supply (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += Net("BUCK_SW")
u_buck[5] += NC # EN floating = enabled
u_buck[6] += Net("BUCK_BOOT")
# Feedback divider for ~5V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[4] += r_fb1[2]
r_fb1[1] += vdd_pri
r_fb2[1] += u_buck[4]
r_fb2[2] += gnd_pri
# Buck output cap and boot cap
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_pri
c_buck_out[2] += gnd_pri
c_boot = C_0805(value="100nF")
c_boot[1] += Net("BUCK_BOOT")
c_boot[2] += Net("BUCK_SW")

# 2. Isolated DC/DC for Gate Driver
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vdd_pri
u_iso[2] += gnd_pri
u_iso[7] += vdd_sec
u_iso[6] += gnd_sec
u_iso[5] += vee_sec

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vdd_pri # Enable
u_drv[5] += vdd_sec
u_drv[8] += vee_sec
u_drv[12] += NC
u_drv[13] += NC
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[16] += NC

# Decoupling for Driver
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vdd_pri
c_drv_pri[2] += gnd_pri
c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# 4. Power Stage
# Inductor
l_in = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_in[1,2,3,4,5,6] += vin
l_in[7,8,9,10,11,12] += sw_node

# MOSFETs
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low[2] += sw_node
q_low[3] += gnd_sec # Low side source to isolated ground

q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_high[3] += sw_node # High side source to switch node
q_high[2] += vout

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

# 5. Gate Drive Networks (Separate Turn-on/off)
def create_gate_network(drv_pin, mos_gate_pin):
    # Turn-on path
    r_on = R_0805(value="10")
    d_on = D_SOD123()
    # Turn-off path
    r_off = R_0805(value="47")
    d_off = D_SOD123()
    
    net_drv = Net()
    net_gate = Net()
    
    drv_pin += net_drv
    net_drv += r_on[1]
    net_drv += d_off[1] # Diode allows fast discharge through r_off
    
    r_on[2] += net_gate
    d_off[2] += r_off[1]
    r_off[2] += net_gate
    
    # Parallel diode for turn-on bypass
    d_on[1] += net_gate
    d_on[2] += net_drv
    
    mos_gate_pin += net_gate

create_gate_network(u_drv[4], q_high[1]) # OUTH to High-side Gate
create_gate_network(u_drv[6], q_low[1])  # OUTL to Low-side Gate

ERC()
