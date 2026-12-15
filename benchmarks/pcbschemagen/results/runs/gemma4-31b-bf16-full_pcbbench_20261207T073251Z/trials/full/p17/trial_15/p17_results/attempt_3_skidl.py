from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Driver Power
vcc_pri = Net("VCC_PRI") 
vdd_sec = Net("VDD_SEC") 
vee_sec = Net("VEE_SEC") 

# Power Stage
sw = Net("SW")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Components ---

# Isolated DC/DC for Driver Power
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin       # +VIN
iso_pwr[2] += gnd_pri   # -VIN
iso_pwr[7] += vdd_sec   # +VOUT
iso_pwr[6] += gnd_sec   # 0V
iso_pwr[5] += vee_sec   # -VOUT

# Decoupling for DC/DC Primary (Fixes missing decoupling error)
c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vin
c_iso_pri[2] += gnd_pri

# Isolated Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vcc_pri       # VCC
u1[9] += gnd_pri        # GND
u1[3] += gnd_pri        # COM
u1[10] += pwm_h         # IN+
u1[11] += pwm_l         # IN-
u1[14] += vcc_pri       # RST/EN
u1[5] += vdd_sec        # VDD
u1[8] += vee_sec        # VEE

# Fix NC role conflicts: Assign each sense/analog pin to its own unique net
u1[1] += Net("SENSE_PLUS")
u1[2] += Net("SENSE_MINUS_1")
u1[7] += Net("SENSE_MINUS_2")
u1[12] += Net("RDY_NET")
u1[13] += Net("FLT_NET")
u1[16] += Net("APWM_NET")

# Decoupling for Driver
c_vcc = C_0805(value="100nF")
c_vcc[1] += vcc_pri
c_vcc[2] += gnd_pri

c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd_sec
c_vdd[2] += vee_sec

# MOSFETs
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hs[2] += vin          # Drain
q_hs[3] += sw           # Source

q_ls[2] += sw           # Drain
q_ls[3] += gnd_sec      # Source

# Gate Drive Networks (Separate Turn-on/off)
# High Side
r_hs_on = R_0805(value="10")
r_hs_off = R_0805(value="4.7")
d_hs_off = D_SOD123()

u1[4] += r_hs_on[1]     # OUTH -> Ron
u1[4] += d_hs_off[1]    # OUTH -> Doff (Anode)
d_hs_off[2] += r_hs_off[1] 
r_hs_on[2] += q_hs[1]   # Ron -> Gate
r_hs_off[2] += q_hs[1]  # Roff -> Gate

# Low Side
r_ls_on = R_0805(value="10")
r_ls_off = R_0805(value="4.7")
d_ls_off = D_SOD123()

u1[6] += r_ls_on[1]     # OUTL -> Ron
u1[6] += d_ls_off[1]    # OUTL -> Doff (Anode)
d_ls_off[2] += r_ls_off[1] 
r_ls_on[2] += q_ls[1]   # Ron -> Gate
r_ls_off[2] += q_ls[1]  # Roff -> Gate

# Output Filter
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw
l1[7,8,9,10,11,12] += vout

c_out = C_0805(value="100uF")
c_out[1] += vout
c_out[2] += gnd_sec

# Logic Supply for VCC_PRI
r_vcc_div1 = R_0805(value="100k")
r_vcc_div2 = R_0805(value="10k")
vin += r_vcc_div1[1]
r_vcc_div1[2] += vcc_pri
vcc_pri += r_vcc_div2[1]
r_vcc_div2[2] += gnd_pri

ERC()
