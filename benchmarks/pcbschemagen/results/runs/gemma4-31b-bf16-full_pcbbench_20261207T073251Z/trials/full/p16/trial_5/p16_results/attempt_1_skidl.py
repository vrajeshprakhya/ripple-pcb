from skidl import *

# --- Nets ---
# Primary Side
vcc = Net("VCC")
gnd_pri = Net("GND_PRI")
pwm = Net("PWM")
en_flt_in = Net("EN/FLT")
flt_out = Net("FLT")

# Secondary Side
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
vee_sec = Net("VEE_SEC")

# Signal Nets
desat_net = Net("DESAT")
clamp_net = Net("CLAMP")
out_h = Net("OUT_H")
out_l = Net("OUT_L")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Components ---
# Isolated DC/DC for secondary power
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vcc        # +VIN
iso_pwr[2] += gnd_pri     # -VIN
iso_pwr[7] += vdd_sec    # +VOUT (+15V)
iso_pwr[6] += gnd_sec     # 0V
iso_pwr[5] += vee_sec     # -VOUT (-9V)

# Isolated Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vcc            # VCC (Primary)
u1[9] += gnd_pri          # GND (Primary)
u1[10] += pwm            # IN+
u1[11] += gnd_pri         # IN-
u1[14] += en_flt_in       # ~RST/EN
u1[13] += flt_out        # ~FLT

# Secondary Side Connections
u1[5] += vdd_sec          # VDD
u1[3] += gnd_sec          # COM
u1[8] += vee_sec          # VEE
u1[2] += desat_net        # OC (DESAT)
u1[7] += clamp_net        # CLMPI (CLAMP)

# Unused pins
u1[1] += NC               # AIN
u1[12] += NC              # RDY
u1[16] += NC              # APWM

# Gate Resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

u1[4] += rg_h[1]          # OUTH -> Resistor
rg_h[2] += out_h          # Resistor -> OUT_H

u1[6] += rg_l[1]          # OUTL -> Resistor
rg_l[2] += out_l          # Resistor -> OUT_L

# Decoupling Capacitors
c_pri = C_0805(value="100nF")
c_pri[1] += vcc
c_pri[2] += gnd_pri

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_sec
c_sec[2] += gnd_sec

ERC()
