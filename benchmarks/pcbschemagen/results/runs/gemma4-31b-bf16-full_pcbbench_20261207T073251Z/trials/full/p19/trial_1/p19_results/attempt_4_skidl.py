from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
gnd_sec_1 = Net("GND_SEC_1")
gnd_sec_2 = Net("GND_SEC_2")

vcc_pri = Net("VCC_PRI") 
vdd_drv_1 = Net("VDD_DRV_1")
vee_drv_1 = Net("VEE_DRV_1")
vdd_drv_2 = Net("VDD_DRV_2")
vee_drv_2 = Net("VEE_DRV_2")

pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

sw_node_1 = Net("SW_NODE_1")
sw_node_2 = Net("SW_NODE_2")
buck_sw = Net("BUCK_SW")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Primary Power Supply (Buck Regulator) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += buck_sw
u_buck[5] += NC

# Decoupling for buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Buck Output Filter (Creates the VCC_PRI rail)
l_buck_out = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck_out[1] += buck_sw
l_buck_out[2] += vcc_pri

c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri

# Feedback divider for Buck
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="10k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd_pri

# Bootstrap capacitor for Buck
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += buck_sw

# --- Isolated DC/DCs ---
iso_dc1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc1[1] += vcc_pri
iso_dc1[2] += gnd_pri
iso_dc1[7] += vdd_drv_1
iso_dc1[6] += gnd_sec_1
iso_dc1[5] += vee_drv_1

iso_dc2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc2[1] += vcc_pri
iso_dc2[2] += gnd_pri
iso_dc2[7] += vdd_drv_2
iso_dc2[6] += gnd_sec_2
iso_dc2[5] += vee_drv_2

# --- Gate Driver 1 ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vcc_pri
u_drv1[9] += gnd_pri
u_drv1[3] += gnd_pri
u_drv1[5] += vdd_drv_1
u_drv1[8] += vee_drv_1
u_drv1[14] += vcc_pri 
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[12] += NC
u_drv1[13] += NC
u_drv1[1] += NC
u_drv1[2] += NC
u_drv1[7] += NC
u_drv1[16] += NC

c_dec_drv1 = C_0805(value="100nF")
c_dec_drv1[1] += vdd_drv_1
c_dec_drv1[2] += gnd_sec_1

# --- Gate Driver 2 ---
u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vcc_pri
u_drv2[9] += gnd_pri
u_drv2[3] += gnd_pri
u_drv2[5] += vdd_drv_2
u_drv2[8] += vee_drv_2
u_drv2[14] += vcc_pri 
u_drv2[10] += pwm_2h
u_drv2[11] += pwm_2l
u_drv2[12] += NC
u_drv2[13] += NC
u_drv2[1] += NC
u_drv2[2] += NC
u_drv2[7] += NC
u_drv2[16] += NC

c_dec_drv2 = C_0805(value="100nF")
c_dec_drv2[1] += vdd_drv_2
c_dec_drv2[2] += gnd_sec_2

# --- MOSFETs and Gate Networks ---
def create_gate_circuit(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_off = D_SOD123()
    drv_pin += r_on[1]
    drv_pin += d_off[1]
    d_off[2] += r_off[1]
    r_on[2] += mos_gate
    r_off[2] += mos_gate

# Half-Bridge 1
q1h = MOSFET()
q1l = MOSFET()
create_gate_circuit(u_drv1[4], q1h[1])
create_gate_circuit(u_drv1[6], q1l[1])
q1h[2] += vin
q1h[3] += sw_node_1
q1l[2] += sw_node_1
q1l[3] += gnd_sec_1

# Half-Bridge 2
q2h = MOSFET()
q2l = MOSFET()
create_gate_circuit(u_drv2[4], q2h[1])
create_gate_circuit(u_drv2[6], q2l[1])
q2h[2] += sw_node_2
q2h[3] += vout
q2l[2] += sw_node_2
q2l[3] += gnd_sec_2

# --- Power Inductor ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += sw_node_1
l_main[7,8,9,10,11,12] += sw_node_2

# --- Bulk Capacitance ---
c_in_bulk = Part("test", "C_film", footprint="test:C_film")
c_in_bulk[1] += vin
c_in_bulk[2] += gnd_pri

c_out_bulk = Part("test", "C_film", footprint="test:C_film")
c_out_bulk[1] += vout
c_out_bulk[2] += gnd_sec_2

ERC()
