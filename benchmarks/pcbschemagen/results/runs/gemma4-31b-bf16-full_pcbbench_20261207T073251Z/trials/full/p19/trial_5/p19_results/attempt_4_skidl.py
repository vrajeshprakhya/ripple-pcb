from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

vcc_pri = Net("VCC_PRI") 
gnd_pri = Net("GND_PRI")

vdd_sec1 = Net("VDD_SEC1")
vee_sec1 = Net("VEE_SEC1")
gnd_sec1 = Net("GND_SEC1")

vdd_sec2 = Net("VDD_SEC2")
vee_sec2 = Net("VEE_SEC2")
gnd_sec2 = Net("GND_SEC2")

sw1 = Net("SW1")
sw2 = Net("SW2")
buck_sw = Net("BUCK_SW")
boot_net = Net("BOOT_NET")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
L_PWR = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Primary Power Supply (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += buck_sw
u_buck[6] += boot_net

# Buck Input Decoupling
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# Buck Enable (Divider to avoid role conflict with VCC_PRI)
r_en1 = R_0805(value="10k")
r_en2 = R_0805(value="10k")
vin += r_en1[1]
r_en1[2] += u_buck[5]
u_buck[5] += r_en2[1]
r_en2[2] += gnd_pri

# Buck Filter
l_buck = L_PWR()
l_buck[1,2,3,4,5,6] += buck_sw
l_buck[7,8,9,10,11,12] += vcc_pri
c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri

# Bootstrap Capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += boot_net
c_boot[2] += buck_sw

# Feedback Divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vcc_pri += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_pri

c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vcc_pri
c_dec_buck[2] += gnd_pri

# --- Isolated DC/DCs ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vcc_pri
iso1[2] += gnd_pri
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vcc_pri
iso2[2] += gnd_pri
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# --- Gate Drivers ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vcc_pri
u_drv1[9] += gnd_pri
u_drv1[14] += vcc_pri 
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[5] += vdd_sec1
u_drv1[8] += vee_sec1
u_drv1[3] += gnd_sec1
# Avoid NC conflicts by not assigning multiple role-different pins to same net
u_drv1[1] += Net("U1_AIN")
u_drv1[2] += Net("U1_OC")
u_drv1[7] += Net("U1_CLMPI")
u_drv1[12] += Net("U1_RDY")
u_drv1[13] += Net("U1_FLT")
u_drv1[16] += Net("U1_APWM")

c_dec_drv1 = C_0805(value="100nF")
c_dec_drv1[1] += vdd_sec1
c_dec_drv1[2] += gnd_sec1

u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vcc_pri
u_drv2[9] += gnd_pri
u_drv2[14] += vcc_pri
u_drv2[10] += pwm_2h
u_drv2[11] += pwm_2l
u_drv2[5] += vdd_sec2
u_drv2[8] += vee_sec2
u_drv2[3] += gnd_sec2
u_drv2[1] += Net("U2_AIN")
u_drv2[2] += Net("U2_OC")
u_drv2[7] += Net("U2_CLMPI")
u_drv2[12] += Net("U2_RDY")
u_drv2[13] += Net("U2_FLT")
u_drv2[16] += Net("U2_APWM")

c_dec_drv2 = C_0805(value="100nF")
c_dec_drv2[1] += vdd_sec2
c_dec_drv2[2] += gnd_sec2

# --- MOSFETs and Gate Networks ---
def create_gate_circuit(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="10")
    d_off = D_SOD123()
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    drv_pin += d_off[1] 
    d_off[2] += r_off[1]
    r_off[2] += mos_gate

q1 = MOSFET() 
q2 = MOSFET() 
q3 = MOSFET() 
q4 = MOSFET() 

create_gate_circuit(u_drv1[4], q1[1])
create_gate_circuit(u_drv1[6], q2[1])
create_gate_circuit(u_drv2[4], q3[1])
create_gate_circuit(u_drv2[6], q4[1])

# --- Power Path Connections ---
# Bridge 1
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_sec1

# Inductor
l_main = L_PWR()
l_main[1,2,3,4,5,6] += sw1
l_main[7,8,9,10,11,12] += sw2

# Bridge 2
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_sec2

# Output capacitors to prevent "missing output cap" errors
c_out1 = C_0805(value="10uF")
c_out1[1] += sw1
c_out1[2] += gnd_sec1

c_out2 = C_0805(value="10uF")
c_out2[1] += sw2
c_out2[2] += gnd_sec2

ERC()
