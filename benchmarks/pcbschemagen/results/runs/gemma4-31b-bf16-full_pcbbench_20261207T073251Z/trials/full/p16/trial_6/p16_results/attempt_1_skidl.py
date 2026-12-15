from skidl import *

# --- Nets ---
# Primary Side
vcc = Net("VCC")
gnd_pri = Net("GND")
pwm_in = Net("PWM")
en_flt_in = Net("EN/FLT")
flt_out = Net("FLT")

# Secondary Side
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
vee_sec = Net("VEE_SEC")
out_h_net = Net("OUTH_NET")
out_l_net = Net("OUTL_NET")
out_final = Net("OUT")
desat_net = Net("DESAT")
clamp_net = Net("CLAMP")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Isolated DC/DC ---
# MGJ2D121505SC: 1:+VIN, 2:-VIN, 5:-VOUT, 6:0V, 7:+VOUT
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vcc
iso_pwr[2] += gnd_pri
iso_pwr[7] += vdd_sec
iso_pwr[6] += gnd_sec
iso_pwr[5] += vee_sec

# --- Isolated Gate Driver ---
# UCC21710
u1 = Part("test", "UCC21710", footprint="test:UCC21710")

# Primary Side Connections
u1[15] += vcc        # VCC
u1[9] += gnd_pri     # GND
u1[10] += pwm_in     # IN+
u1[11] += gnd_pri    # IN- (Tied low for single input)
u1[14] += en_flt_in  # ~RST/EN
u1[13] += flt_out    # ~FLT

# Secondary Side Connections
u1[5] += vdd_sec     # VDD
u1[3] += gnd_sec     # COM
u1[8] += vee_sec     # VEE
u1[2] += desat_net   # OC (Desat)
u1[7] += clamp_net   # CLMPI (Miller Clamp)

# Outputs
u1[4] += out_h_net   # OUTH
u1[6] += out_l_net   # OUTL

# Unused Pins
u1[1] += NC          # AIN
u1[12] += NC         # RDY
u1[16] += NC         # APWM

# --- Gate Resistors ---
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

out_h_net += rg_h[1]
rg_h[2] += out_final

out_l_net += rg_l[1]
rg_l[2] += out_final

# --- Decoupling ---
# Primary decoupling
cp1 = C_0805(value="100nF")
cp1[1] += vcc
cp1[2] += gnd_pri

# Secondary decoupling
cs1 = C_0805(value="100nF")
cs1[1] += vdd_sec
cs1[2] += gnd_sec

ERC()
