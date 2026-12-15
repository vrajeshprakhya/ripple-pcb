from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI") # Logic supply for UCC21710 VCC
vdd_sec = Net("VDD_SEC") # Isolated supply for UCC21710 VDD
vee_sec = Net("VEE_SEC") # Isolated negative rail for UCC21710 VEE

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Isolated Power Supply ---
iso_dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dcdc[1] += vdd_pri    # +VIN
iso_dcdc[2] += gnd_pri    # -VIN
iso_dcdc[7] += vdd_sec    # +VOUT
iso_dcdc[6] += gnd_sec    # 0V
iso_dcdc[5] += vee_sec    # -VOUT

# Decoupling for DC/DC
c_iso_pri = C_0805(value="1uF")
c_iso_pri[1] += vdd_pri
c_iso_pri[2] += gnd_pri

c_iso_sec = C_0805(value="1uF")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri      # VCC
u_drv[9] += gnd_pri       # GND
u_drv[3] += gnd_pri       # COM
u_drv[10] += pwm_h       # IN+
u_drv[11] += pwm_l       # IN-
u_drv[14] += vdd_pri      # RST/EN (Active High)
u_drv[5] += vdd_sec       # VDD
u_drv[8] += vee_sec       # VEE

# Driver Decoupling
c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vdd_pri
c_drv_pri[2] += gnd_pri

c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# --- Power Stage ---
# High Side MOSFET
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vin            # Drain
q_hs[3] += Net("SW")      # Source

# Low Side MOSFET
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += Net("SW")      # Drain
q_ls[3] += gnd_sec        # Source

# --- Gate Drive Networks (Turn-on/off control) ---
# High Side Gate
r_hs_on = R_0805(value="10")
r_hs_off = R_0805(value="10")
d_hs_on = Part("test", "D", footprint="test:D_SOD123")
d_hs_off = Part("test", "D", footprint="test:D_SOD123")

u_drv[4] += r_hs_on[1]     # OUTH -> R_on
u_drv[4] += d_hs_off[1]    # OUTH -> D_off (Anode)
r_hs_on[2] += q_hs[1]       # R_on -> Gate
d_hs_on[2] += q_hs[1]      # D_on (Cathode) -> Gate
d_hs_on[1] += r_hs_off[1]  # D_on (Anode) -> R_off
r_hs_off[2] += u_drv[4]     # R_off -> OUTH
d_hs_off[2] += r_hs_off[1] # D_off (Cathode) -> R_off

# Low Side Gate
r_ls_on = R_0805(value="10")
r_ls_off = R_0805(value="10")
d_ls_on = Part("test", "D", footprint="test:D_SOD123")
d_ls_off = Part("test", "D", footprint="test:D_SOD123")

u_drv[6] += r_ls_on[1]     # OUTL -> R_on
u_drv[6] += d_ls_off[1]    # OUTL -> D_off (Anode)
r_ls_on[2] += q_ls[1]       # R_on -> Gate
d_ls_on[2] += q_ls[1]      # D_on (Cathode) -> Gate
d_ls_on[1] += r_ls_off[1]  # D_on (Anode) -> R_off
r_ls_off[2] += u_drv[6]     # R_off -> OUTL
d_ls_off[2] += r_ls_off[1] # D_off (Cathode) -> R_off

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += Net("SW")
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

# Unused pins
u_drv[1] += NC # AIN
u_drv[2] += NC # OC
u_drv[7] += NC # CLMPI
u_drv[12] += NC # RDY
u_drv[13] += NC # FLT
u_drv[16] += NC # APWM

ERC()
