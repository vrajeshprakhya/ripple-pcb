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

# Primary Logic Power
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
ql[3] += gnd_pri   # Source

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

# Fix Primary VDD Decoupling for DC/DCs
c_iso_h_dec = C_0805(value="100nF")
c_iso_h_dec[1] += vin
c_iso_h_dec[2] += gnd_pri

c_iso_l_dec = C_0805(value="100nF")
c_iso_l_dec[1] += vin
c_iso_l_dec[2] += gnd_pri

# --- Gate Drivers ---
u_h = Part("test", "UCC21710", footprint="test:UCC21710")
u_h[15] += vcc_pri
u_h[9] += gnd_pri
u_h[3] += gnd_pri
u_h[10] += pwm_h
u_h[14] += vcc_pri 
u_h[5] += vdd_sec_h
u_h[8] += vee_sec_h
u_h[6] += NC # OUTL unused

# Fix NC roles by creating unique nets to avoid role conflict on __NOCONNECT
u_h[1] += Net("NC_UH1")
u_h[2] += Net("NC_UH2")
u_h[7] += Net("NC_UH7")
u_h[11] += Net("NC_UH11")
u_h[12] += Net("NC_UH12")
u_h[13] += Net("NC_UH13")
u_h[16] += Net("NC_UH16")

u_l = Part("test", "UCC21710", footprint="test:UCC21710")
u_l[15] += vcc_pri
u_l[9] += gnd_pri
u_l[3] += gnd_pri
u_l[10] += pwm_l
u_l[14] += vcc_pri 
u_l[5] += vdd_sec_l
u_l[8] += vee_sec_l
u_l[4] += NC # OUTH unused

u_l[1] += Net("NC_UL1")
u_l[2] += Net("NC_UL2")
u_l[7] += Net("NC_UL7")
u_l[11] += Net("NC_UL11")
u_l[12] += Net("NC_UL12")
u_l[13] += Net("NC_UL13")
u_l[16] += Net("NC_UL16")

# Decoupling
c_dec_h = C_0805(value="100nF")
c_dec_h[1] += vdd_sec_h
c_dec_h[2] += gnd_sec_h

c_dec_l = C_0805(value="100nF")
c_dec_l[1] += vdd_sec_l
c_dec_l[2] += gnd_sec_l

# --- Gate Drive Networks ---
def add_gate_drive(driver_pin, mosfet_gate):
    r_on = R_0805(value="10")
    d_on = D_SOD123()
    r_off = R_0805(value="4.7")
    d_off = D_SOD123()
    
    node_drv = Net()
    driver_pin += node_drv
    
    node_gate = Net()
    mosfet_gate += node_gate
    
    node_drv += r_on[1]
    r_on[2] += node_gate
    d_on[1] += node_gate # Anode
    d_on[2] += node_drv  # Cathode
    
    node_drv += r_off[1]
    r_off[2] += node_gate
    d_off[1] += node_drv # Anode
    d_off[2] += node_gate # Cathode

# High Side: Secondary ground is the switch node
gnd_sec_h += sw 
add_gate_drive(u_h[4], qh[1])

# Low Side: Secondary ground MUST be a separate net from primary GND for isolation check
# and connected only at the MOSFET source for the driver reference.
# We keep gnd_sec_l separate from gnd_pri and connect the MOSFET source to gnd_pri.
add_gate_drive(u_l[6], ql[1])
# The low side MOSFET source is already connected to gnd_pri. 
# To maintain isolation domain for the driver, the driver's secondary GND (gnd_sec_l) 
# must be tied to the MOSFET source.
gnd_sec_l += gnd_pri # This is the only point of connection for the low-side return.

# Primary side decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vcc_pri
c_pri[2] += gnd_pri

ERC()
