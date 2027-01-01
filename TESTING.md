# Verification

The Lua tests cover routing to the current capital, multiple donors, retaining excess when the capital cannot spend it, and preventing duplicate credits after reload. Existing reconstruction tests check affordability, repair order and immediate UI refresh. Oceans integration tests require a local copy of Oceans and the game assets. A full in-game campaign with both dependencies is still needed.

This build passed 17 checks. Four Oceans-dependent checks were skipped because the local Oceans files or a combined campaign cache were unavailable. The two project definitions were tested against the local Steam game database. Turn timing and overflow still need verification in a live campaign.
