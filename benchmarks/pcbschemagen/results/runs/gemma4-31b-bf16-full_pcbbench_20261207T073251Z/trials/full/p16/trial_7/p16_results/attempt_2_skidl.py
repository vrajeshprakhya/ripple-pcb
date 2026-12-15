from skidl import *

# Define Nets
# Primary Side
vcc = Net("VCC")
gnd_pri = Net("GND_PRI")
pwm = Net("PWM")
en_flt = Net("EN/FLT")
flt_out = Net("FLT")

# Secondary Side
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
vee_sec = Net("VEE_SEC")
out = Net("OUT")
desat = Net("DESAT")
clamp = Net("CLAMP")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC/DC Converter
# Corrected part name to MGJ2D121505SC
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vcc        # +VIN
iso_pwr[2] += gnd_pri    # -VIN
iso_pwr[7] += vdd_sec    # +VOUT (+15V)
iso_pwr[6] += gnd_sec    # 0V
iso_pwr[5] += vee_sec    # -VOUT (-9V)

# Isolated Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")

# Primary Side Connections
u1[15] += vcc            # VCC
u1[9] += gnd_pri         # GND
u1[10] += pwm            # IN+
u1[11] += gnd_pri        # IN- (Single ended PWM)
u1[14] += en_flt         # ~RST/EN
u1[13] += flt_out        # ~FLT
u1[1] += NC              # AIN (unused)
u1[16] += NC             # APWM (unused)
u1[12] += NC             # RDY (unused)

# Secondary Side Connections
u1[5] += vdd_sec         # VDD
u1[3] += gnd_sec         # COM
u1[8] += vee_sec         # VEE
u1[2] += desat           # OC (Desat input)
u1[7] += clamp           # CLMPI (Miller Clamp)

# Output Stage with series resistors
r_outh = R_0805(value="10")
r_outl = R_0805(value="10")

u1[4] += r_outh[1]       # OUTH -> R -> OUT
r_outh[2] += out

u1[6] += r_outl[1]       # OUTL -> R -> OUT
r_outl[2] += out

# Decoupling Capacitors
c_vcc = C_0805(value="100nF")
c_vcc[1] += vcc
c_vcc[2] += gnd_pri

c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd_sec
c_vdd[2] += gnd_sec

c_vee = C_0805(value="100nF")
c_vee[1] += vee_sec
c_vee[2] += gnd_sec

ERC()
