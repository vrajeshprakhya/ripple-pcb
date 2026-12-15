from skidl import *

# Nets
vin_50v = Net("VIN_50V")
v_5v = Net("V_5V")
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
line_in = Net("LINE_IN")
line_out = Net("LINE_OUT")
isns_iso = Net("ISNS_ISO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Buck Regulator: TPS54302
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin_50v
u_buck[1] += gnd_iso
u_buck[5] += NC # EN floating = enabled

# Buck components
l_sw = L_0805(value="10uH")
u_buck[2] += l_sw[1]
l_sw[2] += v_5v

c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# Feedback divider for ~4.5V-5V
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v_5v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd_iso

# LDO: TLV1117-33
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v_5v
u_ldo[1] += gnd_iso
u_ldo[2, 4] += vdd_iso

# Current Sensor: ACS37010
u_sensor = Part("test", "ACS37010", footprint="test:ACS37010")
u_sensor[1] += line_in
u_sensor[4] += line_out
u_sensor[8] += vdd_iso
u_sensor[6] += vdd_iso # VREF
u_sensor[5] += gnd_iso
u_sensor[7] += isns_iso

# Decoupling and Filtering
c_in = C_0805(value="10uF")
c_in[1] += vin_50v
c_in[2] += gnd_iso

c_5v = C_0805(value="10uF")
c_5v[1] += v_5v
c_5v[2] += gnd_iso

c_iso_dec = C_0805(value="100nF")
c_iso_dec[1] += vdd_iso
c_iso_dec[2] += gnd_iso

c_ldo_dec = C_0805(value="100nF")
c_ldo_dec[1] += vdd_iso
c_ldo_dec[2] += gnd_iso

ERC()
