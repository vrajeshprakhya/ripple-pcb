from skidl import *

# ---------------- Nets ----------------
vdd   = Net("VDD")
gnd   = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- IC: TPS3808 voltage supervisor / watchdog ----------------
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Power supply pins
u1[6] += vdd      # VDD supply (3.3 V)
u1[2] += gnd      # GND

# Monitored input
u1[5] += sense    # SENSE input monitors the supply rail

# Manual reset input: tie to VDD to disable manual reset
u1[3] += vdd      # MR (active low, internally pulled to VDD)

# Open-drain reset output
u1[1] += reset    # RESET output (active low)

# Delay programming: capacitor from CT to GND (~200 ms delay with 100 nF)
c_ct = C_0805(value="100nF")
u1[4] += c_ct[1]
c_ct[2] += gnd

# ---------------- Decoupling (100 nF between VDD and GND) ----------------
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ---------------- Reset pull-up (open-drain output -> 3.3 V logic high) ----------------
r_reset = R_0805(value="10k")
r_reset[1] += reset
r_reset[2] += vdd

ERC()
