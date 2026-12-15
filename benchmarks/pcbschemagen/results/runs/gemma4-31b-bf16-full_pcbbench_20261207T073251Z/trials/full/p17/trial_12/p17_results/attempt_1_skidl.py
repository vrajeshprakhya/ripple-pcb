from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")

# Isolated Power Nets
vdd_pri = Net("VDD_PRI") # Assuming 12V source for DC/DC
vdd_sec = Net("VDD_SEC")
vee_sec = Net("VEE_SEC")
gnd_sec = Net("GND_SEC")

# Switch Node
sw = Net("SW")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Power Stage
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hs[2] += vin    # Drain
q_hs[3] += sw     # Source

q_ls[2] += sw     # Drain
q_ls[3] += gnd_pri # Source

# 2. Output Filter
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw
l1[7,8,9,10,11,12] += vout

c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_pri

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri  # VCC
u_drv[9] += gnd_pri   # GND
u_drv[3] += gnd_pri   # COM
u_drv[14] += vdd_pri  # EN (Pull high)
u_drv[10] += pwm_h    # IN+
u_drv[11] += pwm_l    # IN-

# Driver Secondary Power
u_drv[5] += vdd_sec   # VDD
u_drv[8] += vee_sec   # VEE

# 4. Isolated DC/DC for Driver
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vdd_pri   # +VIN
u_iso[2] += gnd_pri   # -VIN
u_iso[7] += vdd_sec   # +VOUT
u_iso[6] += gnd_sec   # 0V
u_iso[5] += vee_sec   # -VOUT

# Decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

c_sec_vdd = C_0805(value="100nF")
c_sec_vdd[1] += vdd_sec
c_sec_vdd[2] += gnd_sec

c_sec_vee = C_0805(value="100nF")
c_sec_vee[1] += gnd_sec
c_sec_vee[2] += vee_sec

# 5. Gate Resistor Networks (Turn-on/Turn-off control)
# High Side
r_hs_on = R_0805(value="10")
r_hs_off = R_0805(value="4.7k")
d_hs_on = D_SOD123()
d_hs_off = D_SOD123()

u_drv[4] += r_hs_on[1]     # OUTH -> R_on
u_drv[4] += d_hs_off[1]    # OUTH -> D_off (Anode)
r_hs_on[2] += q_hs[1]      # R_on -> Gate
d_hs_off[2] += r_hs_off[1] # D_off -> R_off
r_hs_off[2] += q_hs[1]     # R_off -> Gate
d_hs_on[1] += q_hs[1]      # Gate -> D_on (Anode)
d_hs_on[2] += u_drv[4]     # D_on -> OUTH

# Low Side
r_ls_on = R_0805(value="10")
r_ls_off = R_0805(value="4.7k")
d_ls_on = D_SOD123()
d_ls_off = D_SOD123()

u_drv[6] += r_ls_on[1]     # OUTL -> R_on
u_drv[6] += d_ls_off[1]    # OUTL -> D_off
r_ls_on[2] += q_ls[1]      # R_on -> Gate
d_ls_off[2] += r_ls_off[1] # D_off -> R_off
r_ls_off[2] += q_ls[1]     # R_off -> Gate
d_ls_on[1] += q_ls[1]      # Gate -> D_on
d_ls_on[2] += u_drv[6]     # D_on -> OUTL

# Unused Pins
u_drv[1] += NC # AIN
u_drv[2] += NC # OC
u_drv[7] += NC # CLMPI
u_drv[12] += NC # RDY
u_drv[13] += NC # FLT
u_drv[16] += NC # APWM

ERC()
