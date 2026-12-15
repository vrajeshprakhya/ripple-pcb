from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
pwm   = Net("PWM")      # Input PWM (3.3 V logic)
vcc1  = Net("VCC1")     # Primary supply (3.3 V)
vcc2  = Net("VCC2")     # Secondary +15 V rail
vee2  = Net("VEE2")     # Secondary -9 V rail
out   = Net("OUT")      # Gate drive output

gnd1  = Net("GND1")     # Primary ground domain
gnd2  = Net("GND2")     # Secondary ground domain

# ------------------------------------------------------------------
# Gate resistor (instantiated BEFORE use in driver connections)
# ------------------------------------------------------------------
r_gate = Part("test", "R", value="100", footprint="test:R_0805")

# ------------------------------------------------------------------
# Isolated DC/DC: generates bipolar secondary supply (+15 / 0 / -9)
# ------------------------------------------------------------------
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vcc1          # +VIN  (primary +)
iso[2] += gnd1          # -VIN  (primary -)
iso[5] += vee2          # -VOUT (secondary -9 V)
iso[6] += gnd2          # 0V    (secondary reference)
iso[7] += vcc2          # +VOUT (secondary +15 V)

# ------------------------------------------------------------------
# Isolated gate driver UCC5390E
# ------------------------------------------------------------------
drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
drv[1] += vcc1          # VCC1  primary supply
drv[2] += pwm           # IN+   PWM input
drv[3] += gnd1          # IN-   input reference
drv[4] += gnd1          # GND1  primary ground
drv[5] += vcc2          # VCC2  secondary +15 V
drv[6] += r_gate[1]     # OUT   gate drive output
drv[7] += gnd2          # GND2  secondary ground
drv[8] += vee2          # VEE2  secondary -9 V

# ------------------------------------------------------------------
# Gate resistor output -> OUT net (MOSFET gate, not instantiated)
# ------------------------------------------------------------------
r_gate[2] += out

# ------------------------------------------------------------------
# 100 nF decoupling for every IC (primary and secondary domains)
# ------------------------------------------------------------------
# UCC5390E primary side
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vcc1
c1[2] += gnd1

# UCC5390E secondary side
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vcc2
c2[2] += gnd2

# MGJ2D121505SC primary side
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += vcc1
c3[2] += gnd1

# MGJ2D121505SC secondary side
c4 = Part("test", "C", value="100nF", footprint="test:C_0805")
c4[1] += vcc2
c4[2] += gnd2

ERC()
