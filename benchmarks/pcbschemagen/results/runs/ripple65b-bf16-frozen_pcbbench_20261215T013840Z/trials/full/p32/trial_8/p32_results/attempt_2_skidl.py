from skidl import *

# ---------- Nets ----------
vdd    = Net("VDD")
gnd    = Net("GND")
sclk   = Net("SCLK")
mosi   = Net("MOSI")
cs     = Net("CS")
vref   = Net("VREF")
vout   = Net("VOUT")
dac_out = Net("DAC_OUT")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Passives (defined before use) ----------
r_series = R_0805(value="1k")     # RC output filter series resistor
c_series = C_0805(value="100nF")  # RC output filter capacitor
r_cs     = R_0805(value="10k")    # CS pull-up
c_dac    = C_0805(value="100nF")  # MCP4921 decoupling
c_op     = C_0805(value="100nF")  # OPA328 decoupling

# ---------- MCP4921: 12-bit SPI DAC ----------
dac = Part("test", "MCP4921", footprint="test:MCP4921")
dac[1] += vdd          # Vdd
dac[2] += cs           # CS (active low)
dac[3] += sclk         # SCK
dac[4] += mosi         # SDI / MOSI
dac[5] += gnd          # LDAC tied to GND -> immediate update
dac[6] += vref         # Vref
dac[7] += gnd          # Vss
dac[8] += dac_out      # DAC analog output

# ---------- OPA328: unity-gain output buffer ----------
op = Part("test", "OPA328", footprint="test:OPA328")
op[1] += r_series[1]   # OUT -> series resistor of RC filter
op[2] += gnd           # V- (negative supply)
op[3] += dac_out       # +IN <- DAC output
op[4] += gnd           # -IN tied to GND (unity gain)
op[5] += vdd           # V+ (positive supply)

# ---------- RC output filter ----------
r_series[2] += vout
c_series[1] += vout
c_series[2] += gnd

# ---------- SPI CS pull-up (10k to VDD) ----------
vdd += r_cs[1]
cs  += r_cs[2]

# ---------- Decoupling capacitors (100nF per IC) ----------
c_dac[1] += vdd
c_dac[2] += gnd

c_op[1] += vdd
c_op[2] += gnd

ERC()
