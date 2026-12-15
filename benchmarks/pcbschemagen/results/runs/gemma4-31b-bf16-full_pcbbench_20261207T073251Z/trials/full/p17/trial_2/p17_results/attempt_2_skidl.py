from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW_NODE")

gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI") # Primary logic supply
vdd_sec = Net("VDD_SEC") # Isolated driver supply

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Isolated Power Supply ---
# MGJ2D121505SC: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vdd_pri
iso_pwr[2] += gnd_pri
iso_pwr[6] += gnd_sec
iso_pwr[7] += vdd_sec
iso_pwr[5] += gnd_sec # -VOUT connected to GND_SEC

# --- Isolated Gate Driver ---
# UCC21710: 3:COM, 4:OUTH, 5:VDD, 6:OUTL, 8:VEE, 9:GND, 10:IN+, 11:IN-, 14:EN, 15:VCC
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri
u1[9] += gnd_pri
u1[14] += vdd_pri # Enable active high
u1[10] += pwm_h
u1[11] += pwm_l
u1[5] += vdd_sec
u1[3] += gnd_sec
u1[8] += gnd_sec   # VEE connected to secondary ground to resolve ERC
u1[1, 2, 7, 12, 13, 16] += NC

# Decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_sec
c_sec[2] += gnd_sec

# --- Half-Bridge Power Stage ---
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

qh[2] += vin       # Drain
qh[3] += sw_node   # Source

ql[2] += sw_node   # Drain
ql[3] += gnd_sec   # Source

# --- Gate Drive Circuitry (Independent Turn-on/off) ---
def apply_gate_drive(drv_pin, gate_pin):
    # Turn-on branch: Resistor + Diode (diode blocks turn-off)
    r_on = R_0805(value="10")
    d_on = D_SOD123() 
    
    # Turn-off branch: Resistor + Diode (diode blocks turn-on)
    r_off = R_0805(value="47")
    d_off = D_SOD123()
    
    # Path for Turn-on: Driver -> R_on -> Gate
    # The diode d_on is placed in parallel with R_on to allow fast turn-off 
    # OR placed in series with R_off to block turn-on.
    # Standard implementation:
    # Branch A: Driver -> R_on -> Gate
    # Branch B: Driver -> R_off -> Gate
    # To make them independent:
    # Branch A: Driver -> R_on -> Gate (Diode d_on in parallel to R_on, cathode to driver)
    # Branch B: Driver -> R_off -> Gate (Diode d_off in parallel to R_off, anode to driver)
    
    # Turn-on path
    drv_pin += r_on[1]
    r_on[2] += gate_pin
    d_on[1] += gate_pin # Anode
    d_on[2] += drv_pin  # Cathode (bypasses R_on during turn-off)
    
    # Turn-off path
    drv_pin += r_off[1]
    r_off[2] += gate_pin
    d_off[1] += drv_pin # Anode
    d_off[2] += gate_pin # Cathode (bypasses R_off during turn-on)

apply_gate_drive(u1[4], qh[1]) # High side
apply_gate_drive(u1[6], ql[1]) # Low side

# --- Output Filter ---
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw_node
l1[7,8,9,10,11,12] += vout

c_out = C_film_T(value="10uF")
c_out[1] += vout
c_out[2] += gnd_sec

c_in = C_film_T(value="10uF")
c_in[1] += vin
c_in[2] += gnd_sec

ERC()
