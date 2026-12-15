from skidl import *

# ---- Nets ----
vdd   = Net("VDD")     # 3.3V supply
gnd   = Net("GND")
sclk  = Net("SCLK")    # SPI clock input
mosi  = Net("MOSI")    # SPI data input (host -> flash)
cs    = Net("CS")      # SPI chip select (active low)
miso  = Net("MISO")    # SPI data output (flash -> host)

# ---- Passive components (defined first so they can be referenced) ----
# Decoupling capacitor (100 nF, VCC <-> GND)
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")

# CS pull-up (10 k, VDD <-> CS)
r_cs = Part("test", "R", value="10k", footprint="test:R_0805")

# WP# pull-up (10 k, VDD <-> WP#)
r_wp = Part("test", "R", value="10k", footprint="test:R_0805")

# HOLD# pull-up (10 k, VDD <-> HOLD#)
r_hold = Part("test", "R", value="10k", footprint="test:R_0805")

# ---- Flash IC ----
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")
u1[8] += vdd           # VCC
u1[4] += gnd           # GND
u1[1] += cs            # CS  (active low)
u1[2] += miso          # DO / IO1 -> MISO (output)
u1[5] += mosi          # DI / IO0 -> MOSI (input)
u1[6] += sclk          # CLK -> SCLK (input)
u1[3] += r_wp[2]       # WP#  -> pulled up (write protection disabled)
u1[7] += r_hold[2]     # HOLD# -> pulled up (normal SPI mode)

# ---- Decoupling capacitor connections ----
c1[1] += vdd
c1[2] += gnd

# ---- CS pull-up connections ----
r_cs[1] += vdd
r_cs[2] += cs

# ---- WP# pull-up connections ----
r_wp[1] += vdd
r_wp[2] += u1[3]

# ---- HOLD# pull-up connections ----
r_hold[1] += vdd
r_hold[2] += u1[7]

ERC()
