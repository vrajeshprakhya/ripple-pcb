from skidl import *

# Nets (input/output node names per spec)
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
miso  = Net("MISO")

# Internal control nets for WP# and HOLD#
wp    = Net("WP")
hold  = Net("HOLD")

# --- W25Q64JV flash (SOIC-8) ---
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")
u1[1] += cs        # CS   (active low)
u1[2] += miso      # DO / IO1 (MISO)
u1[3] += wp        # WP# / IO2
u1[4] += gnd       # GND
u1[5] += mosi      # DI / IO0 (MOSI)
u1[6] += sclk      # CLK
u1[7] += hold      # HOLD# / RESET# / IO3
u1[8] += vdd       # VCC

# --- Passive templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Decoupling: 100nF between VCC (pin 8) and GND (pin 4) ---
c1 = C_0805(value="100nF")
c1[1] += u1[8]
c1[2] += u1[4]

# --- CS pull-up (10k to VDD) ---
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# --- WP# pull-up (10k to VDD, keeps write-protect inactive at idle) ---
r_wp = R_0805(value="10k")
vdd += r_wp[1]
wp  += r_wp[2]

# --- HOLD#/RESET# pull-up (10k to VDD, keeps device out of hold at idle) ---
r_hold = R_0805(value="10k")
vdd  += r_hold[1]
hold += r_hold[2]

ERC()
