from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw = Net("SW")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Power Rails
vdd_pri = Net("VDD_PRI") # Logic supply for driver
vdd_sec = Net("VDD_SEC") # Isolated supply for MOSFETs

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# Isolated DC/DC for Gate Driver Power
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin       # +VIN
iso_pwr[2] += gnd_pri   # -VIN
iso_pwr[7] += vdd_sec   # +VOUT
iso_pwr[6] += gnd_sec   # 0V
iso_pwr[5] += gnd_sec   # -VOUT (connected to GND_SEC for VEE)

# Isolated Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri       # VCC (Assuming VDD_PRI is provided or derived)
u1[9] += gnd_pri        # GND
u1[3] += gnd_sec        # COM
u1[5] += vdd_sec        # VDD
u1[8] += gnd_sec        # VEE
u1[14] += vdd_pri       # RST/EN (Enabled)
u1[10] += pwm_h         # IN+
u1[11] += pwm_l         # IN-

# Unused pins
u1[1] += NC             # AIN
u1[2] += NC             # OC
u1[7] += NC             # CLMPI
u1[12] += NC            # RDY
u1[13] += NC            # FLT
u1[16] += NC            # APWM

# Decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_sec
c_sec[2] += gnd_sec

# MOSFETs
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hs[2] += vin          # Drain
q_hs[3] += sw           # Source

q_ls[2] += sw           # Drain
q_ls[3] += gnd_sec      # Source

# Gate Drive Network - High Side
# Turn-on: u1[4] -> r_h_on -> q_hs[1]
# Turn-off: q_hs[1] -> r_h_off -> u1[4]
r_h_on = R_0805(value="10")
r_h_off = R_0805(value="47")
d_h_on = D_SOD123()
d_h_off = D_SOD123()

u1[4] += r_h_on[1]
u1[4] += d_h_off[2]     # Cathode to driver
r_h_on[2] += q_hs[1]
r_h_on[2] += d_h_on[1]  # Anode to gate
d_h_on[2] += u1[4]      # Cathode to driver
d_h_off[1] += q_hs[1]   # Anode to gate
r_h_off[1] += q_hs[1]
r_h_off[2] += u1[4]

# Gate Drive Network - Low Side
# Turn-on: u1[6] -> r_l_on -> q_ls[1]
# Turn-off: q_ls[1] -> r_l_off -> u1[6]
r_l_on = R_0805(value="10")
r_l_off = R_0805(value="47")
d_l_on = D_SOD123()
d_l_off = D_SOD123()

u1[6] += r_l_on[1]
u1[6] += d_l_off[2]
r_l_on[2] += q_ls[1]
r_l_on[2] += d_l_on[1]
d_l_on[2] += u1[6]
d_l_off[1] += q_ls[1]
r_l_off[1] += q_ls[1]
r_l_off[2] += u1[6]

# Output Filter
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw
l1[7,8,9,10,11,12] += vout

c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

# VDD_PRI supply (assuming a simple 12V source for logic)
vdd_pri_src = Net("VDD_PRI_SRC")
vdd_pri += vdd_pri_src

ERC()
