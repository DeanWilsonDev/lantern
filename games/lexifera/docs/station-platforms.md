# Station platforms at both ends of the move

The move from Maplebrook to Sternheim starts and ends on a platform, and both platforms are part of their hub's open
world: walking onto them needs no load (D-618). They are built to look like two different places, so stepping off the
train feels like having travelled.

| | Maplebrook halt | Sternheim Gleis 1 |
| --- | --- | --- |
| Where | south edge of Maplebrook (`ahornbach`, rows 26 to 31) | north edge of the station quarter (`sternheim-bahnhof`, rows 0 to 11), behind the Hauptbahnhof hall |
| Track | one line, wooden sleepers, rusty rails, weeds (`track`) | two lines, concrete sleepers, shiny rails, contact wire on masts (`citytrack`, `mast`) |
| Platform | low, weathered grey slabs, old stone edge (`stoneedge-north`), yellow safety line (`edgeline-village`) | high concrete (`platformwall-south`), white line and ribbed guide strip (`edgeline-city`) |
| Shelter | timber shelter with a bench (`shelter`), flower boxes (`flowerbox`) | long steel roof on pillars, high above the train (`canopy`) |
| Signs | white MAPLEBROOK board (`stationsign`), the Sundays-only timetable | blue Gleis 1 boards, departure board (`departures`), clock (`clock`) |
| Other | warm village lamps, meadow and trees behind | a red train standing at the platform (`train`, `traincab`), ticket machine, cool platform lamps, a level crossing (`crossing`, `barrier`) |

All the pieces are in `world/station-pieces.nyx`. A map names them in its legend like any other scenery piece.

The arrival (`game/arrival.nyx`) puts the player on Gleis 1 at (14, 9) in `sternheim-bahnhof`, with the friend a step
away. The hall's far door leads to (23, 11) on the platform.

Not built yet: station sounds (track hum, announcements), story P3 on the board.
