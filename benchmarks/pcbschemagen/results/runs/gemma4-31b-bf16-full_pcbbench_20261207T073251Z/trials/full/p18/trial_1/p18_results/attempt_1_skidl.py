from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

# Isolation Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI") # Logic supply
vdd_sec = Net("VDD_SEC") # Isolated driver supply
vee_sec = Net("VEE_SEC") # Isolated negative rail

# Power Stage Nets
sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Components ---

# Power Inductor
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
vin += l_boost[1,2,3,4,5,6]
sw_node += l_boost[7,8,9,10,11,12]

# MOSFETs
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-side: Drain to VOUT, Source to SW_NODE
q_high[2] += vout
q_high[3] += sw_node

# Low-side: Drain to SW_NODE, Source to GND_SEC
q_low[2] += sw_node
q_low[3] += gnd_sec

# Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri    # VCC
u_drv[9] += gnd_pri      # GND
u_drv[3] += gnd_pri      # COM
u_drv[14] += vdd_pri     # EN (Active High)
u_drv[10] += pwm_h      # IN+
u_drv[11] += pwm_l      # IN-

# Driver Power (Secondary)
u_drv[5] += vdd_sec     # VDD
u_drv[8] += vee_sec     # VEE

# Isolated DC/DC for Driver Supply
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vin         # +VIN
u_iso[2] += gnd_pri     # -VIN
u_iso[7] += vdd_sec     # +VOUT
u_iso[6] += gnd_sec     # 0V
u_iso[5] += vee_sec     # -VOUT

# Gate Drive Circuitry (Separate Turn-on/off speed)
# High Side
rg_h_on = R_0805(value="10")
rg_h_off = R_0805(value="4.7k")
dg_h_off = D_SOD123()

u_drv[4] += rg_h_on[1]      # OUTH -> Ron
rg_h_on[2] += q_high[1]     # Ron -> Gate
u_drv[4] += dg_h_off[1]     # OUTH -> Doff (Anode)
dg_h_off[2] += rg_h_off[1]  # Doff (Cathode) -> Roff
rg_h_off[2] += q_high[1]    # Roff -> Gate

# Low Side
rg_l_on = R_0805(value="10")
rg_l_off = R_0805(value="4.7k")
dg_l_off = D_SOD123()

u_drv[6] += rg_l_on[1]      # OUTL -> Ron
rg_l_on[2] += q_low[1]      # Ron -> Gate
u_drv[6] += dg_l_off[1]     # OUTL -> Doff (Anode)
dg_l_off[2] += rg_l_off[1]  # Doff (Cathode) -> Roff
rg_l_off[2] += q_low[1]     # Roff -> Gate

# Decoupling Capacitors
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

c_sec_vdd = C_0805(value="100nF")
c_sec_vdd[1] += vdd_sec
c_sec_vdd[2] += gnd_sec

c_sec_vee = C_0805(value="100nF")
c_sec_vee[1] += gnd_sec
c_sec_vee[2] += vee_sec

# Output Filter
c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

# Unused Pins
u_drv[1] += NC # AIN
u_drv[2] += NC # OC
u_drv[7] += NC # CLMPI
u_drv[12] += NC # RDY
u_drv[13] += NC # FLT
u_drv[16] += NC # APWM

ERC()
