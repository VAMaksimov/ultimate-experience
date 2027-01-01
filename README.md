# Ultimate Experience

By **VAMaksimov**. A Civilization VI mod for Gathering Storm.

- Keeps Sukritact's Oceans content under Better Balanced Game rules.
- **Reconstruction** repairs affordable pillaged districts and buildings immediately. It unlocks at Iron Working and costs 2 Iron to start, 10 per district and 6 per building. Districts are repaired first.
- **Support Capital** unlocks at Guilds. In any other city, select the project to send its production to your current capital each turn until you switch production. Production the capital cannot use yet is saved for its next build. The native project estimate is a placeholder for this ongoing assignment. The projects are intended for solo human play.

Install the mod folder in the game's Mods directory. Enable [Better Balanced Game](https://steamcommunity.com/sharedfiles/filedetails/?id=2865001760), [Sukritact's Oceans](https://steamcommunity.com/sharedfiles/filedetails/?id=2542898147), Rise and Fall, and Gathering Storm. Enable the Oceans game mode when creating a new campaign. Disable Harmony in Diversity and the original reconstruction mod.

Use a **new campaign** for this update. Keep your previous mod build for campaigns you want to continue.

Reconstruction is an original implementation inspired by [RUIVO's Total Reconstruction mod](https://steamcommunity.com/sharedfiles/filedetails/?id=3468617387).

Run the local checks with `python -m unittest discover -s tests -v`. Lua checks require Lupa. Integration checks use the installed game and upstream mods when available.
