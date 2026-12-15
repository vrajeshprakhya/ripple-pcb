from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Power Domains
vdd_pri = Net("VDD_PRI")
gnd_pri = Net("GND_PRI")

vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
vee_sec = Net("VEE_SEC")

sw_node = Net("SW")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Isolated Power Supply ---
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin      # +VIN
iso_pwr[2] += gnd_pri  # -VIN
iso_pwr[7] += vdd_sec  # +VOUT
iso_pwr[6] += gnd_sec  # 0V
iso_pwr[5] += vee_sec  # -VOUT

# Primary side decoupling for DC/DC converter
c_iso_dec = C_0805(value="100nF")
c_iso_dec[1] += vin
c_iso_dec[2] += gnd_pri

# --- Gate Driver ---
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri      # VCC
u1[9] += gnd_pri       # GND
u1[3] += gnd_pri       # COM
u1[14] += vdd_pri      # RST/EN
u1[10] += pwm_h        # IN+
u1[11] += pwm_l        # IN-

# Driver Secondary Power
u1[5] += vdd_sec       # VDD
u1[8] += vee_sec       # VEE
u1[7] += vee_sec       # CLMPI

# Decoupling for Driver
c_dec_pri = C_0805(value="100nF")
c_dec_pri[1] += vdd_pri
c_dec_pri[2] += gnd_pri

c_dec_sec = C_0805(value="100nF")
c_dec_sec[1] += vdd_sec
c_dec_sec[2] += gnd_sec

# --- Power Stage (Half-Bridge) ---
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hs[2] += vin         # Drain
q_hs[3] += sw_node     # Source

q_ls[2] += sw_node     # Drain
q_ls[3] += gnd_sec     # Source

# --- Gate Drive Circuits (Separate Turn-on/off) ---
# High Side Gate
gate_h = Net("GATE_H")
r_on_h = R_0805(value="10")
r_off_h = R_0805(value="4.7k")
d_on_h = D_SOD123()
d_off_h = D_SOD123()

u1[4] += r_on_h[1]      # OUTH -> Ron
u1[4] += r_off_h[1]     # OUTH -> Roff
r_on_h[2] += gate_h
r_off_h[2] += gate_h
d_on_h[1] += r_on_h[1]
d_on_h[2] += r_on_h[2]
d_off_h[1] += r_off_h[2]
d_off_h[2] += r_off_h[1]
q_hs[1] += gate_h

# Low Side Gate
gate_l = Net("GATE_L")
r_on_l = R_0805(value="10")
r_off_l = R_0805(value="4.7k")
d_on_l = D_SOD123()
d_off_l = D_SOD123()

u1[6] += r_on_l[1]      # OUTL -> Ron
u1[6] += r_off_l[1]     # OUTL -> Roff
r_on_l[2] += gate_l
r_off_l[2] += gate_l
d_on_l[1] += r_on_l[1]
d_on_l[2] += r_on_l[2]
d_off_l[1] += r_off_l[2]
d_off_l[2] += r_off_l[1]
q_ls[1] += gate_l

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

# --- Fix for NC Role Conflicts ---
# Assign each unused pin to a unique net to avoid role collisions on __NOCONNECT
u1[1] += Net("NC_AIN")
u1[2] += Net("NC_OC")
u1[12] += Net("NC_RDY")
u1[13] += Net("NC_FLT")
u1[16] += Net("NC_APWM")

ERC()
