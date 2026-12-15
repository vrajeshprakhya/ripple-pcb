from skidl import *

# ---------------- Nets ----------------
vcc     = Net("VCC")        # 5V primary input
gnd_pri = Net("GND_PRI")    # primary logic ground
gnd_sec = Net("GND_SEC")    # isolated 0V reference
vdd     = Net("VDD")        # isolated +15V
vee     = Net("VEE")        # isolated -9V
pwm     = Net("PWM")        # gate drive PWM input
en_flt  = Net("EN_FLT")     # enable / fault input
out     = Net("OUT")        # gate driver output (series R)
flt     = Net("FLT")        # fault report output
desat   = Net("DESAT")      # DESAT sense input
clamp   = Net("CLAMP")      # Miller clamp output

# ---------------- ICs ----------------
u1  = Part("test", "UCC21710", footprint="test:UCC21710")
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# ---------------- Passives (templates) ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Series gate resistors on OUTH / OUTL
r_outh = R_0805(value="10")
r_outl = R_0805(value="10")

# Decoupling capacitors
c_u1   = C_0805(value="100nF")   # UCC21710 VDD-GND
c_iso  = C_0805(value="100nF")   # isolated DC/DC +VOUT-0V
c_pri  = C_0805(value="100nF")   # primary VCC-GND_PRI

# ---------------- UCC21710 (isolated gate driver) ----------------
u1[1]  += desat          # AIN  -> DESAT sense input
u1[2]  += NC             # OC   -> unused (no MOSFET)
u1[3]  += gnd_pri        # COM  -> primary reference
u1[4]  += r_outh[1]      # OUTH -> series gate resistor
u1[5]  += vdd            # VDD  -> isolated +15V
u1[6]  += r_outl[1]      # OUTL -> series gate resistor
u1[7]  += clamp          # CLMPI -> Miller clamp output
u1[8]  += vee            # VEE  -> isolated -9V
u1[9]  += gnd_pri        # GND  -> primary logic ground
u1[10] += pwm            # IN+  -> PWM input
u1[11] += gnd_pri        # IN-  -> primary logic ground
u1[12] += NC             # RDY  -> unused
u1[13] += flt            # FLT  -> fault report output
u1[14] += en_flt         # RST/EN -> enable input
u1[15] += vcc            # VCC  -> primary 5V
u1[16] += NC             # APWM -> unused

# Series gate resistors to OUT node
r_outh[2] += out
r_outl[2] += out

# ---------------- Isolated bipolar DC/DC (+15 / 0 / -9) ----------------
iso[1] += vcc            # +VIN  -> primary 5V
iso[2] += gnd_pri        # -VIN  -> primary ground
iso[5] += vee            # -VOUT -> isolated -9V
iso[6] += gnd_sec        # 0V    -> isolated 0V reference
iso[7] += vdd            # +VOUT -> isolated +15V

# ---------------- Decoupling ----------------
c_u1[1]  += u1[5]        # UCC21710 VDD
c_u1[2]  += u1[9]        # UCC21710 GND
c_iso[1] += iso[7]       # DC/DC +VOUT
c_iso[2] += iso[6]       # DC/DC 0V
c_pri[1] += vcc          # primary VCC
c_pri[2] += gnd_pri      # primary GND

ERC()
