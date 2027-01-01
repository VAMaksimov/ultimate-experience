-- Production cost and progress are available through the UI context.
ExposedMembers.UE_ReadProduction = function(playerID, cityID)
    local city = CityManager.GetCity(playerID, cityID)
    if not city then return end
    local queue = city:GetBuildQueue()
    local name = queue:CurrentlyBuilding()
    if not name or name == '' then return end
    for _, kind in ipairs({'Project', 'Building', 'District', 'Unit'}) do
        local item = GameInfo[kind .. 's'][name]
        if item then
            local progress = queue['Get' .. kind .. 'Progress'](queue, item.Index)
            local cost = queue['Get' .. kind .. 'Cost'](queue, item.Index)
            return {Type=name, Progress=progress, Remaining=cost-progress}
        end
    end
end

local requestedTurn
local function Transfer()
    local playerID = Game.GetLocalPlayer()
    local turn = Game.GetCurrentGameTurn()
    if playerID < 0 or requestedTurn == turn or not Game.IsAllowStrategicCommands(playerID) then return end
    requestedTurn = turn
    UI.RequestPlayerOperation(playerID, PlayerOperations.EXECUTE_SCRIPT, {OnStart='UE_TransferCapitalProduction'})
end

Events.PlayerTurnActivated.Add(function(playerID)
    if playerID == Game.GetLocalPlayer() then Transfer() end
end)

-- Refresh any open city view after the gameplay script finishes rebuilding.
local revisions = {}
local function RefreshRepairs()
    local selected = UI.GetHeadSelectedCity()
    if not selected or selected:GetOwner() ~= Game.GetLocalPlayer() then return end
    local id = selected:GetID()
    local revision = selected:GetProperty('UE_REPAIR_REVISION') or 0
    if revision == (revisions[id] or 0) then return end
    revisions[id] = revision
    LuaEvents.RefreshCityPanel()
    LuaEvents.CityPanelTabRefresh()
    local panel = ContextPtr:LookUpControl('/InGame/ProductionPanel')
    if panel and not panel:IsHidden() then
        LuaEvents.CQUI_ProductionPanel_CityviewDisable()
        LuaEvents.CQUI_ProductionPanel_CityviewEnable()
    end
end

local function OnPublish()
    Transfer()
    RefreshRepairs()
end
Events.GameCoreEventPublishComplete.Add(OnPublish)
Events.LoadGameViewStateDone.Add(OnPublish)
