# GTA V dlclist.xml updater (static version with free user input)
# Adds user-provided DLC mods and overwrites the XML file completely
import os


def main():
    # replace your-path-here with your actual dlc packs path (not the relative path)
    path_to_file = r"your-path-here"

    # Base XML content (existing GTA V DLCs)
    xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<SMandatoryPacksData>
    <Paths>
        <Item>platform:\\dlcPacks\\mpBeach\\</Item>
        <Item>platform:\\dlcPacks\\mpBusiness\\</Item>
        <Item>platform:\\dlcPacks\\mpChristmas\\</Item>
        <Item>platform:\\dlcPacks\\mpValentines\\</Item>
        <Item>platform:\\dlcPacks\\mpBusiness2\\</Item>
        <Item>platform:\\dlcPacks\\mpHipster\\</Item>
        <Item>platform:\\dlcPacks\\mpIndependence\\</Item>
        <Item>platform:\\dlcPacks\\mpPilot\\</Item>
        <Item>platform:\\dlcPacks\\spUpgrade\\</Item>
        <Item>platform:\\dlcPacks\\mpLTS\\</Item>
        <Item>dlcpacks:\\mpheist\\</Item>
        <Item>dlcpacks:\\mppatchesng\\</Item>
        <Item>dlcpacks:\\patchday1ng\\</Item>
        <Item>dlcpacks:\\patchday2ng\\</Item>
        <Item>dlcpacks:\\mpchristmas2\\</Item>
        <Item>dlcpacks:\\patchday2bng\\</Item>
        <Item>dlcpacks:\\patchday3ng\\</Item>
        <Item>dlcpacks:\\patchday4ng\\</Item>
        <Item>dlcpacks:\\mpluxe\\</Item>
        <Item>dlcpacks:\\patchday5ng\\</Item>
        <Item>dlcpacks:\\mpluxe2\\</Item>
        <Item>dlcpacks:\\patchday6ng\\</Item>
        <Item>dlcpacks:\\mpreplay\\</Item>
        <Item>dlcpacks:\\patchday7ng\\</Item>
        <Item>dlcpacks:\\mplowrider\\</Item>
        <Item>dlcpacks:\\mphalloween\\</Item>
        <Item>dlcpacks:\\patchday8ng\\</Item>
        <Item>dlcpacks:\\mpapartment\\</Item>
        <Item>dlcpacks:\\mpxmas_604490\\</Item>
        <Item>dlcpacks:\\mplowrider2\\</Item>
        <Item>dlcpacks:\\mpjanuary2016\\</Item>
        <Item>dlcpacks:\\mpvalentines2\\</Item>
        <Item>dlcpacks:\\patchday9ng\\</Item>
        <Item>dlcpacks:\\mpexecutive\\</Item>
        <Item>dlcpacks:\\patchday10ng\\</Item>
        <Item>dlcpacks:\\mpstunt\\</Item>
        <Item>dlcpacks:\\patchday11ng\\</Item>
        <Item>dlcpacks:\\mpimportexport\\</Item>
        <Item>dlcpacks:\\mpbiker\\</Item>
        <Item>dlcpacks:\\patchday12ng\\</Item>
        <Item>dlcpacks:\\patchday13ng\\</Item>
        <Item>dlcpacks:\\mpspecialraces\\</Item>
        <Item>dlcpacks:\\mpgunrunning\\</Item>
        <Item>dlcpacks:\\mpairraces\\</Item>
        <Item>dlcpacks:\\mpsmuggler\\</Item>
        <Item>dlcpacks:\\patchday14ng\\</Item>
        <Item>dlcpacks:\\patchday15ng\\</Item>
        <Item>dlcpacks:\\patchday16ng\\</Item>
        <Item>dlcpacks:\\lex570\\</Item>
        <Item>dlcpacks:\\bugatti\\</Item>
        <Item>dlcpacks:\\nismo\\</Item>
        <Item>dlcpacks:\\supra\\</Item>
        <Item>dlcpacks:\\m5\\</Item>
"""

    print("=== GTA V DLC XML Updater ===")
    print("Enter your new DLC mods (one per line).")
    print("Example: dlcpacks:\\gtr35\\  or  mycustommod")
    print("When done, press ENTER on an empty line.\n")

    def getting_folder_names(path):
        # get path
        dlcpacks_path = path
        dlc_folders_names = []
        # verify if folder is exsisting
        if not os.path.exists(dlcpacks_path):
            print("no folder exsists")
            return
        counter = 0

        # list for getting the names from the folder into a list
        for i in os.listdir(dlcpacks_path):
            dlc_folders_names.append(i)
            counter += 1
        print(
            "*******************\ntotal counted folder = ",
            counter,
            "\n\n*************************",
        )
        # print(dlc_folders_names)
        return dlc_folders_names

    custom_dlcs = []
    custom_dlcs = getting_folder_names(path_to_file)
    # while True:
    #     dlc = input("Add DLC: ").strip()
    #     if not dlc:
    #         break
    #     custom_dlcs.append(dlc)

    # Add the user DLCs
    for dlc in custom_dlcs:
        xml_content += f"        <Item>dlcpacks:\{dlc}\</Item>\n"

    # Close XML tags
    xml_content += """    </Paths>
</SMandatoryPacksData>
"""

    # Write final XML
    with open("dlclist.txt", "w", encoding="utf-8") as f:
        f.write(xml_content)

    print("\n✅ dlclist.xml has been updated successfully!")
    if custom_dlcs:
        print("Added DLCs:")
        for dlc in custom_dlcs:
            print("  ", dlc)
    else:
        print("No new DLCs added.")


if __name__ == "__main__":
    main()
