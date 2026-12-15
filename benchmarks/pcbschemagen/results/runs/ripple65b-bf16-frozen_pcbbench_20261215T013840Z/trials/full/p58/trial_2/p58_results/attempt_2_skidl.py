from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd   = Net("VDD")     # 3.3 V supply rail
gnd   = Net("GND")     # ground
sense = Net("SENSE")   # voltage sense node (divider tap)
reset = Net("RESET")   # open-drain reset output (active low)

# ------------------------------------------------------------------
# Component templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Delay programming capacitor: CT (pin 4) -> GND
# ------------------------------------------------------------------
c_delay = C_0805(value="100nF")
c_delay[2] += gnd

# ------------------------------------------------------------------
# Voltage supervisor IC: TPS3808 (SOT-23-6)
#   1=RESET  2=GND  3=MR  4=CT  5=SENSE  6=VDD
# ------------------------------------------------------------------
u1 = Part("test", "TPS3808", footprint="test:TPS3808")
u1[1] += reset              # open-drain reset output (active low)
u1[2] += gnd                # ground
u1[3] += NC                 # MR: manual reset, unused (internal pull-up to VDD)
u1[4] += c_delay[1]         # CT: delay-time programming
u1[5] += sense              # SENSE: monitors the supply rail
u1[6] += vdd                # VDD: 3.3 V supply

# ------------------------------------------------------------------
# Decoupling capacitor (required for every IC): VDD -> GND
# ------------------------------------------------------------------
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ------------------------------------------------------------------
# Threshold-setting resistor divider on SENSE
#   V_TH ~= 1.2V * (1 + R1/R2);  R1=15k, R2=10k -> V_TH ~= 3.0V
# ------------------------------------------------------------------
r1 = R_0805(value="15k")    # VDD  -> SENSE (upper leg)
r2 = R_0805(value="10k")    # SENSE -> GND  (lower leg)

vdd   += r1[1]
r1[2] += sense
sense += r2[1]
r2[2] += gnd

# ------------------------------------------------------------------
# RESET pull-up: open-drain output pulled to VDD (3.3 V)
# ------------------------------------------------------------------
r_reset = R_0805(value="10k")
r_reset[1] += reset
r_reset[2] += vdd

ERC()
