from skidl import *

# --- Nets Definition ---
# Primary Side
vcc = Net("VCC")
gnd_pri = Net("GND")
pwm_in = Net("PWM")
en_flt_in = Net("EN/FLT")

# Secondary Side (Isolated)
vdd_sec = Net("VDD_SEC")
com_sec = Net("COM_SEC")
vee_sec = Net("VEE_SEC")

# External Interface Nodes
out_node = Net("OUT")
flt_out = Net("FLT")
desat_node = Net("DESAT")
clamp_node = Net("CLAMP")

# --- Component Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Isolated DC/DC Converter ---
# MGJ2D121505SC: [1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT]
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vcc
iso_pwr[2] += gnd_pri
iso_pwr[7] += vdd_sec
iso_pwr[6] += com_sec
iso_pwr[5] += vee_sec

# --- Isolated Gate Driver ---
# UCC21710: [1:AIN, 2:OC, 3:COM, 4:OUTH, 5:VDD, 6:OUTL, 7:CLMPI, 8:VEE, 9:GND, 10:IN+, 11:IN-, 12:RDY, 13:~FLT, 14:~RST/EN, 15:VCC, 16:APWM]
u1 = Part("test", "UCC21710", footprint="test:UCC21710")

# Primary Side Connections
u1[15] += vcc
u1[9] += gnd_pri
u1[10] += pwm_in
u1[11] += gnd_pri
u1[14] += en_flt_in
u1[13] += flt_out

# Secondary Side Connections
u1[5] += vdd_sec
u1[3] += com_sec
u1[8] += vee_sec

# Protection and Sensing
u1[2] += desat_node
u1[7] += clamp_node

# Outputs with series resistors
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

u1[4] += r_gate_h[1]
r_gate_h[2] += out_node

u1[6] += r_gate_l[1]
r_gate_l[2] += out_node

# Unused pins
u1[1] += NC    # AIN
u1[12] += NC   # RDY
u1[16] += NC   # APWM

# --- Decoupling ---
# Primary VCC decoupling
cvcc = C_0805(value="100nF")
cvcc[1] += vcc
cvcc[2] += gnd_pri

# Secondary VDD decoupling
cvdd = C_0805(value="100nF")
cvdd[1] += vdd_sec
cvdd[2] += com_sec

ERC()
