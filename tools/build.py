from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

def build():

    mod = ET.Element('Mod', id='5184c35b-e181-4bf9-8f7a-fdba61ae38a2', version='5')
    props = ET.SubElement(mod,'Properties')
    description = ("BBG and Sukritact's Oceans compatibility, instant Reconstruction, and Support Capital at Guilds. "
                   "Reconstruction is an original implementation inspired by RUIVO's Total Reconstruction mod: "
                   "https://steamcommunity.com/sharedfiles/filedetails/?id=3468617387")
    for name,value in {'Name':'Ultimate Experience','Description':description,'Authors':'VAMaksimov','AffectsSavedGames':'1','CompatibleVersions':'2.0'}.items():
        ET.SubElement(props,name).text=value
    deps = ET.SubElement(mod,'Dependencies')
    ET.SubElement(deps,'Mod',id='4922ba47-61e1-4b15-9281-db996b14522d',title="Sukritact's Oceans")
    ET.SubElement(deps,'Mod',id='cb84075d-5007-4207-b662-c35a5f7be260',title='Better Balanced Game')
    ET.SubElement(deps,'Mod',id='4873eb62-8ccc-4574-b784-dda455e74e68',title='Gathering Storm')
    ET.SubElement(deps,'Mod',id='1B28771A-C749-434B-9053-D1380C553DE9',title='Rise and Fall')
    blocks=ET.SubElement(mod,'Blocks')
    ET.SubElement(blocks,'Mod',id='521b8777-0977-4859-a5ee-3e411a732e5c',title='Harmony in Diversity')
    ET.SubElement(blocks,'Mod',id='d965087e-512b-4efc-ab2e-54273324a55d',title='Total Reconstruction')
    criteria = ET.SubElement(ET.SubElement(mod,'ActionCriteria'),'Criteria',id='UE_Oceans')
    match = ET.SubElement(criteria,'ConfigurationValueMatches')
    for k,v in {'Group':'Game','ConfigurationId':'GAMEMODE_SUK_OCEANS','Value':'1'}.items(): ET.SubElement(match,k).text=v
    actions=ET.SubElement(mod,'InGameActions')
    def action(kind, name, files=(), order=None, criterion=None, **properties):
        node=ET.SubElement(actions,kind,id=name)
        if order is not None: properties['LoadOrder']=str(order)
        if properties:
            p=ET.SubElement(node,'Properties')
            for k,v in properties.items(): ET.SubElement(p,k).text=v
        if criterion: ET.SubElement(node,'Criteria').text=criterion
        for file in files: ET.SubElement(node,'File').text=file
    action('UpdateDatabase','UE_Capture', ['Data/OceansCapture.sql'],4,'UE_Oceans')
    action('UpdateDatabase','UE_Restore', ['Data/OceansRestore.sql'],8,'UE_Oceans')
    action('UpdateText','UE_TextCapture', ['Text/OceansCapture.sql'],4,'UE_Oceans')
    action('UpdateText','UE_TextRestore', ['Text/OceansRestore.sql'],8,'UE_Oceans')
    action('UpdateDatabase','UE_Reconstruction',['Data/Reconstruction.sql'],200000000)
    action('UpdateDatabase','UE_SupportCapital',['Data/SupportCapital.sql'],200000001)
    action('UpdateText','UE_Text',['Text/English.xml'],20000)
    action('UpdateIcons','UE_Icons',['UI/Icons.sql'],20000)
    action('AddGameplayScripts','UE_Gameplay',['Gameplay/Reconstruction.lua','Gameplay/SupportCapital.lua'],20000)
    action('AddUserInterfaces','UE_Refresh',['UI/RepairRefresh.xml'],20000,Context='InGame')
    files=ET.SubElement(mod,'Files')
    for sub in ['Data','Gameplay','Text','UI']:
        for p in sorted((ROOT/sub).iterdir()):
            if p.is_file(): ET.SubElement(files,'File').text=p.relative_to(ROOT).as_posix()
    ET.indent(mod)
    ET.ElementTree(mod).write(ROOT/'UltimateExperience.modinfo',encoding='utf-8',xml_declaration=True)
    print('Manifest built.')

if __name__=='__main__': build()
