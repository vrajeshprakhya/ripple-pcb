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
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vcc        # +VIN
u_iso[2] += gnd        # -VIN
u_iso[7] += vdd_sec    # +VOUT (+15V)
u_iso[6] += com_sec    # 0V
u_iso[5] += vee_sec    # -VOUT (-9V)

# Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")

# Primary side connections
u_drv[15] += vcc       # VCC
u_drv[9] += gnd        # GND
u_drv[10] += pwm       # IN+
u_drv[11] += gnd       # IN- (tied low)
u_drv[14] += en_flt    # ~RST/EN
u_drv[13] += flt_out   # ~FLT

# Secondary side connections
u_drv[5] += vdd_sec    # VDD
u_drv[8] += vee_sec    # VEE
u_drv[3] += com_sec    # COM
u_drv[2] += desat_node # OC (DESAT)
u_drv[7] += clamp_node # CLMPI (CLAMP)

# Output Stage with series resistors
r_high = R_0805(value="10")
r_low = R_0805(value="10")

u_drv[4] += r_high[1]  # OUTH -> R -> OUT
r_high[2] += out_node

u_drv[6] += r_low[1]   # OUTL -> R -> OUT
r_low[2] += out_node

# Unused pins
u_drv[1] += NC         # AIN
u_drv[12] += NC        # RDY
u_drv[16] += NC        # APWM

# --- Decoupling and Filtering ---
# Primary decoupling
c_vcc = C_0805(value="100nF")
c_vcc[1] += vcc
c_vcc[2] += gnd

# Secondary decoupling
c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd_sec
c_vdd[2] += com_sec

c_vee = C_0805(value="100nF")
c_vee[1] += com_sec
c_vee[2] += vee_sec

# Bulk caps for isolated supply
c_bulk_p = C_0805(value="1uF")
c_bulk_p[1] += vdd_sec
c_bulk_p[2] += com_sec

c_bulk_n = C_0805(value="1uF")
c_bulk_n[1] += com_sec
c_bulk_n[2] += vee_sec

ERC()
