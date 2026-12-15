from skidl import *

# --- Nets ---
vdd   = Net("VDD")
gnd   = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# --- Templates for passives ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Instantiate all passives FIRST ---
# RESET pull-up (open-drain output needs pull-up to VDD)
r1 = R_0805(value="10k")

# CT delay-setting resistor (10k -> mid-range reset delay)
r2 = R_0805(value="10k")

# MR pull-up to VDD (backup for internal pull-up; allows external reset button to GND)
r3 = R_0805(value="10k")

# 100nF decoupling between VDD and GND (required for every IC)
c1 = C_0805(value="100nF")

# --- IC: TPS3808 voltage supervisor / watchdog ---
u1 = Part("test", "TPS3808", footprint="test:TPS3808")
u1[1] += reset        # RESET (open-drain, active low)
u1[2] += gnd          # GND
u1[3] += r3[1]        # MR (manual reset, active low) - pulled up
u1[4] += r2[1]        # CT (delay programming)
u1[5] += sense        # SENSE (monitored rail)
u1[6] += vdd          # VDD (supply)

# --- Wire passives ---
# RESET pull-up: RESET -> r1 -> VDD
r1[1] += reset
r1[2] += vdd

# CT delay-setting resistor: u1[4] -> r2 -> GND
r2[1] += u1[4]
r2[2] += gnd

# MR pull-up: u1[3] -> r3 -> VDD
r3[1] += u1[3]
r3[2] += vdd

# Decoupling: VDD -> c1 -> GND
c1[1] += vdd
c1[2] += gnd

# --- Sense connection: monitor the 3.3V rail ---
sense += vdd

ERC()
