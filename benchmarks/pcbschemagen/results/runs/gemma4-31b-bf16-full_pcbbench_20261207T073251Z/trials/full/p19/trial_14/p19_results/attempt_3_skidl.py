from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")

# Isolated Domains
gnd_hb1 = Net("GND_HB1")
gnd_hb2 = Net("GND_HB2")
vdd_hb1 = Net("VDD_HB1")
vee_hb1 = Net("VEE_HB1")
vdd_hb2 = Net("VDD_HB2")
vee_hb2 = Net("VEE_HB2")

# Logic Power
vcc_pri = Net("VCC_PRI")
sw_buck = Net("SW_BUCK")
boot_buck = Net("BOOT_BUCK")

# Control Signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Internal Power Nodes
sw_node_1 = Net("SW_NODE_1")
sw_node_2 = Net("SW_NODE_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Auxiliary Power Supply (VIN -> VCC_PRI) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin        # VIN
u_buck[1] += gnd_pri    # GND
u_buck[2] += sw_buck    # SW
u_buck[6] += boot_buck  # BOOT
u_buck[4] += vcc_pri    # FB (simplified feedback)
u_buck[5] += NC         # EN

# Buck components
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

c_boot = C_0805(value="100nF")
c_boot[1] += boot_buck
c_boot[2] += sw_buck

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += sw_buck
l_buck[2] += vcc_pri

c_vcc_dec = C_0805(value="10uF")
c_vcc_dec[1] += vcc_pri
c_vcc_dec[2] += gnd_pri

# --- Isolated Power Supplies for Drivers ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D1505SC")
iso1[1] += vcc_pri
iso1[2] += gnd_pri
iso1[7] += vdd_hb1
iso1[6] += gnd_hb1
iso1[5] += vee_hb1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D1505SC")
iso2[1] += vcc_pri
iso2[2] += gnd_pri
iso2[7] += vdd_hb2
iso2[6] += gnd_hb2
iso2[5] += vee_hb2

# --- Gate Driver 1 (Half-Bridge 1) ---
drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vcc_pri
drv1[9] += gnd_pri
drv1[5] += vdd_hb1
drv1[8] += vee_hb1
drv1[3] += gnd_hb1
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[14] += vcc_pri
drv1[1] += NC
drv1[2] += NC
drv1[7] += NC
drv1[12] += NC
drv1[13] += NC
drv1[16] += NC

# --- Gate Driver 2 (Half-Bridge 2) ---
drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vcc_pri
drv2[9] += gnd_pri
drv2[5] += vdd_hb2
drv2[8] += vee_hb2
drv2[3] += gnd_hb2
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[14] += vcc_pri
drv2[1] += NC
drv2[2] += NC
drv2[7] += NC
drv2[12] += NC
drv2[13] += NC
drv2[16] += NC

# --- Gate Drive Network ---
def add_gate_drive(driver_pin, mosfet_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="10")
    d_off = D_SOD123()
    
    driver_pin += r_on[1]
    driver_pin += d_off[1]
    r_on[2] += mosfet_gate
    d_off[2] += r_off[1]
    r_off[2] += mosfet_gate

# Half-Bridge 1
q1 = MOSFET()
q2 = MOSFET()
add_gate_drive(drv1[4], q1[1])
add_gate_drive(drv1[6], q2[1])
q1[2] += vin
q1[3] += sw_node_1
q2[2] += sw_node_1
q2[3] += gnd_hb1

# Half-Bridge 2
q3 = MOSFET()
q4 = MOSFET()
add_gate_drive(drv2[4], q3[1])
add_gate_drive(drv2[6], q4[1])
q3[2] += sw_node_2
q3[3] += vout
q4[2] += vout
q4[3] += gnd_hb2

# --- Power Stage ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += sw_node_1
l_main[7,8,9,10,11,12] += sw_node_2

# --- Decoupling ---
c_vdd1 = C_0805(value="100nF")
c_vdd1[1] += vdd_hb1
c_vdd1[2] += gnd_hb1
c_vee1 = C_0805(value="100nF")
c_vee1[1] += gnd_hb1
c_vee1[2] += vee_hb1

c_vdd2 = C_0805(value="100nF")
c_vdd2[1] += vdd_hb2
c_vdd2[2] += gnd_hb2
c_vee2 = C_0805(value="100nF")
c_vee2[1] += gnd_hb2
c_vee2[2] += vee_hb2

# Bulk caps
c_in_bulk = C_film(value="1uF")
c_in_bulk[1] += vin
c_in_bulk[2] += gnd_pri

c_out_bulk = C_film(value="10uF")
c_out_bulk[1] += vout
c_out_bulk[2] += gnd_hb2

ERC()
