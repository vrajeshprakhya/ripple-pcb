from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd   = Net("VDD")      # 3.3 V supply rail
gnd   = Net("GND")      # ground
sense = Net("SENSE")    # voltage sense node (monitors the rail)
reset = Net("RESET")    # open-drain reset output

# ------------------------------------------------------------------
# IC: TPS3808 voltage supervisor / watchdog
# ------------------------------------------------------------------
u1 = Part("test", "TPS3808", footprint="test:TPS3808")
u1[1] += reset          # RESET  - open-drain output (active low)
u1[2] += gnd            # GND
u1[3] += vdd            # MR     - manual reset, tied high (disabled)
u1[4] += Net("CT")      # CT     - delay-time programming
u1[5] += sense          # SENSE  - voltage sense input
u1[6] += vdd            # VDD    - supply

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# ------------------------------------------------------------------
# Decoupling capacitor: 100 nF between VDD and GND (pin 6 to pin 2)
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ------------------------------------------------------------------
# Delay-programming capacitor on CT (pin 4) to GND.
# ~100 nF gives a reset delay of roughly 100 ms (adjustable by
# changing this value within the 1.25 ms - 10 s range).
# ------------------------------------------------------------------
c2 = C_0805(value="100nF")
c2[1] += u1[4]
c2[2] += gnd

# ------------------------------------------------------------------
# SENSE monitors the 3.3 V rail directly. The TPS3808 compares this
# against its internal reference (variant-selectable threshold).
# ------------------------------------------------------------------
sense += vdd

# ------------------------------------------------------------------
# Pull-up on the open-drain RESET output (pin 1) to VDD.
# ------------------------------------------------------------------
r1 = R_0805(value="10k")
r1[1] += reset
r1[2] += vdd

ERC()
