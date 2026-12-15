from skidl import *

# ---- Nets ----
vdd   = Net("VDD")     # 3.3V supply
gnd   = Net("GND")
sclk  = Net("SCLK")    # SPI clock input
mosi  = Net("MOSI")    # SPI data input to flash
cs    = Net("CS")      # SPI chip select (active low)
miso  = Net("MISO")    # SPI data output from flash
wp    = Net("WP")      # Write protect (active low) - pulled up
hold  = Net("HOLD")    # Hold/Reset (active low) - pulled up

# ---- Templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- Flash IC ----
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")
u1[1] += cs          # CS  (active low)
u1[2] += miso        # DO / MISO output
u1[3] += wp          # WP# (active low) - pulled up below
u1[4] += gnd         # GND
u1[5] += mosi        # DI / MOSI input
u1[6] += sclk        # CLK input
u1[7] += hold        # HOLD#/RESET# (active low) - pulled up below
u1[8] += vdd         # VCC

# ---- Decoupling: 100nF between VCC and GND ----
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---- CS pull-up (10k) ----
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# ---- WP# pull-up (10k) ----
r_wp = R_0805(value="10k")
vdd += r_wp[1]
wp  += r_wp[2]

# ---- HOLD#/RESET# pull-up (10k) ----
r_hold = R_0805(value="10k")
vdd += r_hold[1]
hold += r_hold[2]

ERC()
