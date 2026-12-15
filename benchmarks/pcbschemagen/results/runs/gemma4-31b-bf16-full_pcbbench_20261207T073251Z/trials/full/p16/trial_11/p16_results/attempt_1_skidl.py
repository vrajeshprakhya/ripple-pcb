from skidl import *

# Define Nets - Primary Side
pwm_in = Net("PWM")
vcc = Net("VCC")
en_flt_in = Net("EN/FLT")
gnd_pri = Net("GND")

# Define Nets - Secondary Side
vdd_sec = Net("VDD")
vee_sec = Net("VEE")
com_sec = Net("COM")

# Define Output/Sense Nets
out_h_net = Net("OUT_H")
out_l_net = Net("OUT_L")
flt_out = Net("FLT")
desat_in = Net("DESAT")
clamp_in = Net("CLAMP")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC/DC Converter
# Pins: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vcc
u_iso[2] += gnd_pri
u_iso[7] += vdd_sec
u_iso[6] += com_sec
u_iso[5] += vee_sec

# Isolated Gate Driver
# Pins: 1:AIN, 2:OC, 3:COM, 4:OUTH, 5:VDD, 6:OUTL, 7:CLMPI, 8:VEE, 9:GND, 10:IN+, 11:IN-, 12:RDY, 13:FLT, 14:EN, 15:VCC, 16:APWM
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")

# Primary Side Connections
u_drv[15] += vcc
u_drv[9] += gnd_pri
u_drv[10] += pwm_in
u_drv[11] += gnd_pri
u_drv[14] += en_flt_in
u_drv[13] += flt_out

# Secondary Side Connections
u_drv[5] += vdd_sec
u_drv[3] += com_sec
u_drv[8] += vee_sec

# Protection and Sense
u_drv[2] += desat_in
u_drv[7] += clamp_in

# Driver Outputs with Series Resistors
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

u_drv[4] += r_gate_h[1]
r_gate_h[2] += out_h_net

u_drv[6] += r_gate_l[1]
r_gate_l[2] += out_l_net

# Unused Pins
u_drv[1] += NC    # AIN
u_drv[12] += NC   # RDY
u_drv[16] += NC   # APWM

# Decoupling Capacitors
c_vcc = C_0805(value="100nF")
c_vcc[1] += vcc
c_vcc[2] += gnd_pri

c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd_sec
c_vdd[2] += com_sec

ERC()
