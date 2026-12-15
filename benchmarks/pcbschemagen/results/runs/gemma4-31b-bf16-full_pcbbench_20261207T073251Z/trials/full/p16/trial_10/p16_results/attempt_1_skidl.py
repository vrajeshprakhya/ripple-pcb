from skidl import *

# --- Nets ---
# Primary Side
vcc = Net("VCC")
gnd = Net("GND")
pwm = Net("PWM")
en_flt = Net("EN/FLT")
flt_out = Net("FLT")

# Secondary Side (Isolated)
vdd_sec = Net("VDD")
vee_sec = Net("VEE")
com_sec = Net("COM")
out_node = Net("OUT")
desat_node = Net("DESAT")
clamp_node = Net("CLAMP")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Components ---
# Isolated DC/DC Converter
# Pins: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vcc
u_iso[2] += gnd
u_iso[7] += vdd_sec
u_iso[6] += com_sec
u_iso[5] += vee_sec

# Isolated Gate Driver
# Pins: 1:AIN, 2:OC, 3:COM, 4:OUTH, 5:VDD, 6:OUTL, 7:CLMPI, 8:VEE, 9:GND, 10:IN+, 11:IN-, 12:RDY, 13:FLT, 14:EN, 15:VCC, 16:APWM
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")

# Primary Side Connections
u_drv[15] += vcc
u_drv[9] += gnd
u_drv[10] += pwm
u_drv[11] += gnd
u_drv[14] += en_flt
u_drv[13] += flt_out

# Secondary Side Connections
u_drv[5] += vdd_sec
u_drv[8] += vee_sec
u_drv[3] += com_sec
u_drv[2] += desat_node
u_drv[7] += clamp_node

# Outputs with series resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")
u_drv[4] += rg_h[1]
rg_h[2] += out_node
u_drv[6] += rg_l[1]
rg_l[2] += out_node

# Unused pins
u_drv[1] += NC
u_drv[12] += NC
u_drv[16] += NC

# --- Decoupling ---
# Primary VCC decoupling
cvcc = C_0805(value="100nF")
cvcc[1] += vcc
cvcc[2] += gnd

# Secondary VDD decoupling
cvdd = C_0805(value="100nF")
cvdd[1] += vdd_sec
cvdd[2] += com_sec

# Secondary VEE decoupling
cvee = C_0805(value="100nF")
cvee[1] += com_sec
cvee[2] += vee_sec

# Bulk capacitors for isolated supply
cbulk_p = C_0805(value="1uF")
cbulk_p[1] += vdd_sec
cbulk_p[2] += com_sec

cbulk_n = C_0805(value="1uF")
cbulk_n[1] += com_sec
cbulk_n[2] += vee_sec

ERC()
