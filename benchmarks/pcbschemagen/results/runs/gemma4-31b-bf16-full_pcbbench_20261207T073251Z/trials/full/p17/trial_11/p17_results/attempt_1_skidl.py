from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw = Net("SW")

# Power Rails
vdd_pri = Net("VDD_PRI") # Logic supply for driver primary
gnd_pri = Net("GND_PRI")
vdd_sec = Net("VDD_SEC") # Isolated supply for driver secondary
vee_sec = Net("VEE_SEC") # Negative rail for driver secondary
gnd_sec = Net("GND_SEC") # Secondary reference (tied to MOSFET sources)

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Stage ---
# High side MOSFET
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qh[2] += vin     # Drain
qh[3] += sw      # Source

# Low side MOSFET
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql[2] += sw      # Drain
ql[3] += gnd_sec # Source

# Output Filter
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

# --- Gate Driver & Power ---
# Isolated DC/DC for driver supply
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vdd_pri
iso_pwr[2] += gnd_pri
iso_pwr[7] += vdd_sec
iso_pwr[6] += gnd_sec
iso_pwr[5] += vee_sec

# Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri   # VCC
u_drv[9] += gnd_pri    # GND
u_drv[3] += gnd_pri    # COM
u_drv[5] += vdd_sec    # VDD
u_drv[8] += vee_sec    # VEE
u_drv[14] += vdd_pri   # EN (Pull high)

# Inputs
u_drv[10] += pwm_h     # IN+
u_drv[11] += pwm_l     # IN-

# Unused pins
u_drv[1] += NC         # AIN
u_drv[2] += NC         # OC
u_drv[7] += NC         # CLMPI
u_drv[12] += NC        # RDY
u_drv[13] += NC        # FLT
u_drv[16] += NC        # APWM

# --- Gate Drive Networks (Split Turn-on/off) ---
def create_gate_network(drv_pin, mos_gate_pin):
    # Turn-on path: Resistor + Diode
    r_on = R_0805(value="10")
    d_on = D_SOD123()
    # Turn-off path: Resistor + Diode
    r_off = R_0805(value="4.7k")
    d_off = D_SOD123()
    
    # Node between driver and the two paths
    drv_node = Net()
    drv_pin += drv_node
    
    # Path ON
    drv_node += r_on[1]
    r_on[2] += d_on[2] # Cathode
    d_on[1] += mos_gate_pin # Anode
    
    # Path OFF
    drv_node += d_off[2] # Cathode
    d_off[1] += r_off[1]
    r_off[2] += mos_gate_pin

create_gate_network(u_drv[4], qh[1]) # High side gate
create_gate_network(u_drv[6], ql[1]) # Low side gate

# --- Decoupling & Input ---
# Primary side decoupling
c_dec_pri = C_0805(value="100nF")
c_dec_pri[1] += vdd_pri
c_dec_pri[2] += gnd_pri

# Secondary side decoupling
c_dec_sec = C_0805(value="100nF")
c_dec_sec[1] += vdd_sec
c_dec_sec[2] += gnd_sec

# Input bulk capacitance
c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri

# Tie primary and secondary grounds for the power stage return
# Note: Driver is isolated, but the power return for the buck is gnd_sec
# In a standard buck, the low side source is the system ground.
gnd_sec += gnd_pri 

ERC()
