local SUPPORT = 'PROJECT_UE_SUPPORT'
local RECONSTRUCTION = 'PROJECT_UE_RECONSTRUCTION'

GameEvents.UE_TransferCapitalProduction.Add(function(playerID)
    local player = Players[playerID]
    local read = ExposedMembers.UE_ReadProduction
    if not player or not player:IsHuman() or not read then return end
    local turn = Game.GetCurrentGameTurn()
    if player:GetProperty('UE_CAPITAL_TRANSFER_TURN') == turn then return end

    local cities = player:GetCities()
    local capital = cities:GetCapitalCity()
    if not capital then return end

    player:SetProperty('UE_CAPITAL_TRANSFER_TURN', turn)
    local bank = player:GetProperty('UE_CAPITAL_PRODUCTION_BANK') or 0
    for _, city in cities:Members() do
        if city:GetBuildQueue():CurrentlyBuilding() == SUPPORT then
            local snapshot = read(playerID, city:GetID())
            if snapshot and snapshot.Type == SUPPORT then
                local previous = city:GetProperty('UE_CAPITAL_PROJECT_PROGRESS') or 0
                local owner = city:GetProperty('UE_CAPITAL_PROJECT_OWNER')
                if owner ~= nil and owner ~= playerID then previous = snapshot.Progress end
                city:SetProperty('UE_CAPITAL_PROJECT_OWNER', playerID)
                city:SetProperty('UE_CAPITAL_PROJECT_PROGRESS', snapshot.Progress)
                if city:GetID() ~= capital:GetID() then
                    bank = bank + math.max(0, snapshot.Progress - previous)
                else
                    -- Never recycle the capital's own production into support.
                    city:GetBuildQueue():FinishProgress()
                    city:SetProperty('UE_CAPITAL_PROJECT_PROGRESS', 0)
                end
            end
        end
    end

    local current = capital:GetBuildQueue():CurrentlyBuilding()
    local snapshot = bank > 0 and current and current ~= SUPPORT and current ~= RECONSTRUCTION
        and read(playerID, capital:GetID())
    if not snapshot or snapshot.Type ~= current or snapshot.Remaining <= 0 then
        player:SetProperty('UE_CAPITAL_PRODUCTION_BANK', bank)
        return
    end
    local amount = math.floor(math.min(bank, snapshot.Remaining))
    player:SetProperty('UE_CAPITAL_PRODUCTION_BANK', bank - amount)
    if amount > 0 then capital:GetBuildQueue():AddProgress(amount) end
end)
