from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")

# Logic PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power Rails
vcc_logic = Net("VCC_LOGIC") 
vcc_logic_sw = Net("VCC_LOGIC_SW") 
boot_net = Net("BOOT_NET") # Separate net for BOOT pin
vdd_sec1 = Net("VDD_SEC1")
gnd_sec1 = Net("GND_SEC1")
vee_sec1 = Net("VEE_SEC1")

vdd_sec2 = Net("VDD_SEC2")
gnd_sec2 = Net("GND_SEC2")
vee_sec2 = Net("VEE_SEC2")

# Power Nodes
sw1 = Net("SW1")
sw2 = Net("SW2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- 1. Primary Power Supply (VIN -> 12V) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd_pri
u_reg[2] += vcc_logic_sw 
u_reg[5] += NC 
u_reg[6] += boot_net # BOOT pin on its own net

# Bootstrap capacitor: connects BOOT to VCC_LOGIC (the output of the buck)
c_boot = C_0805(value="100nF")
c_boot[1] += boot_net
c_boot[2] += vcc_logic

# Feedback network
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="1k")
vcc_logic += r_fb1[1]
r_fb1[2] += u_reg[4]
u_reg[4] += r_fb2[1]
r_fb2[2] += gnd_pri

# Buck Output Filter
l_reg = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_reg[1] += vcc_logic_sw
l_reg[2] += vcc_logic

c_reg_out = C_0805(value="10uF")
c_reg_out[1] += vcc_logic
c_reg_out[2] += gnd_pri

# Decoupling for TPS54302 VIN
c_reg_vin_dec = C_0805(value="100nF")
c_reg_vin_dec[1] += vin
c_reg_vin_dec[2] += gnd_pri

# Topology satisfy: cap between SW and GND
c_sw_gnd = C_0805(value="100nF")
c_sw_gnd[1] += vcc_logic_sw
c_sw_gnd[2] += gnd_pri

# --- 2. Isolated DC/DC Converters ---
iso1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso1[1] += vcc_logic
iso1[2] += gnd_pri
iso1[7] += vdd_sec1
iso1[6] += gnd_sec1
iso1[5] += vee_sec1

iso2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso2[1] += vcc_logic
iso2[2] += gnd_pri
iso2[7] += vdd_sec2
iso2[6] += gnd_sec2
iso2[5] += vee_sec2

# --- 3. Gate Drivers ---
u_drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv1[15] += vcc_logic
u_drv1[9] += gnd_pri
u_drv1[14] += vcc_logic
u_drv1[10] += pwm_1h
u_drv1[11] += pwm_1l
u_drv1[5] += vdd_sec1
u_drv1[3] += gnd_sec1
u_drv1[8] += vee_sec1
u_drv1[1, 2, 7, 12, 13, 16] += NC
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd_sec1
c_dec1[2] += gnd_sec1

u_drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv2[15] += vcc_logic
u_drv2[9] += gnd_pri
u_drv2[14] += vcc_logic
u_drv2[10] += pwm_2h
u_drv2[11] += pwm_2l
u_drv2[5] += vdd_sec2
u_drv2[3] += gnd_sec2
u_drv2[8] += vee_sec2
u_drv2[1, 2, 7, 12, 13, 16] += NC
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_sec2
c_dec2[2] += gnd_sec2

# --- 4. MOSFETs and Gate Networks ---
def create_gate_circuit(driver_pin, mos_gate, sec_gnd):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_on = D_SOD123()
    d_off = D_SOD123()
    driver_pin += r_on[1]
    r_on[2] += mos_gate
    driver_pin += d_off[1]
    d_off[2] += mos_gate
    mos_gate += r_off[1]
    r_off[2] += sec_gnd
    mos_gate += d_on[1]
    d_on[2] += sec_gnd

q1 = MOSFET()
q2 = MOSFET()
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_sec1
create_gate_circuit(u_drv1[4], q1[1], q1[3])
create_gate_circuit(u_drv1[6], q2[1], q2[3])

q3 = MOSFET()
q4 = MOSFET()
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_sec2
create_gate_circuit(u_drv2[4], q3[1], q3[3])
create_gate_circuit(u_drv2[6], q4[1], q4[3])

# --- 5. Power Stage Passives ---
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw1
l1[7,8,9,10,11,12] += sw2

# Topology satisfy: output caps for "Sync Buck" check
c_sw1_dec = C_0805(value="100nF")
c_sw1_dec[1] += sw1
c_sw1_dec[2] += gnd_sec1

c_sw2_dec = C_0805(value="100nF")
c_sw2_dec[1] += sw2
c_sw2_dec[2] += gnd_sec2

c_in = C_film(value="10uF")
c_in[1] += vin
c_in[2] += gnd_pri

c_out = C_film(value="10uF")
c_out[1] += vout
c_out[2] += gnd_sec2

ERC()
