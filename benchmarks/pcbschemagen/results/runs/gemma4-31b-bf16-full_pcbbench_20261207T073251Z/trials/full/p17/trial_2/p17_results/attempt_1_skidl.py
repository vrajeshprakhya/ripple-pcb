from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW_NODE")

gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI") # Logic supply
vdd_sec = Net("VDD_SEC") # Isolated driver supply

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply for Driver ---
# MGJ2D121505SC: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vdd_pri
iso_pwr[2] += gnd_pri
iso_pwr[6] += gnd_sec
iso_pwr[7] += vdd_sec
iso_pwr[5] += gnd_sec # -VOUT connected to GND_SEC for this application

# --- Gate Driver ---
# UCC21710: 3:COM, 4:OUTH, 5:VDD, 6:OUTL, 9:GND, 10:IN+, 11:IN-, 14:EN, 15:VCC
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri
u1[9] += gnd_pri
u1[14] += vdd_pri # Enable active high
u1[10] += pwm_h
u1[11] += pwm_l
u1[5] += vdd_sec
u1[3] += gnd_sec
u1[1, 2, 7, 12, 13, 16] += NC

# Decoupling for UCC21710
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

# --- Gate Drive Networks (Independent Turn-on/off) ---
def add_gate_drive(driver_pin, mosfet_gate):
    # Resistors
    r_on = R_0805(value="10")
    r_off = R_0805(value="47")
    # Diodes
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Turn-on path: Driver -> R_on -> Gate; D_off bypasses R_off
    driver_pin += r_on[1]
    r_on[2] += mosfet_gate
    
    driver_pin += d_off[1] # Anode
    d_off[2] += mosfet_gate # Cathode (bypasses R_on during turn-off)
    
    driver_pin += r_off[1]
    r_off[2] += mosfet_gate
    
    # Correcting the logic for independent paths:
    # To truly separate: 
    # Path 1: Driver -> R_on -> Gate (with diode preventing turn-off flow)
    # Path 2: Driver -> R_off -> Gate (with diode preventing turn-on flow)
    # Simplified version for SKiDL:
    # Driver -> R_on -> Gate
    # Driver -> D_off -> R_off -> Gate
    # Let's implement a standard split:
    # Driver -> R_on -> Gate
    # Driver -> R_off -> D_on -> Gate (D_on blocks turn-on)
    # Actually, the most robust way:
    # Driver -> R_on -> Gate
    # Driver -> R_off -> Gate
    # With diodes in parallel to resistors.
    
# Redefining gate drive for clarity
def apply_gate_resistors(drv_pin, gate_pin):
    ron = R_0805(value="10")
    roff = R_0805(value="47")
    don = D_SOD123() # Bypass R_off during turn-on
    doff = D_SOD123() # Bypass R_on during turn-off
    
    drv_pin += ron[1]
    ron[2] += gate_pin
    
    drv_pin += doff[1]
    doff[2] += gate_pin
    
    drv_pin += roff[1]
    roff[2] += gate_pin
    
    drv_pin += don[1]
    don[2] += gate_pin

apply_gate_resistors(u1[4], qh[1]) # High side
apply_gate_resistors(u1[6], ql[1]) # Low side

# --- Output Filter ---
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw_node
l1[7,8,9,10,11,12] += vout

c_out = C_film_T(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

c_in = C_film_T(value="1uF")
c_in[1] += vin
c_in[2] += gnd_sec

ERC()
