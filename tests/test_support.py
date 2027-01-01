from test_mod import ROOT, lua_runtime
import unittest

class SupportCapitalTests(unittest.TestCase):
    def test_multiple_donors_overflow_and_reload(self):
        lua = lua_runtime()
        lua.execute("""
        GameEvents = Events
        turn = 8
        Game = {GetCurrentGameTurn=function() return turn end}
        function object(id, kind, progress, remaining)
            local props = {}
            local o = {id=id, kind=kind, progress=progress, remaining=remaining, received=0}
            function o:GetProperty(k) return props[k] end
            function o:SetProperty(k,v) props[k]=v end
            function o:GetID() return self.id end
            function o:GetBuildQueue() return self end
            function o:CurrentlyBuilding() return self.kind end
            function o:AddProgress(amount) self.received=self.received+amount end
            function o:FinishProgress() self.kind=nil end
            return o
        end
        first=object(1,'PROJECT_UE_SUPPORT',10,0)
        second=object(2,'PROJECT_UE_SUPPORT',15,0)
        capital=object(3,'BUILDING_MONUMENT',0,20)
        replacement=object(4,'BUILDING_MONUMENT',0,100)
        cities={first,second,capital,replacement}
        player=object(0)
        function player:IsHuman() return true end
        function player:GetCities() return self end
        function player:GetCapitalCity() return capital end
        function player:Members() return ipairs(cities) end
        Players={[0]=player}
        ExposedMembers={UE_ReadProduction=function(_, id)
            local c=cities[id]
            return {Type=c.kind, Progress=c.progress, Remaining=c.remaining}
        end}
        """)
        source = (ROOT/'Gameplay/SupportCapital.lua').read_text()
        lua.execute(source)
        lua.execute("""
        callbacks.UE_TransferCapitalProduction(0)
        assert(capital.received==20 and player:GetProperty('UE_CAPITAL_PRODUCTION_BANK')==5)
        """)
        lua.execute(source)
        lua.execute("""
        callbacks.UE_TransferCapitalProduction(0)
        assert(capital.received==20)
        capital=replacement
        first.progress=19
        second.kind='UNIT_WARRIOR'
        turn=9
        callbacks.UE_TransferCapitalProduction(0)
        assert(replacement.received==14 and player:GetProperty('UE_CAPITAL_PRODUCTION_BANK')==0)
        """)
