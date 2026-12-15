from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Power Rails
vcc_pri = Net("VCC_PRI") # Logic supply (e.g. 5V)
gnd_pri = Net("GND_PRI")
vdd_sec = Net("VDD_SEC") # Isolated driver supply
gnd_sec = Net("GND_SEC") # Isolated driver return (High side source)

# Power Path Nets
sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Supply Section ---
# Step down VIN to VCC_PRI for logic
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri # Using SW as output for simplicity in this template
u_buck[5] += NC
u_buck[6] += NC
u_buck[4] += vcc_pri # Feedback loop simplified

# Decoupling for Buck
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri

c_buck_out = C_0805(value="100nF")
c_buck_out[1] += vcc_pri
c_buck_out[2] += gnd_pri

# Isolated DC/DC for Gate Driver
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += vcc_pri
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_sec
u_iso_pwr[6] += gnd_sec
u_iso_pwr[5] += gnd_sec # -VOUT to GND_SEC

# Decoupling for Isolated Supply
c_iso_sec = C_0805(value="1uF")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri
u_drv[14] += vcc_pri # Enable
u_drv[5] += vdd_sec
u_drv[8] += gnd_sec
u_drv[10] += pwm_h # IN+
u_drv[11] += pwm_l # IN-
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

# Decoupling for Driver Primary
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vcc_pri
c_drv_pri[2] += gnd_pri

# --- Power Stage ---
# Input Inductor
l_in = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_in[1,2,3,4,5,6] += vin
l_in[7,8,9,10,11,12] += sw_node

# Low Side MOSFET (Switch)
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node
q_ls[3] += gnd_pri

# High Side MOSFET (Sync Rectifier)
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vout
q_hs[3] += sw_node # Source is the switch node for boost

# Output Capacitor
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_pri

# --- Gate Drive Networks (Independent Turn-on/off) ---
def create_gate_drive(drv_pin, mos_gate_pin, gnd_ref):
    # Turn-on path
    r_on = R_0805(value="4.7k")
    d_on = D_SOD123()
    # Turn-off path
    r_off = R_0805(value="10k")
    d_off = D_SOD123()
    
    # Driver to resistors
    drv_pin += r_on[1]
    drv_pin += r_off[1]
    
    # Resistors to Gate
    r_on[2] += mos_gate_pin
    r_off[2] += mos_gate_pin
    
    # Anti-parallel diodes for speed control
    # d_on allows fast turn-off bypass, d_off allows fast turn-on bypass
    # Simplified: Diodes in parallel with resistors
    d_on[1] += r_on[1]
    d_on[2] += r_on[2]
    d_off[1] += r_off[2]
    d_off[2] += r_off[1]

# Low side drive (Driver OUTL)
create_gate_drive(u_drv[6], q_ls[1], gnd_pri)

# High side drive (Driver OUTH)
create_gate_drive(u_drv[4], q_hs[1], gnd_sec)

ERC()
