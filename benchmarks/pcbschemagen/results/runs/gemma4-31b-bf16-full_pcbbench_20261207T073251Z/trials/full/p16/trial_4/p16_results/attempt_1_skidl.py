from skidl import *

# --- Nets ---
# Primary Side
vcc = Net("VCC")
gnd = Net("GND")
pwm = Net("PWM")
en_flt = Net("EN/FLT")

# Secondary Side (Isolated)
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
vee_sec = Net("VEE_SEC")

# Output/Interface Nets
out = Net("OUT")
flt = Net("FLT")
desat = Net("DESAT")
clamp = Net("CLAMP")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Components ---

# Isolated DC/DC Converter
# Pins: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vcc
iso_pwr[2] += gnd
iso_pwr[7] += vdd_sec
iso_pwr[6] += gnd_sec
iso_pwr[5] += vee_sec

# Isolated Gate Driver
# Pins: 1:AIN, 2:OC, 3:COM, 4:OUTH, 5:VDD, 6:OUTL, 7:CLMPI, 8:VEE, 9:GND, 10:IN+, 11:IN-, 12:RDY, 13:FLT, 14:EN, 15:VCC, 16:APWM
u1 = Part("test", "UCC21710", footprint="test:UCC21710")

# Primary side connections
u1[15] += vcc
u1[9] += gnd
u1[10] += pwm
u1[11] += gnd
u1[14] += en_flt
u1[13] += flt

# Secondary side connections
u1[5] += vdd_sec
u1[3] += gnd_sec
u1[8] += vee_sec

# Protection and Monitoring
u1[2] += desat
u1[7] += clamp

# Output Stage with series resistors
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

u1[4] += r_gate_h[1]
r_gate_h[2] += out

u1[6] += r_gate_l[1]
r_gate_l[2] += out

# Unused pins
u1[1] += NC    # AIN
u1[12] += NC   # RDY
u1[16] += NC   # APWM

# --- Decoupling ---
# Primary decoupling
c_vcc = C_0805(value="100nF")
c_vcc[1] += vcc
c_vcc[2] += gnd

# Secondary decoupling
c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd_sec
c_vdd[2] += gnd_sec

c_vee = C_0805(value="100nF")
c_vee[1] += gnd_sec
c_vee[2] += vee_sec

# Bulk capacitance for isolated rails
c_bulk_vdd = C_0805(value="1uF")
c_bulk_vdd[1] += vdd_sec
c_bulk_vdd[2] += gnd_sec

c_bulk_vee = C_0805(value="1uF")
c_bulk_vee[1] += gnd_sec
c_bulk_vee[2] += vee_sec

ERC()
