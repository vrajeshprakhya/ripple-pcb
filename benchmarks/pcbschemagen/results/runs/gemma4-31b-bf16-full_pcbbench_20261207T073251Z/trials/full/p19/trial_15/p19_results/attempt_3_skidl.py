from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")

# Control signals
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Power rails for drivers
vcc_pri = Net("VCC_PRI") 
vdd_sec1 = Net("VDD_SEC1")
gnd_sec1 = Net("GND_SEC1")
vee_sec1 = Net("VEE_SEC1")
vdd_sec2 = Net("VDD_SEC2")
gnd_sec2 = Net("GND_SEC2")
vee_sec2 = Net("VEE_SEC2")

# Power nodes
sw1 = Net("SW1")
sw2 = Net("SW2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri 
u_buck[5] += NC
u_buck[6] += NC
u_buck[4] += vcc_pri 
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

# --- Isolated DC/DC for Drivers ---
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
drv1 = Part("test", "UCC21710", footprint="test:UCC21710")
drv1[15] += vcc_pri
drv1[9] += gnd_pri
drv1[14] += vcc_pri 
drv1[10] += pwm_1h
drv1[11] += pwm_1l
drv1[5] += vdd_sec1
drv1[8] += vee_sec1
drv1[3] += gnd_sec1
drv1[1, 2, 7, 12, 13, 16] += NC

c_drv1_pri = C_0805(value="100nF")
c_drv1_pri[1] += vcc_pri
c_drv1_pri[2] += gnd_pri
c_drv1_sec = C_0805(value="100nF")
c_drv1_sec[1] += vdd_sec1
c_drv1_sec[2] += gnd_sec1

drv2 = Part("test", "UCC21710", footprint="test:UCC21710")
drv2[15] += vcc_pri
drv2[9] += gnd_pri
drv2[14] += vcc_pri 
drv2[10] += pwm_2h
drv2[11] += pwm_2l
drv2[5] += vdd_sec2
drv2[8] += vee_sec2
drv2[3] += gnd_sec2
drv2[1, 2, 7, 12, 13, 16] += NC

c_drv2_pri = C_0805(value="100nF")
c_drv2_pri[1] += vcc_pri
c_drv2_pri[2] += gnd_pri
c_drv2_sec = C_0805(value="100nF")
c_drv2_sec[1] += vdd_sec2
c_drv2_sec[2] += gnd_sec2

# --- Gate Drive Circuitry ---
def apply_gate_resistors(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="47")
    d_off = D_SOD123()
    
    # Turn-on path: Driver -> R_on -> Gate
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    
    # Turn-off path: Driver -> D_off (Anode) -> D_off (Cathode) -> R_off -> Gate
    # Note: Component D pins are [1:K(Anode), 2:A(Cathode)] based on prompt
    drv_pin += d_off[1] # Anode to Driver
    d_off[2] += r_off[1] # Cathode to R_off
    r_off[2] += mos_gate # R_off to Gate

# MOSFETs
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") 
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") 
q3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") 
q4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H") 

# HB1 Connections
q1[2] += vin
q1[3] += sw1
q2[2] += sw1
q2[3] += gnd_sec1
apply_gate_resistors(drv1[4], q1[1]) 
apply_gate_resistors(drv1[6], q2[1]) 

# HB2 Connections
q3[2] += vout
q3[3] += sw2
q4[2] += sw2
q4[3] += gnd_sec2
apply_gate_resistors(drv2[4], q3[1]) 
apply_gate_resistors(drv2[6], q4[1]) 

# --- Power Stage ---
l_main = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_main[1,2,3,4,5,6] += sw1
l_main[7,8,9,10,11,12] += sw2

c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri 

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec2

ERC()
