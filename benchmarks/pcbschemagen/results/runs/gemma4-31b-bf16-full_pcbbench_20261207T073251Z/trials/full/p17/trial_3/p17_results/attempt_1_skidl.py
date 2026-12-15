from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")

# Isolated Power Rails
vdd_sec_h = Net("VDD_SEC_H")
gnd_sec_h = Net("GND_SEC_H")
vee_sec_h = Net("VEE_SEC_H")

vdd_sec_l = Net("VDD_SEC_L")
gnd_sec_l = Net("GND_SEC_L")
vee_sec_l = Net("VEE_SEC_L")

# Primary Logic Power (Assuming 12V derived from VIN for the driver primary side)
vcc_pri = Net("VCC_PRI")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# --- Power Stage ---
sw = Net("SW")
qh = MOSFET()
ql = MOSFET()

qh[2] += vin      # Drain
qh[3] += sw       # Source

ql[2] += sw       # Drain
ql[3] += gnd_pri   # Source (Low side referenced to primary ground for this topology)

# Output Filter
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw
l1[7,8,9,10,11,12] += vout

c_out = C_film(value="10uF")
c_out[1] += vout
c_out[2] += gnd_pri

# --- Isolated Power Supplies ---
# High side supply
iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_h[1] += vin
iso_h[2] += gnd_pri
iso_h[7] += vdd_sec_h
iso_h[6] += gnd_sec_h
iso_h[5] += vee_sec_h

# Low side supply
iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_l[1] += vin
iso_l[2] += gnd_pri
iso_l[7] += vdd_sec_l
iso_l[6] += gnd_sec_l
iso_l[5] += vee_sec_l

# --- Gate Drivers ---
u_h = Part("test", "UCC21710", footprint="test:UCC21710")
u_h[15] += vcc_pri
u_h[9] += gnd_pri
u_h[3] += gnd_pri
u_h[10] += pwm_h
u_h[11] += NC
u_h[14] += vcc_pri # Enable
u_h[5] += vdd_sec_h
u_h[8] += vee_sec_h
u_h[12] += NC
u_h[13] += NC
u_h[1] += NC
u_h[2] += NC
u_h[7] += NC
u_h[16] += NC

u_l = Part("test", "UCC21710", footprint="test:UCC21710")
u_l[15] += vcc_pri
u_l[9] += gnd_pri
u_l[3] += gnd_pri
u_l[10] += pwm_l
u_l[11] += NC
u_l[14] += vcc_pri # Enable
u_l[5] += vdd_sec_l
u_l[8] += vee_sec_l
u_l[12] += NC
u_l[13] += NC
u_l[1] += NC
u_l[2] += NC
u_l[7] += NC
u_l[16] += NC

# Decoupling
c_dec_h = C_0805(value="100nF")
c_dec_h[1] += vdd_sec_h
c_dec_h[2] += gnd_sec_h

c_dec_l = C_0805(value="100nF")
c_dec_l[1] += vdd_sec_l
c_dec_l[2] += gnd_sec_l

# --- Gate Drive Networks (Separate Turn-on/off) ---
def add_gate_drive(driver_pin, mosfet_gate, gnd_ref):
    # Turn-on path
    r_on = R_0805(value="10")
    d_on = D_SOD123()
    
    # Turn-off path
    r_off = R_0805(value="4.7")
    d_off = D_SOD123()
    
    # Connection logic:
    # Driver -> R_on -> Gate; Driver -> R_off -> Gate
    # Diodes ensure R_on is for charging, R_off for discharging
    
    node_drv = Net()
    driver_pin += node_drv
    
    node_gate = Net()
    mosfet_gate += node_gate
    
    # On path
    node_drv += r_on[1]
    r_on[2] += node_gate
    d_on[1] += node_gate # Anode
    d_on[2] += node_drv  # Cathode
    
    # Off path
    node_drv += r_off[1]
    r_off[2] += node_gate
    d_off[1] += node_drv # Anode
    d_off[2] += node_gate # Cathode

# High Side Drive
# Note: High side MOSFET source is at SW, so driver secondary ground must be SW
# Redefining gnd_sec_h to be SW for the high side driver
gnd_sec_h += sw 
add_gate_drive(u_h[4], qh[1], gnd_sec_h)

# Low Side Drive
add_gate_drive(u_l[6], ql[1], gnd_sec_l)
gnd_sec_l += gnd_pri # Low side driver ref to GND

# Primary side decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vcc_pri
c_pri[2] += gnd_pri

ERC()
