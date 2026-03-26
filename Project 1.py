import random
print("CONCRETE CARBON EMISSION TRACKER")
print("Welcome to CONCRETE CARBON EMISSION TRACKER!")

volume_of_concrete = float(input("What is the total volume of the concrete pour (in cubic meters)?\n"))
types_of_cement = (input("Choose the type of cement you are willing to use? OPC-53 , OPC-43, PPC\n"))

if types_of_cement == "OPC-53":
    baseline_OPC53 = 800
    print("Base line factor for OPC-53: 800 kg Co2/m3")
    total_carbon_footprint = volume_of_concrete * baseline_OPC53
    print(f"Total carbon footprint: {total_carbon_footprint}")
elif types_of_cement == "OPC-43":
    baseline_OPC43 = 660
    print("Base line factor for OPC-43: 660 kg Co2/m3")
    total_carbon_footprint = volume_of_concrete * baseline_OPC43
    print(f"Total carbon footprint: {total_carbon_footprint}")
elif types_of_cement == "PPC":
    baseline_PPC = 700
    print("Base line factor for PPC: 700 kg Co2/m3")
    total_carbon_footprint = volume_of_concrete * baseline_PPC
    print(f"Total carbon footprint: {total_carbon_footprint}")
else:
    print("Error: Invalid cement type entered. Please restart the program.")

alternative_type_of_cement = ["Slag Cement", "Fly Ash Blended Cement", "LC3", "Portland Limestone Cement"]
pick = random.choice(alternative_type_of_cement)
if total_carbon_footprint>10000:
    print(f"HIGH ALERT: Emissions exceed sustainable limits! > To reduce your carbon tax liability, consider switching to:{pick}")

if pick == "Slag Cement":
    print("Slag cement, or Ground Granulated Blast-Furnace Slag (GGBFS), enhances concrete by increasing long-term strength, reducing permeability, and improving durability against chemical attacks")
if pick == "LC3":
    print("Limestone Calcined Clay Cement (LC3) is a sustainable, high-performance binder that reduces CO emissions by up to 40% and production energy by roughly 25-30% compared to Ordinary Portland Cement (OPC).")
if pick == "Fly Ash Blended Cement":
    print("Fly ash blended cement improves concrete by increasing long-term strength, enhancing durability against chemical attacks, and boosting workability while reducing water demand, permeability, cracking, and costs")
if pick == "Portland Limestone Cement":
    print("It provides improved workability, lower permeability, and reduces construction costs, making it a sustainable and efficient alternative for concrete production.")








