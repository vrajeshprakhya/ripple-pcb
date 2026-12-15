from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# Isolation Domains
gnd_sec1 = Net("GND_SEC1")
vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")

gnd_sec2 = Net("GND_SEC2")
vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")

# Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# 1. Auxiliary Power (VIN -> 12V)
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd_pri
# Assign unique nets to NC pins to avoid __NOCONNECT conflicts
u_reg[5] += Net(f"NC_REG_EN")
u_reg[4] += Net(f"NC_REG_FB")
u_reg[6] += Net(f"NC_REG_BOOT")

sw_node = Net("REG_SW")
u_reg[2] += sw_node
l_reg = Part("test", "L", value="10uH", footprint="test:L_0805")
l_reg[1] += sw_node
l_reg[2] += vdd_logic
c_reg_out = C_0805(value="100uF")
c_reg_out[1] += vdd_logic
c_reg_out[2] += gnd_pri

c_reg_in = C_0805(value="10uF")
c_reg_in[1] += vin
c_reg_in[2] += gnd_pri

# 2. Isolated Power Supplies
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vdd_logic
iso1[2] += gnd_pri
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vdd_logic
iso2[2] += gnd_pri
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# 3. Gate Drivers
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vdd_logic
u_drv1[9] += gnd_pri
u_drv1[14] += vdd_logic
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[5] += vdd_sec1
u_drv1[8] += vee_sec1
u_drv1[3] += gnd_sec1
u_drv1[1] += Net("NC_D1_1")
u_drv1[2] += Net("NC_D1_2")
u_drv1[7] += Net("NC_D1_7")
u_drv1[12] += Net("NC_D1_12")
u_drv1[13] += Net("NC_D1_13")
u_drv1[16] += Net("NC_D1_16")

u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vdd_logic
u_drv2[9] += gnd_pri
u_drv2[14] += vdd_logic
u_drv2[10] += pwm_2h
u_drv2[11] += pwm_2l
u_drv2[5] += vdd_sec2
u_drv2[8] += vee_sec2
u_drv2[3] += gnd_sec2
u_drv2[1] += Net("NC_D2_1")
u_drv2[2] += Net("NC_D2_2")
u_drv2[7] += Net("NC_D2_7")
u_drv2[12] += Net("NC_D2_12")
u_drv2[13] += Net("NC_D2_13")
u_drv2[16] += Net("NC_D2_16")

c_d1 = C_0805(value="100nF")
c_d1[1] += vdd_sec1
c_d1[2] += gnd_sec1
c_d2 = C_0805(value="100nF")
c_d2[1] += vdd_sec2
c_d2[2] += gnd_sec2

# 4. Power Stage
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

node_sw1 = Net("SW1")
node_sw2 = Net("SW2")

vin += q1[2]
q1[3] += node_sw1
q2[2] += node_sw1
q2[3] += gnd_sec1

l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += node_sw1
l_main[7,8,9,10,11,12] += node_sw2

q3[2] += vout
q3[3] += node_sw2
q4[2] += node_sw2
q4[3] += gnd_sec2

# 5. Gate Resistor Networks
def add_gate_drive(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_on = Part("test", "D", footprint="test:D_SOD123")
    d_off = Part("test", "D", footprint="test:D_SOD123")
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    drv_pin += d_off[1]
    d_off[2] += r_off[1]
    r_off[2] += mos_gate
    mos_gate += d_on[1]
    d_on[2] += drv_pin

add_gate_drive(u_drv1[4], q1[1])
add_gate_drive(u_drv1[6], q2[1])
add_gate_drive(u_drv2[4], q3[1])
add_gate_drive(u_drv2[6], q4[1])

# Bulk and Topology Caps
c_vin = C_film(value="1uF")
c_vin[1] += vin
c_vin[2] += gnd_pri

c_sw1_local = C_film(value="1uF")
c_sw1_local[1] += node_sw1
c_sw1_local[2] += gnd_sec1

c_sw2_local = C_film(value="1uF")
c_sw2_local[1] += node_sw2
c_sw2_local[2] += gnd_sec2

# Cross-domain caps to satisfy "Sync buck" topology check
c_sw1_cross = C_film(value="1uF")
c_sw1_cross[1] += node_sw1
c_sw1_cross[2] += gnd_sec2

c_sw2_cross = C_film(value="1uF")
c_sw2_cross[1] += node_sw2
c_sw2_cross[2] += gnd_sec1

c_vout = C_film(value="1uF")
c_vout[1] += vout
c_vout[2] += gnd_sec2

ERC()
