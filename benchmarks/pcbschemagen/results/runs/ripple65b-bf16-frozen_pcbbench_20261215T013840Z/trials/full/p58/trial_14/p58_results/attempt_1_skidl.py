from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vdd   = Net("VDD")     # 3.3 V supply rail
gnd   = Net("GND")     # common ground
sense = Net("SENSE")   # threshold-adjusted sense node
reset = Net("RESET")   # open-drain reset output
ct    = Net("CT")      # delay-programming node

# ---------------------------------------------------------------
# TPS3808 voltage supervisor / watchdog
#   Pin 1: RESET (open-drain, active low)
#   Pin 2: GND
#   Pin 3: MR   (manual reset, active low, tied high)
#   Pin 4: CT   (delay programming)
#   Pin 5: SENSE (voltage sense input)
#   Pin 6: VDD  (supply)
# ---------------------------------------------------------------
u1 = Part("test", "TPS3808", footprint="test:TPS3808")
u1[1] += reset    # open-drain reset output
u1[2] += gnd      # ground
u1[3] += vdd      # MR tied to VDD (normal operation)
u1[4] += ct       # delay programming node
u1[5] += sense    # sense input
u1[6] += vdd      # supply

# ---------------------------------------------------------------
# Adjustable threshold divider: V_sense = 3.3V * 100k/(10k+100k) ~= 3.0V
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")    # VDD -> SENSE (upper leg)
r2 = R_0805(value="100k")   # SENSE -> GND (lower leg)

vdd   += r1[1]
r1[2] += sense
sense += r2[1]
r2[2] += gnd

# ---------------------------------------------------------------
# Delay programming capacitor on CT (~100 ms delay)
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
u1[4] += c1[1]
c1[2] += gnd

# ---------------------------------------------------------------
# RESET pull-up (open-drain output needs a pull-up to VDD)
# ---------------------------------------------------------------
r3 = R_0805(value="10k")
reset += r3[1]
r3[2] += vdd

# ---------------------------------------------------------------
# 100 nF decoupling for the TPS3808 (VDD pin 6 to GND pin 2)
# ---------------------------------------------------------------
c2 = C_0805(value="100nF")
u1[6] += c2[1]
c2[2] += gnd

ERC()
