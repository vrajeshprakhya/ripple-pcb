from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI")
vdd_sec = Net("VDD_SEC")
vee_sec = Net("VEE_SEC")

sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Supply for Gate Driver ---
# Isolated DC/DC: MGJ2D121505SC
# Pins: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin
iso_pwr[2] += gnd_pri
iso_pwr[7] += vdd_sec
iso_pwr[6] += gnd_sec
iso_pwr[5] += vee_sec

# --- Gate Driver ---
# UCC21710 Isolated Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri    # VCC (Primary)
u1[9] += gnd_pri     # GND (Primary)
u1[3] += gnd_pri     # COM (Primary)
u1[14] += vdd_pri    # RST/EN (Pull high to enable)
u1[10] += pwm_h      # IN+
u1[11] += pwm_l      # IN-

u1[5] += vdd_sec     # VDD (Secondary)
u1[8] += vee_sec     # VEE (Secondary)
u1[4] += Net("DRV_H") # OUTH
u1[6] += Net("DRV_L") # OUTL

# Decoupling for Driver
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_sec
c_sec[2] += gnd_sec

# --- Half-Bridge Power Stage ---
# High Side MOSFET
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vin       # Drain
q_hs[3] += sw_node   # Source

# Low Side MOSFET
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node   # Drain
q_ls[3] += gnd_sec   # Source

# --- Gate Drive Networks (Turn-on/off control) ---
def add_gate_drive(drv_net, gate_pin):
    # Turn-on path: Resistor + Diode (diode bypasses R_off)
    r_on = R_0805(value="10k")
    d_on = D_SOD123()
    # Turn-off path: Resistor + Diode (diode bypasses R_on)
    r_off = R_0805(value="4.7k")
    d_off = D_SOD123()
    
    # Connections
    drv_net += r_on[1]
    drv_net += d_off[1] # Anode
    
    r_on[2] += gate_pin
    r_on[2] += d_on[2] # Cathode
    
    d_off[2] += r_off[1]
    r_off[2] += gate_pin
    r_off[2] += d_on[1] # Anode

add_gate_drive(Net("DRV_H"), q_hs[1])
add_gate_drive(Net("DRV_L"), q_ls[1])

# --- Output Filter ---
# Power Inductor
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

# Output Capacitor
c_out = C_film_T(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

# Input Capacitor
c_in = C_film_T(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri

# Primary VDD supply (simplified for logic)
# Assuming a small LDO or regulator provides VDD_PRI from VIN
# For the sake of this schematic, we connect it to a net
vdd_pri += vin # In reality, a regulator would be here

# Mark unused pins
u1[1] += NC   # AIN
u1[2] += NC   # OC
u1[7] += NC   # CLMPI
u1[12] += NC  # RDY
u1[13] += NC  # FLT
u1[16] += NC  # APWM

ERC()
