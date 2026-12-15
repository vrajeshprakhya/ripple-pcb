from skidl import *

# --- Nets ---
# Primary Side
vcc = Net("VCC")
gnd_pri = Net("GND_PRI")
pwm = Net("PWM")
en_flt_in = Net("EN/FLT")
flt_out = Net("FLT")

# Secondary Side
vdd_sec = Net("VDD")
vee_sec = Net("VEE")
com_sec = Net("COM")
out_h_net = Net("OUT_H")
out_l_net = Net("OUT_L")
desat_net = Net("DESAT")
clamp_net = Net("CLAMP")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Components ---
# Isolated DC/DC Converter
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vcc       # +VIN
iso_pwr[2] += gnd_pri   # -VIN
iso_pwr[7] += vdd_sec   # +VOUT (+15V)
iso_pwr[6] += com_sec   # 0V (Secondary GND)
iso_pwr[5] += vee_sec   # -VOUT (-9V)

# Isolated Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")

# Primary Side Connections
u1[15] += vcc           # VCC
u1[9] += gnd_pri        # GND
u1[10] += pwm           # IN+
u1[11] += gnd_pri       # IN- (Tie to GND for single-ended)
u1[14] += en_flt_in     # ~RST/EN
u1[13] += flt_out       # ~FLT

# Secondary Side Connections
u1[5] += vdd_sec        # VDD
u1[8] += vee_sec        # VEE
u1[3] += com_sec        # COM
u1[2] += desat_net      # OC (Desat)
u1[7] += clamp_net      # CLMPI (Miller Clamp)

# Driver Outputs with series resistors
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

u1[4] += r_gate_h[1]
r_gate_h[2] += out_h_net # OUTH -> OUT

u1[6] += r_gate_l[1]
r_gate_l[2] += out_l_net # OUTL -> OUT

# Unused Pins
u1[1] += NC             # AIN
u1[12] += NC            # RDY
u1[16] += NC            # APWM

# --- Decoupling ---
c_vcc = C_0805(value="100nF")
c_vcc[1] += vcc
c_vcc[2] += gnd_pri

c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd_sec
c_vdd[2] += com_sec

ERC()
