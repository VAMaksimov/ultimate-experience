INSERT INTO Types (Type, Kind) VALUES ('PROJECT_UE_SUPPORT', 'KIND_PROJECT');
INSERT INTO Projects (ProjectType, Name, ShortName, Description, Cost, PrereqCivic, UnlocksFromEffect, AdvisorType)
VALUES ('PROJECT_UE_SUPPORT', 'LOC_UE_SUPPORT_NAME', 'LOC_UE_SUPPORT_NAME', 'LOC_UE_SUPPORT_DESCRIPTION',
        10000000, 'CIVIC_GUILDS', 1, 'ADVISOR_GENERIC');

INSERT INTO Modifiers (ModifierId, ModifierType, SubjectRequirementSetId)
VALUES ('UE_ENABLE_SUPPORT', 'MODIFIER_UE_HUMAN_PROJECT', 'UE_HUMAN_PLAYERS');
INSERT INTO ModifierArguments (ModifierId, Name, Value)
VALUES ('UE_ENABLE_SUPPORT', 'ProjectType', 'PROJECT_UE_SUPPORT');
INSERT INTO GameModifiers (ModifierId) VALUES ('UE_ENABLE_SUPPORT');
