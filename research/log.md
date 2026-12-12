# Daily miss research (NBA)

Written by scripts/miss_research.py after each day is graded. A candidate stat is only worth adding to the model when it passes every check: same direction in every third of the season, lower error on held-out games, and our side losing more than it wins when the stat disagrees with it. PrizePicks lines are only used to grade.

## 2026-11-29

Graded picks at 55%+: 187-148 that day. Tested against 17,633 past projections (2,255 live, the rest replayed) and 335 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 13 miss(es) (does not pass every check yet)
- fg_pct_luck on REB: 6 miss(es) (does not pass every check yet)
- minutes_trend on PRA: 4 miss(es) (does not pass every check yet)
- minutes_trend on REB: 2 miss(es) (does not pass every check yet)

**Each miss:**
- Ayo Dosunmu UNDER 5.5 AST (82%, proj 3.9, actual 6): no stable stat pointed the other way
- Bones Hyland UNDER 2.5 REB (79%, proj 1.8, actual 4): minutes_trend, volatility
- Ja'Kobe Walter UNDER 19.5 PRA (79%, proj 16.0, actual 21): no stable stat pointed the other way
- Keldon Johnson OVER 4.0 REB (76%, proj 5.6, actual 2): fg_pct_luck
- Ayo Dosunmu UNDER 4.5 REB (76%, proj 4.0, actual 6): volatility
- Kris Murray UNDER 12.5 PRA (75%, proj 8.0, actual 19): minutes_trend
- Cam Spencer OVER 19.5 PRA (74%, proj 22.8, actual 16): no stable stat pointed the other way
- Ja'Kobe Walter UNDER 13.5 PTS (74%, proj 10.4, actual 15): no stable stat pointed the other way
- Ziaire Williams OVER 6.0 PTS (74%, proj 8.0, actual 5): no stable stat pointed the other way
- Draymond Green OVER 5.0 AST (73%, proj 6.4, actual 2): no stable stat pointed the other way
- Emanuel Sharp UNDER 10.5 PRA (73%, proj 7.4, actual 13): no stable stat pointed the other way
- Jrue Holiday OVER 3.5 REB (73%, proj 4.2, actual 3): no stable stat pointed the other way
- De'Anthony Melton UNDER 3.5 AST (73%, proj 3.3, actual 9): no stable stat pointed the other way
- Josh Green UNDER 5.5 PTS (72%, proj 4.9, actual 6): no stable stat pointed the other way
- Jalen Suggs UNDER 1.5 3PM (71%, proj 1.4, actual 3): no stable stat pointed the other way
- Jarrett Allen UNDER 8.5 REB (71%, proj 8.1, actual 11): volatility
- Devin Booker OVER 5.0 AST (71%, proj 5.6, actual 2): no stable stat pointed the other way
- Collin Gillespie UNDER 3.5 AST (70%, proj 3.7, actual 5): no stable stat pointed the other way
- Donovan Mitchell UNDER 5.0 AST (70%, proj 5.3, actual 9): no stable stat pointed the other way
- Scoot Henderson UNDER 20.5 PRA (70%, proj 18.4, actual 29): no stable stat pointed the other way
- Emanuel Sharp UNDER 6.5 PTS (69%, proj 5.2, actual 9): no stable stat pointed the other way
- Isaiah Joe UNDER 15.5 PTS (69%, proj 13.1, actual 23): no stable stat pointed the other way
- Kris Murray UNDER 6.5 PTS (69%, proj 4.3, actual 15): no stable stat pointed the other way
- Ziaire Williams OVER 9.5 PRA (69%, proj 11.5, actual 9): no stable stat pointed the other way
- Jamal Murray OVER 4.0 REB (67%, proj 4.6, actual 3): no stable stat pointed the other way
- Taylor Hendricks UNDER 14.5 PRA (67%, proj 13.5, actual 17): minutes_trend
- Cam Spencer OVER 1.5 3PM (67%, proj 2.2, actual 1): no stable stat pointed the other way
- Quentin Grimes OVER 2.5 REB (66%, proj 3.3, actual 1): no stable stat pointed the other way
- Jarrett Allen UNDER 23.5 PRA (66%, proj 22.3, actual 34): no stable stat pointed the other way
- Keaton Wagler OVER 7.5 PTS (66%, proj 9.4, actual 4): no stable stat pointed the other way
- Saddiq Bey OVER 21.5 PRA (66%, proj 23.5, actual 18): no stable stat pointed the other way
- Karl-Anthony Towns OVER 13.0 REB (65%, proj 14.0, actual 11): no stable stat pointed the other way
- Deni Avdija OVER 39.5 PRA (65%, proj 41.5, actual 14): no stable stat pointed the other way
- Bones Hyland UNDER 21.5 PRA (65%, proj 17.3, actual 23): minutes_trend
- Paul George OVER 2.5 3PM (65%, proj 3.2, actual 1): no stable stat pointed the other way
- Keaton Wagler OVER 12.5 PRA (65%, proj 14.6, actual 10): no stable stat pointed the other way
- Cam Spencer OVER 11.5 PTS (64%, proj 13.7, actual 6): no stable stat pointed the other way
- Jonathan Kuminga UNDER 1.5 3PM (64%, proj 1.4, actual 2): no stable stat pointed the other way
- Keldon Johnson UNDER 0.5 3PM (64%, proj 0.6, actual 1): no stable stat pointed the other way
- Keldon Johnson OVER 13.5 PRA (64%, proj 16.8, actual 12): no stable stat pointed the other way
- Isaiah Stewart UNDER 0.5 3PM (64%, proj 0.7, actual 2): no stable stat pointed the other way
- Giannis Antetokounmpo UNDER 48.5 PRA (64%, proj 44.9, actual 49): no stable stat pointed the other way
- Franz Wagner UNDER 24.5 PTS (64%, proj 23.8, actual 31): no stable stat pointed the other way
- Isaiah Joe UNDER 19.5 PRA (64%, proj 16.8, actual 29): minutes_trend
- Bones Hyland UNDER 2.5 3PM (63%, proj 2.3, actual 3): no stable stat pointed the other way
- De'Anthony Melton UNDER 4.0 REB (63%, proj 3.8, actual 6): volatility
- Dillon Brooks OVER 3.5 REB (63%, proj 3.8, actual 2): no stable stat pointed the other way
- Isaiah Stewart UNDER 3.5 REB (63%, proj 3.1, actual 7): volatility
- Ayo Dosunmu UNDER 30.5 PRA (63%, proj 26.8, actual 46): no stable stat pointed the other way
- Saddiq Bey OVER 15.0 PTS (63%, proj 15.8, actual 6): no stable stat pointed the other way
- Cedric Coward UNDER 3.5 AST (63%, proj 3.1, actual 4): no stable stat pointed the other way
- De'Andre Hunter OVER 15.0 PTS (63%, proj 16.0, actual 4): no stable stat pointed the other way
- Jayson Tatum OVER 38.5 PRA (63%, proj 40.6, actual 37): no stable stat pointed the other way
- Jalen Suggs UNDER 10.5 PTS (63%, proj 9.5, actual 11): no stable stat pointed the other way
- Miles Bridges OVER 22.5 PRA (63%, proj 24.1, actual 22): no stable stat pointed the other way
- Bones Hyland UNDER 14.5 PTS (63%, proj 11.9, actual 15): no stable stat pointed the other way
- Sidy Cissoko UNDER 8.5 PTS (62%, proj 9.0, actual 18): no stable stat pointed the other way
- Austin Reaves UNDER 4.5 AST (62%, proj 4.4, actual 6): no stable stat pointed the other way
- Davion Mitchell OVER 14.5 PTS (62%, proj 16.1, actual 14): no stable stat pointed the other way
- Herbert Jones OVER 13.5 PRA (62%, proj 13.6, actual 9): no stable stat pointed the other way
- Luguentz Dort UNDER 1.5 3PM (62%, proj 1.7, actual 3): no stable stat pointed the other way
- Pelle Larsson UNDER 3.0 REB (62%, proj 3.3, actual 4): fg_pct_luck, volatility
- Franz Wagner UNDER 38.5 PRA (62%, proj 37.4, actual 44): no stable stat pointed the other way
- Deni Avdija OVER 25.5 PTS (62%, proj 27.3, actual 7): no stable stat pointed the other way
- Charles Bassey UNDER 7.5 REB (62%, proj 7.1, actual 12): minutes_trend, volatility
- Bam Adebayo OVER 31.5 PRA (62%, proj 33.3, actual 31): no stable stat pointed the other way
- Taylor Hendricks UNDER 8.5 PTS (61%, proj 8.5, actual 14): no stable stat pointed the other way
- Cam Spencer UNDER 2.5 REB (61%, proj 3.0, actual 4): volatility
- Nickeil Alexander-Walker OVER 25.5 PRA (61%, proj 27.5, actual 23): no stable stat pointed the other way
- Anthony Black UNDER 4.5 AST (61%, proj 4.6, actual 5): no stable stat pointed the other way
- Luka Doncic UNDER 4.5 3PM (61%, proj 4.2, actual 6): no stable stat pointed the other way
- Max Strus OVER 3.5 REB (61%, proj 4.0, actual 3): no stable stat pointed the other way
- Scoot Henderson UNDER 2.5 REB (61%, proj 2.7, actual 5): fg_pct_luck, volatility
- Ace Bailey UNDER 20.5 PRA (61%, proj 20.0, actual 27): no stable stat pointed the other way
- Devin Vassell OVER 18.5 PRA (61%, proj 18.6, actual 13): no stable stat pointed the other way
- Tristan da Silva UNDER 3.5 REB (61%, proj 3.8, actual 4): fg_pct_luck, volatility
- Wendell Carter Jr. UNDER 8.5 REB (61%, proj 8.5, actual 10): volatility
- James Harden OVER 2.5 3PM (61%, proj 3.1, actual 2): no stable stat pointed the other way
- Jalen Green UNDER 14.5 PTS (61%, proj 13.6, actual 15): no stable stat pointed the other way
- Max Strus UNDER 13.5 PRA (61%, proj 15.1, actual 19): no stable stat pointed the other way
- Darius Acuff Jr. UNDER 35.5 PRA (60%, proj 34.5, actual 42): no stable stat pointed the other way
- Neemias Queta OVER 21.5 PRA (60%, proj 23.4, actual 18): no stable stat pointed the other way
- Scoot Henderson UNDER 14.5 PTS (60%, proj 13.2, actual 20): no stable stat pointed the other way
- Christian Braun OVER 11.5 PTS (60%, proj 13.4, actual 11): no stable stat pointed the other way
- Ayo Dosunmu UNDER 19.5 PTS (60%, proj 18.9, actual 34): no stable stat pointed the other way
- Darius Acuff Jr. UNDER 24.5 PTS (60%, proj 23.9, actual 31): no stable stat pointed the other way
- James Harden OVER 5.0 REB (60%, proj 4.8, actual 4): no stable stat pointed the other way
- Tristan da Silva OVER 10.5 PTS (60%, proj 13.5, actual 9): no stable stat pointed the other way
- Ausar Thompson UNDER 24.5 PRA (60%, proj 23.9, actual 25): no stable stat pointed the other way
- Payton Pritchard OVER 12.5 PTS (60%, proj 14.5, actual 9): no stable stat pointed the other way
- Desmond Bane UNDER 25.5 PRA (59%, proj 23.9, actual 35): no stable stat pointed the other way
- Yves Missi OVER 8.0 REB (59%, proj 9.4, actual 5): fg_pct_luck
- Darius Garland OVER 27.5 PRA (59%, proj 28.8, actual 19): no stable stat pointed the other way
- Terrence Shannon Jr. UNDER 3.5 AST (59%, proj 3.0, actual 4): no stable stat pointed the other way
- Nikola Jokic OVER 11.0 REB (59%, proj 11.6, actual 8): no stable stat pointed the other way
- Trey Lyles UNDER 4.0 REB (59%, proj 4.2, actual 6): volatility
- Keyonte George OVER 6.0 AST (59%, proj 6.6, actual 5): no stable stat pointed the other way
- Isaiah Stewart UNDER 13.5 PRA (59%, proj 12.6, actual 21): no stable stat pointed the other way
- Desmond Bane UNDER 3.5 REB (59%, proj 3.5, actual 6): volatility
- Darryn Peterson UNDER 17.5 PTS (59%, proj 16.8, actual 19): no stable stat pointed the other way
- Luke Kennard OVER 5.5 PTS (59%, proj 7.3, actual 0): no stable stat pointed the other way
- Malik Monk UNDER 7.5 PTS (58%, proj 7.8, actual 15): no stable stat pointed the other way
- Malik Monk OVER 2.5 AST (58%, proj 3.1, actual 1): no stable stat pointed the other way
- Ausar Thompson UNDER 5.5 AST (58%, proj 5.1, actual 7): no stable stat pointed the other way
- Peyton Watson OVER 4.5 REB (58%, proj 5.0, actual 2): no stable stat pointed the other way
- Jrue Holiday UNDER 16.5 PTS (58%, proj 16.1, actual 20): no stable stat pointed the other way
- Victor Wembanyama OVER 12.0 REB (58%, proj 13.7, actual 10): no stable stat pointed the other way
- Nikola Jokic OVER 24.5 PTS (58%, proj 25.3, actual 24): no stable stat pointed the other way
- Onyeka Okongwu OVER 13.5 PTS (58%, proj 14.5, actual 11): no stable stat pointed the other way
- Jamal Murray OVER 5.0 AST (58%, proj 5.7, actual 4): no stable stat pointed the other way
- Brandin Podziemski UNDER 25.5 PRA (58%, proj 25.1, actual 28): no stable stat pointed the other way
- Dillon Brooks OVER 21.5 PRA (57%, proj 22.0, actual 16): no stable stat pointed the other way
- Tristan da Silva OVER 15.5 PRA (57%, proj 18.9, actual 15): no stable stat pointed the other way
- Brice Sensabaugh UNDER 11.5 PTS (57%, proj 11.9, actual 12): no stable stat pointed the other way
- Jamal Murray OVER 33.5 PRA (57%, proj 36.3, actual 25): no stable stat pointed the other way
- Jeremiah Fears OVER 4.5 REB (57%, proj 4.8, actual 2): no stable stat pointed the other way
- John Collins OVER 11.5 PTS (57%, proj 12.5, actual 5): no stable stat pointed the other way
- Nickeil Alexander-Walker OVER 2.5 AST (57%, proj 3.0, actual 2): no stable stat pointed the other way
- Klay Thompson UNDER 12.5 PTS (57%, proj 13.7, actual 17): no stable stat pointed the other way
- Jalen Green UNDER 1.5 3PM (57%, proj 1.4, actual 2): no stable stat pointed the other way
- Yaxel Lendeborg UNDER 1.5 3PM (57%, proj 1.6, actual 3): no stable stat pointed the other way
- Devin Vassell OVER 11.0 PTS (57%, proj 11.9, actual 8): no stable stat pointed the other way
- De'Andre Hunter OVER 22.5 PRA (57%, proj 23.3, actual 8): no stable stat pointed the other way
- Jordan Poole OVER 2.5 AST (57%, proj 3.1, actual 0): no stable stat pointed the other way
- Giannis Antetokounmpo UNDER 29.5 PTS (57%, proj 27.5, actual 36): no stable stat pointed the other way
- Isaiah Stewart UNDER 8.5 PTS (56%, proj 8.8, actual 14): no stable stat pointed the other way
- Draymond Green OVER 15.5 PRA (56%, proj 16.4, actual 13): no stable stat pointed the other way
- Peyton Watson UNDER 1.5 3PM (56%, proj 1.4, actual 2): no stable stat pointed the other way
- Miles Bridges UNDER 1.5 3PM (56%, proj 1.5, actual 2): no stable stat pointed the other way
- Javonte Green UNDER 8.5 PTS (56%, proj 8.4, actual 9): no stable stat pointed the other way
- Yaxel Lendeborg UNDER 3.5 AST (56%, proj 3.4, actual 6): no stable stat pointed the other way
- Devin Vassell UNDER 2.5 AST (56%, proj 2.6, actual 3): no stable stat pointed the other way
- Immanuel Quickley UNDER 29.5 PRA (56%, proj 28.6, actual 33): no stable stat pointed the other way
- Will Richard OVER 10.0 PRA (56%, proj 11.3, actual 6): no stable stat pointed the other way
- Donovan Clingan UNDER 25.5 PRA (56%, proj 26.2, actual 26): no stable stat pointed the other way
- Jalen Brunson OVER 2.5 3PM (56%, proj 2.8, actual 1): no stable stat pointed the other way
- Miles Bridges OVER 2.5 AST (56%, proj 3.0, actual 1): no stable stat pointed the other way
- Domantas Sabonis OVER 4.5 AST (56%, proj 5.0, actual 3): no stable stat pointed the other way
- Quentin Grimes OVER 13.5 PRA (56%, proj 19.2, actual 8): no stable stat pointed the other way
- Jamal Murray OVER 24.0 PTS (56%, proj 26.1, actual 18): no stable stat pointed the other way
- Giannis Antetokounmpo OVER 12.5 REB (56%, proj 12.2, actual 9): no stable stat pointed the other way
- Kingston Flemings OVER 2.5 REB (55%, proj 2.8, actual 2): fg_pct_luck
- Jalen Suggs UNDER 19.5 PRA (55%, proj 18.9, actual 25): no stable stat pointed the other way
- Jarrett Allen UNDER 13.0 PTS (55%, proj 12.7, actual 21): no stable stat pointed the other way
- Desmond Bane UNDER 18.0 PTS (55%, proj 17.2, actual 27): no stable stat pointed the other way
- Charles Bassey UNDER 10.5 PTS (55%, proj 10.5, actual 17): no stable stat pointed the other way
- Ace Bailey UNDER 13.5 PTS (55%, proj 12.9, actual 18): no stable stat pointed the other way
- Jaylen Wells UNDER 15.5 PRA (55%, proj 15.5, actual 18): no stable stat pointed the other way

## 2026-11-30

Graded picks at 55%+: 107-103 that day. Tested against 18,192 past projections (2,814 live, the rest replayed) and 545 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 9 miss(es) (does not pass every check yet)
- fg_pct_luck on REB: 2 miss(es) (does not pass every check yet)
- minutes_trend on PRA: 1 miss(es) (does not pass every check yet)

**Each miss:**
- Javonte Green UNDER 1.5 3PM (83%, proj 1.2, actual 2): no stable stat pointed the other way
- Devin Vassell UNDER 16.5 PTS (81%, proj 12.3, actual 17): no stable stat pointed the other way
- Grant Williams UNDER 3.5 REB (81%, proj 3.1, actual 4): volatility
- Austin Reaves OVER 28.5 PRA (75%, proj 33.0, actual 22): no stable stat pointed the other way
- Fred VanVleet OVER 2.5 3PM (74%, proj 2.8, actual 2): no stable stat pointed the other way
- Javonte Green UNDER 8.5 PTS (74%, proj 7.5, actual 14): no stable stat pointed the other way
- Emanuel Sharp UNDER 1.5 3PM (73%, proj 1.3, actual 2): no stable stat pointed the other way
- De'Aaron Fox UNDER 16.5 PTS (73%, proj 12.9, actual 17): no stable stat pointed the other way
- Noah Clowney UNDER 1.5 3PM (72%, proj 1.5, actual 4): no stable stat pointed the other way
- Austin Reaves OVER 20.5 PTS (72%, proj 24.4, actual 18): no stable stat pointed the other way
- Julian Champagnie UNDER 22.5 PRA (71%, proj 19.4, actual 36): no stable stat pointed the other way
- Alperen Sengun UNDER 35.5 PRA (71%, proj 32.8, actual 38): no stable stat pointed the other way
- Luka Doncic OVER 44.5 PRA (69%, proj 49.4, actual 36): no stable stat pointed the other way
- Stephon Castle UNDER 36.5 PRA (69%, proj 33.3, actual 46): no stable stat pointed the other way
- Stephon Castle UNDER 22.5 PTS (69%, proj 20.2, actual 27): no stable stat pointed the other way
- Grayson Allen OVER 17.5 PRA (69%, proj 22.1, actual 17): no stable stat pointed the other way
- Kel'el Ware UNDER 22.5 PRA (67%, proj 21.7, actual 36): no stable stat pointed the other way
- Cooper Flagg OVER 35.5 PRA (67%, proj 40.1, actual 29): no stable stat pointed the other way
- Anthony Davis OVER 22.5 PTS (66%, proj 25.9, actual 20): no stable stat pointed the other way
- Jabari Smith Jr. UNDER 6.0 REB (65%, proj 5.7, actual 11): fg_pct_luck, volatility
- P.J. Washington OVER 1.5 3PM (65%, proj 2.0, actual 1): no stable stat pointed the other way
- Saddiq Bey OVER 24.5 PRA (65%, proj 26.1, actual 15): no stable stat pointed the other way
- Bilal Coulibaly OVER 6.5 PTS (65%, proj 8.5, actual 0): no stable stat pointed the other way
- Jabari Smith Jr. UNDER 14.0 PTS (65%, proj 13.5, actual 18): no stable stat pointed the other way
- Walker Kessler OVER 1.5 AST (65%, proj 2.1, actual 1): no stable stat pointed the other way
- Zaccharie Risacher OVER 4.5 REB (65%, proj 5.5, actual 2): no stable stat pointed the other way
- Isaiah Joe UNDER 16.0 PTS (65%, proj 14.8, actual 18): no stable stat pointed the other way
- Keegan Murray UNDER 13.5 PTS (64%, proj 11.5, actual 14): no stable stat pointed the other way
- Luka Doncic OVER 31.5 PTS (64%, proj 35.6, actual 26): no stable stat pointed the other way
- Kel'el Ware UNDER 12.5 PTS (64%, proj 12.1, actual 20): no stable stat pointed the other way
- Moussa Diabate OVER 22.5 PRA (64%, proj 24.9, actual 20): no stable stat pointed the other way
- Walter Clayton Jr. OVER 11.5 PRA (64%, proj 13.2, actual 7): no stable stat pointed the other way
- Alperen Sengun UNDER 6.5 AST (64%, proj 5.6, actual 8): no stable stat pointed the other way
- Baylor Scheierman UNDER 3.5 REB (63%, proj 3.6, actual 6): volatility
- Bilal Coulibaly OVER 11.5 PRA (63%, proj 14.2, actual 4): no stable stat pointed the other way
- Domantas Sabonis OVER 13.0 REB (63%, proj 13.9, actual 7): no stable stat pointed the other way
- Alperen Sengun UNDER 19.5 PTS (63%, proj 18.8, actual 27): no stable stat pointed the other way
- Hugo Gonzalez UNDER 9.5 PRA (63%, proj 8.4, actual 17): no stable stat pointed the other way
- Nikola Jokic OVER 8.5 AST (63%, proj 9.0, actual 5): no stable stat pointed the other way
- Jabari Smith Jr. UNDER 21.5 PRA (63%, proj 20.9, actual 31): no stable stat pointed the other way
- Tari Eason OVER 15.5 PRA (63%, proj 16.8, actual 8): no stable stat pointed the other way
- Isaiah Joe UNDER 21.5 PRA (63%, proj 19.1, actual 36): minutes_trend
- Alex Sarr OVER 16.0 PRA (63%, proj 19.3, actual 14): no stable stat pointed the other way
- Grayson Allen OVER 12.5 PTS (63%, proj 15.4, actual 11): no stable stat pointed the other way
- Baylor Scheierman UNDER 5.5 PTS (62%, proj 5.8, actual 19): no stable stat pointed the other way
- Jared McCain UNDER 14.5 PTS (62%, proj 13.9, actual 20): no stable stat pointed the other way
- Jayson Tatum UNDER 6.5 AST (62%, proj 6.3, actual 10): no stable stat pointed the other way
- Naji Marshall OVER 10.5 PTS (62%, proj 12.3, actual 9): no stable stat pointed the other way
- Hugo Gonzalez UNDER 4.5 PTS (62%, proj 4.4, actual 6): no stable stat pointed the other way
- Stephon Castle UNDER 7.5 AST (62%, proj 7.5, actual 8): no stable stat pointed the other way
- Julius Randle OVER 4.5 AST (62%, proj 4.6, actual 4): no stable stat pointed the other way
- Julian Champagnie UNDER 13.5 PTS (62%, proj 12.4, actual 27): no stable stat pointed the other way
- Brayden Burries OVER 6.0 REB (61%, proj 7.0, actual 5): no stable stat pointed the other way
- Amen Thompson OVER 6.5 REB (61%, proj 6.7, actual 6): no stable stat pointed the other way
- Payton Pritchard UNDER 14.5 PTS (61%, proj 14.1, actual 17): no stable stat pointed the other way
- Kyle Kuzma UNDER 21.5 PRA (61%, proj 20.7, actual 29): no stable stat pointed the other way
- Alex Caruso UNDER 8.0 PTS (61%, proj 8.1, actual 16): no stable stat pointed the other way
- Saddiq Bey OVER 16.5 PTS (61%, proj 17.4, actual 12): no stable stat pointed the other way
- Cooper Flagg OVER 22.5 PTS (61%, proj 26.0, actual 17): no stable stat pointed the other way
- Neemias Queta UNDER 11.5 PTS (61%, proj 10.7, actual 12): no stable stat pointed the other way
- Ajay Mitchell UNDER 26.5 PRA (61%, proj 24.9, actual 29): no stable stat pointed the other way
- Christian Anderson UNDER 6.5 PTS (61%, proj 8.6, actual 7): no stable stat pointed the other way
- Danny Wolf OVER 7.5 PTS (60%, proj 9.0, actual 3): no stable stat pointed the other way
- Fred VanVleet OVER 12.5 PTS (60%, proj 13.2, actual 9): no stable stat pointed the other way
- P.J. Washington OVER 11.5 PTS (60%, proj 13.1, actual 11): no stable stat pointed the other way
- Alex Caruso UNDER 15.0 PRA (60%, proj 14.1, actual 19): no stable stat pointed the other way
- Jeremiah Fears UNDER 18.5 PTS (59%, proj 17.7, actual 21): no stable stat pointed the other way
- Julius Randle OVER 20.5 PTS (59%, proj 22.5, actual 20): no stable stat pointed the other way
- Naz Reid OVER 18.5 PTS (59%, proj 20.9, actual 16): no stable stat pointed the other way
- Julius Randle OVER 31.0 PRA (59%, proj 33.4, actual 29): no stable stat pointed the other way
- Tari Eason OVER 9.0 PTS (59%, proj 9.9, actual 2): no stable stat pointed the other way
- Marcus Smart OVER 9.5 PRA (58%, proj 11.8, actual 8): no stable stat pointed the other way
- Brayden Burries OVER 12.5 PTS (58%, proj 14.5, actual 7): no stable stat pointed the other way
- Kel'el Ware UNDER 9.0 REB (58%, proj 8.6, actual 11): fg_pct_luck, volatility
- Sion James OVER 3.5 REB (58%, proj 4.0, actual 2): no stable stat pointed the other way
- Danny Wolf OVER 14.5 PRA (58%, proj 16.0, actual 11): no stable stat pointed the other way
- Tyler Herro OVER 20.5 PTS (58%, proj 23.0, actual 19): no stable stat pointed the other way
- Naji Marshall OVER 16.5 PRA (58%, proj 19.2, actual 10): no stable stat pointed the other way
- Noah Clowney UNDER 14.5 PRA (57%, proj 14.3, actual 19): no stable stat pointed the other way
- Sion James OVER 11.5 PRA (57%, proj 12.7, actual 3): no stable stat pointed the other way
- Trae Young OVER 8.5 AST (57%, proj 8.8, actual 7): no stable stat pointed the other way
- Moussa Diabate OVER 9.5 PTS (57%, proj 10.8, actual 7): no stable stat pointed the other way
- AJ Dybantsa OVER 6.5 REB (57%, proj 7.3, actual 6): no stable stat pointed the other way
- Egor Demin UNDER 2.5 AST (57%, proj 2.7, actual 3): no stable stat pointed the other way
- Nikola Jokic UNDER 47.5 PRA (57%, proj 46.7, actual 51): no stable stat pointed the other way
- Walker Kessler OVER 11.5 PTS (57%, proj 13.2, actual 10): no stable stat pointed the other way
- Moussa Diabate OVER 11.0 REB (57%, proj 11.8, actual 7): no stable stat pointed the other way
- Walter Clayton Jr. OVER 6.5 PTS (56%, proj 7.4, actual 2): no stable stat pointed the other way
- Domantas Sabonis OVER 34.5 PRA (56%, proj 35.0, actual 15): no stable stat pointed the other way
- Keegan Murray UNDER 4.5 REB (56%, proj 4.7, actual 7): volatility
- Kyle Kuzma UNDER 5.0 REB (56%, proj 4.8, actual 9): volatility
- Tyler Herro OVER 2.5 3PM (56%, proj 2.9, actual 2): no stable stat pointed the other way
- Payton Pritchard OVER 4.5 AST (56%, proj 4.7, actual 2): no stable stat pointed the other way
- Austin Reaves OVER 3.5 REB (56%, proj 4.2, actual 0): no stable stat pointed the other way
- Isaiah Hartenstein OVER 4.0 AST (56%, proj 4.1, actual 1): no stable stat pointed the other way
- Quentin Grimes OVER 13.5 PRA (56%, proj 18.3, actual 11): no stable stat pointed the other way
- Shai Gilgeous-Alexander UNDER 4.0 REB (55%, proj 3.8, actual 6): volatility
- De'Andre Hunter OVER 15.5 PTS (55%, proj 15.7, actual 7): no stable stat pointed the other way
- Darius Acuff Jr. UNDER 25.5 PTS (55%, proj 26.2, actual 32): no stable stat pointed the other way
- Kenrich Williams UNDER 4.5 REB (55%, proj 4.1, actual 6): volatility
- Coby White UNDER 27.0 PRA (55%, proj 25.9, actual 36): no stable stat pointed the other way
- Kyrie Irving OVER 3.5 REB (55%, proj 3.7, actual 2): no stable stat pointed the other way
- Isaiah Hartenstein UNDER 11.5 REB (55%, proj 11.0, actual 13): volatility

## 2026-12-01

Graded picks at 55%+: 152-129 that day. Tested against 18,880 past projections (3,502 live, the rest replayed) and 826 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 14 miss(es) (does not pass every check yet)
- fg_pct_luck on REB: 4 miss(es) (does not pass every check yet)
- minutes_trend on REB: 4 miss(es) (does not pass every check yet)
- minutes_trend on PRA: 3 miss(es) (does not pass every check yet)
- minutes_trend on AST: 1 miss(es) (does not pass every check yet)

**Each miss:**
- Brandon Ingram UNDER 1.5 3PM (83%, proj 0.8, actual 4): no stable stat pointed the other way
- Allen Graves UNDER 1.5 3PM (82%, proj 1.1, actual 2): no stable stat pointed the other way
- Bones Hyland UNDER 2.5 REB (80%, proj 1.9, actual 5): minutes_trend, volatility
- Alperen Sengun OVER 19.5 PTS (75%, proj 22.7, actual 19): no stable stat pointed the other way
- Giannis Antetokounmpo UNDER 0.5 3PM (74%, proj 0.4, actual 2): no stable stat pointed the other way
- Kris Murray UNDER 12.5 PRA (73%, proj 9.5, actual 17): minutes_trend
- Deni Avdija UNDER 7.0 REB (73%, proj 6.0, actual 15): volatility
- Kingston Flemings UNDER 3.5 REB (72%, proj 2.9, actual 4): volatility
- Andrew Nembhard OVER 23.5 PRA (72%, proj 26.7, actual 12): no stable stat pointed the other way
- Allen Graves UNDER 13.5 PRA (71%, proj 12.2, actual 19): minutes_trend
- Brandon Ingram UNDER 26.5 PRA (71%, proj 23.8, actual 33): no stable stat pointed the other way
- Joan Beringer UNDER 5.5 PTS (71%, proj 4.7, actual 8): no stable stat pointed the other way
- Andrew Nembhard OVER 6.0 AST (71%, proj 8.0, actual 5): no stable stat pointed the other way
- Kevin Durant UNDER 30.5 PRA (71%, proj 28.6, actual 38): no stable stat pointed the other way
- Terrence Shannon Jr. UNDER 14.5 PTS (71%, proj 13.3, actual 17): no stable stat pointed the other way
- Draymond Green OVER 4.5 AST (70%, proj 5.8, actual 1): no stable stat pointed the other way
- Brook Lopez OVER 18.5 PRA (70%, proj 22.0, actual 12): no stable stat pointed the other way
- Klay Thompson UNDER 2.5 REB (70%, proj 1.8, actual 3): volatility
- Jalen Johnson UNDER 37.5 PRA (69%, proj 34.0, actual 45): no stable stat pointed the other way
- Kevin Durant UNDER 5.0 REB (69%, proj 4.7, actual 6): volatility
- Kevin Durant UNDER 21.5 PTS (67%, proj 20.5, actual 23): no stable stat pointed the other way
- Jaylon Tyson UNDER 17.5 PRA (67%, proj 14.9, actual 18): no stable stat pointed the other way
- Bones Hyland UNDER 3.5 AST (67%, proj 3.4, actual 8): no stable stat pointed the other way
- Kris Murray UNDER 3.5 REB (67%, proj 2.6, actual 7): fg_pct_luck, minutes_trend, volatility
- Jakob Poeltl UNDER 20.5 PRA (67%, proj 18.7, actual 21): no stable stat pointed the other way
- Tari Eason UNDER 17.5 PRA (67%, proj 14.6, actual 27): no stable stat pointed the other way
- Kris Dunn OVER 3.0 AST (67%, proj 3.6, actual 1): no stable stat pointed the other way
- Onyeka Okongwu UNDER 25.5 PRA (67%, proj 23.5, actual 27): no stable stat pointed the other way
- Alperen Sengun OVER 0.5 3PM (67%, proj 1.1, actual 0): no stable stat pointed the other way
- Dyson Daniels OVER 24.5 PRA (66%, proj 25.7, actual 14): no stable stat pointed the other way
- LeBron James UNDER 31.5 PRA (66%, proj 30.5, actual 34): no stable stat pointed the other way
- Kris Murray UNDER 6.5 PTS (66%, proj 5.5, actual 7): no stable stat pointed the other way
- Rui Hachimura OVER 1.5 AST (66%, proj 1.9, actual 1): no stable stat pointed the other way
- Cam Spencer OVER 1.5 3PM (65%, proj 2.0, actual 1): no stable stat pointed the other way
- Brook Lopez OVER 11.5 PTS (65%, proj 14.6, actual 6): no stable stat pointed the other way
- Josh Giddey OVER 6.0 REB (65%, proj 7.2, actual 4): no stable stat pointed the other way
- Tyrese Proctor OVER 5.5 PTS (65%, proj 8.8, actual 2): no stable stat pointed the other way
- Jordan Goodwin OVER 1.5 3PM (64%, proj 1.9, actual 0): no stable stat pointed the other way
- Patrick Williams UNDER 7.5 PTS (64%, proj 6.7, actual 8): no stable stat pointed the other way
- Jalen Johnson UNDER 20.5 PTS (64%, proj 18.7, actual 29): no stable stat pointed the other way
- Keyonte George OVER 5.5 AST (64%, proj 6.8, actual 5): no stable stat pointed the other way
- Brook Lopez UNDER 1.5 3PM (64%, proj 1.8, actual 2): no stable stat pointed the other way
- Reed Sheppard UNDER 10.5 PTS (64%, proj 8.6, actual 12): no stable stat pointed the other way
- Jaylen Wells OVER 1.5 3PM (64%, proj 1.9, actual 1): no stable stat pointed the other way
- Peyton Watson UNDER 11.5 PTS (64%, proj 11.2, actual 17): no stable stat pointed the other way
- Kris Murray UNDER 1.5 AST (63%, proj 1.3, actual 3): minutes_trend
- Tari Eason UNDER 5.0 REB (63%, proj 4.6, actual 11): fg_pct_luck, volatility
- Kris Dunn OVER 11.5 PRA (63%, proj 13.8, actual 10): no stable stat pointed the other way
- Kris Dunn OVER 4.5 PTS (63%, proj 6.5, actual 2): no stable stat pointed the other way
- Cedric Coward UNDER 17.0 PTS (63%, proj 16.2, actual 24): no stable stat pointed the other way
- OG Anunoby OVER 1.5 3PM (63%, proj 1.9, actual 1): no stable stat pointed the other way
- Jonathan Kuminga UNDER 14.5 PTS (63%, proj 13.4, actual 20): no stable stat pointed the other way
- Jordan Goodwin OVER 15.5 PRA (63%, proj 16.4, actual 3): no stable stat pointed the other way
- Jalen Johnson UNDER 6.5 AST (62%, proj 6.4, actual 7): no stable stat pointed the other way
- Dominick Barlow UNDER 4.0 REB (62%, proj 4.7, actual 9): volatility
- Brook Lopez UNDER 1.5 AST (62%, proj 2.1, actual 2): no stable stat pointed the other way
- Rudy Gobert UNDER 10.5 REB (62%, proj 9.3, actual 12): fg_pct_luck, volatility
- Jabari Smith Jr. OVER 21.5 PRA (62%, proj 22.4, actual 18): no stable stat pointed the other way
- Keaton Wagler OVER 9.5 PTS (62%, proj 9.8, actual 9): no stable stat pointed the other way
- Rudy Gobert UNDER 21.5 PRA (62%, proj 19.7, actual 28): no stable stat pointed the other way
- Deni Avdija UNDER 35.5 PRA (62%, proj 33.3, actual 42): no stable stat pointed the other way
- Jose Alvarado UNDER 5.5 PTS (62%, proj 5.9, actual 7): no stable stat pointed the other way
- Cedric Coward OVER 7.5 REB (62%, proj 7.5, actual 3): no stable stat pointed the other way
- Taylor Hendricks UNDER 9.5 PTS (62%, proj 9.3, actual 13): no stable stat pointed the other way
- Scottie Barnes UNDER 5.0 AST (61%, proj 5.4, actual 9): no stable stat pointed the other way
- Luguentz Dort UNDER 1.5 3PM (61%, proj 1.9, actual 2): no stable stat pointed the other way
- Andrew Nembhard OVER 14.5 PTS (61%, proj 16.2, actual 5): no stable stat pointed the other way
- Sam Merrill UNDER 7.5 PTS (61%, proj 7.8, actual 20): no stable stat pointed the other way
- De'Anthony Melton UNDER 11.5 PTS (61%, proj 11.3, actual 13): no stable stat pointed the other way
- Derrick Jones Jr. OVER 3.5 REB (61%, proj 3.9, actual 3): no stable stat pointed the other way
- Brook Lopez OVER 5.5 REB (61%, proj 5.3, actual 4): no stable stat pointed the other way
- Tyrese Proctor OVER 10.5 PRA (61%, proj 13.7, actual 6): no stable stat pointed the other way
- Jakob Poeltl UNDER 10.0 PTS (61%, proj 9.6, actual 11): no stable stat pointed the other way
- Tari Eason UNDER 9.5 PTS (61%, proj 8.6, actual 13): no stable stat pointed the other way
- Aaron Wiggins OVER 18.5 PRA (60%, proj 19.1, actual 15): no stable stat pointed the other way
- Gui Santos UNDER 14.5 PRA (60%, proj 14.0, actual 17): no stable stat pointed the other way
- Kingston Flemings OVER 4.5 AST (60%, proj 4.8, actual 3): no stable stat pointed the other way
- Patrick Williams UNDER 11.5 PRA (60%, proj 11.1, actual 14): no stable stat pointed the other way
- Donovan Mitchell OVER 36.5 PRA (60%, proj 35.8, actual 31): no stable stat pointed the other way
- Bones Hyland UNDER 13.5 PTS (60%, proj 11.7, actual 16): no stable stat pointed the other way
- Ja Morant OVER 28.5 PRA (60%, proj 29.4, actual 19): no stable stat pointed the other way
- Jarrett Allen OVER 13.5 PTS (60%, proj 14.1, actual 9): no stable stat pointed the other way
- Ja Morant OVER 6.5 AST (60%, proj 7.1, actual 3): no stable stat pointed the other way
- Draymond Green UNDER 5.5 PTS (59%, proj 5.1, actual 7): no stable stat pointed the other way
- Bones Hyland UNDER 19.5 PRA (59%, proj 16.9, actual 29): minutes_trend
- Joan Beringer UNDER 10.5 PRA (59%, proj 10.8, actual 15): no stable stat pointed the other way
- Jaylon Tyson UNDER 1.5 3PM (59%, proj 1.5, actual 2): no stable stat pointed the other way
- Jaylon Tyson UNDER 4.5 REB (59%, proj 3.6, actual 6): volatility
- Max Strus OVER 7.5 PTS (59%, proj 9.1, actual 3): no stable stat pointed the other way
- Aaron Nesmith OVER 1.5 AST (59%, proj 2.5, actual 1): no stable stat pointed the other way
- Allen Graves UNDER 4.5 REB (58%, proj 4.2, actual 7): minutes_trend, volatility
- Bam Adebayo OVER 33.5 PRA (58%, proj 35.1, actual 23): no stable stat pointed the other way
- Jamal Shead OVER 5.0 AST (58%, proj 5.7, actual 3): no stable stat pointed the other way
- Sam Merrill UNDER 2.5 REB (58%, proj 2.5, actual 5): volatility
- Bones Hyland UNDER 2.5 3PM (58%, proj 2.3, actual 3): no stable stat pointed the other way
- Miles Bridges OVER 6.5 REB (58%, proj 7.0, actual 6): no stable stat pointed the other way
- Nic Claxton OVER 7.5 PTS (57%, proj 8.8, actual 4): no stable stat pointed the other way
- Darryn Peterson UNDER 17.5 PTS (57%, proj 16.3, actual 19): no stable stat pointed the other way
- Gui Santos UNDER 8.5 PTS (57%, proj 8.1, actual 9): no stable stat pointed the other way
- Trey Lyles UNDER 4.5 REB (57%, proj 4.2, actual 9): volatility
- Nickeil Alexander-Walker OVER 26.5 PRA (57%, proj 28.1, actual 22): no stable stat pointed the other way
- Andrew Wiggins OVER 8.5 PTS (57%, proj 9.7, actual 5): no stable stat pointed the other way
- Rudy Gobert UNDER 9.5 PTS (57%, proj 8.5, actual 13): no stable stat pointed the other way
- Tyrese Maxey OVER 5.0 AST (57%, proj 5.4, actual 4): no stable stat pointed the other way
- Mikal Bridges UNDER 11.5 PTS (57%, proj 10.8, actual 22): no stable stat pointed the other way
- Jaxson Hayes OVER 6.5 PTS (57%, proj 8.5, actual 6): no stable stat pointed the other way
- Obi Toppin OVER 10.5 PTS (57%, proj 11.5, actual 8): no stable stat pointed the other way
- Draymond Green OVER 4.5 REB (57%, proj 5.1, actual 0): no stable stat pointed the other way
- LeBron James UNDER 1.5 3PM (57%, proj 1.3, actual 2): no stable stat pointed the other way
- Keaton Wagler OVER 2.5 REB (57%, proj 3.1, actual 2): fg_pct_luck
- Jamal Shead UNDER 6.5 PTS (57%, proj 7.4, actual 10): no stable stat pointed the other way
- Jordan Goodwin OVER 8.5 PTS (57%, proj 9.1, actual 0): no stable stat pointed the other way
- Allen Graves UNDER 7.5 PTS (56%, proj 7.0, actual 12): no stable stat pointed the other way
- Keyonte George OVER 31.5 PRA (56%, proj 32.6, actual 27): no stable stat pointed the other way
- Brandin Podziemski UNDER 25.5 PRA (56%, proj 25.0, actual 29): no stable stat pointed the other way
- Keaton Wagler OVER 14.5 PRA (56%, proj 15.3, actual 12): no stable stat pointed the other way
- Jaylen Wells OVER 14.5 PRA (56%, proj 15.8, actual 9): no stable stat pointed the other way
- Buddy Hield OVER 3.5 REB (56%, proj 3.6, actual 1): no stable stat pointed the other way
- Bam Adebayo OVER 20.5 PTS (56%, proj 21.6, actual 8): no stable stat pointed the other way
- Giannis Antetokounmpo OVER 12.5 REB (56%, proj 12.4, actual 9): no stable stat pointed the other way
- Jalen Brunson OVER 2.5 3PM (56%, proj 2.8, actual 1): no stable stat pointed the other way
- Darryn Peterson UNDER 25.5 PRA (56%, proj 24.9, actual 28): no stable stat pointed the other way
- Sidy Cissoko OVER 14.5 PRA (56%, proj 15.3, actual 8): no stable stat pointed the other way
- Landry Shamet OVER 11.5 PTS (55%, proj 12.0, actual 7): no stable stat pointed the other way
- Yaxel Lendeborg OVER 3.5 AST (55%, proj 3.6, actual 3): no stable stat pointed the other way
- Taylor Hendricks UNDER 3.5 REB (55%, proj 4.0, actual 6): minutes_trend, volatility
- Yaxel Lendeborg UNDER 1.5 3PM (55%, proj 1.8, actual 4): no stable stat pointed the other way
- Brandin Podziemski OVER 4.5 REB (55%, proj 4.7, actual 3): no stable stat pointed the other way
- Onyeka Okongwu UNDER 14.5 PTS (55%, proj 13.3, actual 15): no stable stat pointed the other way

## 2026-12-02

Graded picks at 55%+: 162-139 that day. Tested against 19,823 past projections (4,445 live, the rest replayed) and 1,127 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 14 miss(es) (does not pass every check yet)
- volatility on AST: 9 miss(es) (does not pass every check yet)
- fg_pct_luck on REB: 4 miss(es) (does not pass every check yet)
- minutes_trend on REB: 2 miss(es) (does not pass every check yet)
- minutes_trend on PRA: 2 miss(es) (does not pass every check yet)

**Each miss:**
- Allen Graves UNDER 1.5 AST (82%, proj 0.9, actual 3): volatility
- Mikel Brown Jr. UNDER 2.5 REB (82%, proj 1.9, actual 6): volatility
- Khaman Maluach UNDER 6.5 REB (79%, proj 5.0, actual 11): volatility
- Jamal Shead UNDER 11.5 PTS (78%, proj 7.3, actual 23): no stable stat pointed the other way
- VJ Edgecombe UNDER 17.5 PTS (77%, proj 14.3, actual 26): no stable stat pointed the other way
- Allen Graves UNDER 10.5 PTS (76%, proj 7.9, actual 25): no stable stat pointed the other way
- Jalen Suggs OVER 4.0 REB (76%, proj 5.5, actual 3): no stable stat pointed the other way
- VJ Edgecombe UNDER 28.5 PRA (76%, proj 25.7, actual 33): no stable stat pointed the other way
- Allen Graves UNDER 17.5 PRA (74%, proj 13.6, actual 36): minutes_trend
- Duncan Robinson OVER 2.5 3PM (73%, proj 3.2, actual 1): no stable stat pointed the other way
- Kentavious Caldwell-Pope UNDER 1.5 3PM (73%, proj 1.3, actual 2): no stable stat pointed the other way
- Terrence Shannon Jr. UNDER 23.5 PRA (73%, proj 19.7, actual 24): no stable stat pointed the other way
- Jordan Poole OVER 13.5 PRA (73%, proj 19.4, actual 8): no stable stat pointed the other way
- Collin Gillespie UNDER 3.5 AST (72%, proj 3.3, actual 4): volatility
- Saddiq Bey OVER 4.5 REB (72%, proj 5.2, actual 4): fg_pct_luck
- Ausar Thompson UNDER 5.5 AST (71%, proj 5.1, actual 6): volatility
- Terrence Shannon Jr. UNDER 15.5 PTS (71%, proj 13.6, actual 21): no stable stat pointed the other way
- Grayson Allen OVER 11.5 PTS (71%, proj 14.6, actual 10): no stable stat pointed the other way
- Jaime Jaquez Jr. OVER 19.5 PRA (71%, proj 23.8, actual 10): no stable stat pointed the other way
- Luka Doncic UNDER 6.5 REB (70%, proj 6.1, actual 12): volatility
- Austin Reaves OVER 21.5 PTS (70%, proj 25.1, actual 19): no stable stat pointed the other way
- Jaime Jaquez Jr. OVER 12.5 PTS (69%, proj 15.1, actual 4): no stable stat pointed the other way
- Kel'el Ware UNDER 13.5 PTS (69%, proj 11.9, actual 18): no stable stat pointed the other way
- Julius Randle OVER 19.5 PTS (69%, proj 22.6, actual 18): no stable stat pointed the other way
- Kel'el Ware UNDER 24.5 PRA (68%, proj 21.8, actual 33): no stable stat pointed the other way
- Kris Murray UNDER 4.0 REB (68%, proj 3.1, actual 7): fg_pct_luck, minutes_trend, volatility
- Jamal Murray OVER 4.0 REB (68%, proj 4.6, actual 3): no stable stat pointed the other way
- Brandon Miller OVER 18.5 PTS (68%, proj 20.7, actual 12): no stable stat pointed the other way
- Nikola Jokic OVER 24.5 PTS (67%, proj 26.1, actual 18): no stable stat pointed the other way
- Isaiah Joe UNDER 3.5 3PM (67%, proj 3.0, actual 4): no stable stat pointed the other way
- Jordan Poole OVER 9.5 PTS (66%, proj 14.5, actual 6): no stable stat pointed the other way
- Dylan Harper UNDER 27.5 PRA (66%, proj 26.4, actual 39): no stable stat pointed the other way
- Dyson Daniels OVER 7.5 REB (66%, proj 8.5, actual 7): no stable stat pointed the other way
- Kel'el Ware UNDER 9.5 REB (66%, proj 8.6, actual 13): fg_pct_luck, minutes_trend, volatility
- Kingston Flemings UNDER 9.5 PTS (66%, proj 7.2, actual 11): no stable stat pointed the other way
- Zion Williamson OVER 22.5 PTS (66%, proj 24.3, actual 18): no stable stat pointed the other way
- Daniss Jenkins UNDER 24.5 PRA (66%, proj 21.3, actual 31): no stable stat pointed the other way
- Kingston Flemings UNDER 17.5 PRA (65%, proj 14.1, actual 20): no stable stat pointed the other way
- Devin Booker UNDER 35.5 PRA (65%, proj 33.4, actual 40): no stable stat pointed the other way
- Jabari Walker UNDER 6.5 REB (65%, proj 4.7, actual 7): volatility
- Ryan Rollins OVER 4.0 REB (65%, proj 5.1, actual 0): no stable stat pointed the other way
- Khaman Maluach UNDER 14.5 PRA (65%, proj 11.7, actual 22): no stable stat pointed the other way
- Kingston Flemings UNDER 3.5 REB (65%, proj 2.8, actual 5): volatility
- Zion Williamson OVER 31.5 PRA (65%, proj 33.8, actual 28): no stable stat pointed the other way
- Darius Garland UNDER 2.5 REB (65%, proj 2.3, actual 3): volatility
- Khaman Maluach UNDER 7.5 PTS (65%, proj 6.3, actual 11): no stable stat pointed the other way
- Bones Hyland UNDER 20.5 PRA (64%, proj 17.2, actual 37): minutes_trend
- Terrence Shannon Jr. UNDER 1.5 3PM (64%, proj 1.4, actual 3): no stable stat pointed the other way
- Devin Booker UNDER 26.5 PTS (64%, proj 24.8, actual 31): no stable stat pointed the other way
- Austin Reaves OVER 31.5 PRA (64%, proj 33.7, actual 27): no stable stat pointed the other way
- Jake LaRavia OVER 12.5 PRA (64%, proj 13.9, actual 8): no stable stat pointed the other way
- Andrew Nembhard UNDER 7.5 AST (64%, proj 7.0, actual 12): volatility
- Alex Caruso UNDER 2.5 AST (63%, proj 2.6, actual 4): volatility
- Paul George UNDER 3.5 AST (63%, proj 3.5, actual 5): volatility
- Tristan da Silva UNDER 3.5 REB (63%, proj 3.6, actual 8): volatility
- Julius Randle OVER 30.5 PRA (63%, proj 33.4, actual 30): no stable stat pointed the other way
- Austin Reaves OVER 4.5 AST (63%, proj 4.8, actual 4): no stable stat pointed the other way
- Zaccharie Risacher OVER 4.0 REB (63%, proj 4.7, actual 2): no stable stat pointed the other way
- Jalen Suggs OVER 1.5 3PM (63%, proj 1.7, actual 1): no stable stat pointed the other way
- Daniel Gafford UNDER 6.0 REB (63%, proj 5.3, actual 8): volatility
- OG Anunoby UNDER 23.5 PRA (62%, proj 23.4, actual 39): no stable stat pointed the other way
- Zion Williamson OVER 5.5 REB (62%, proj 6.3, actual 5): no stable stat pointed the other way
- Dillon Brooks OVER 3.5 REB (62%, proj 3.7, actual 3): no stable stat pointed the other way
- Naz Reid OVER 15.5 PTS (62%, proj 17.4, actual 9): no stable stat pointed the other way
- Quentin Grimes UNDER 9.5 PTS (62%, proj 12.3, actual 14): no stable stat pointed the other way
- Domantas Sabonis UNDER 13.5 PTS (62%, proj 13.3, actual 21): no stable stat pointed the other way
- Jaime Jaquez Jr. OVER 4.0 REB (62%, proj 5.2, actual 3): no stable stat pointed the other way
- Josh Hart UNDER 9.5 PTS (62%, proj 8.1, actual 17): no stable stat pointed the other way
- Brandon Miller OVER 25.5 PRA (61%, proj 28.6, actual 18): no stable stat pointed the other way
- Jaden McDaniels UNDER 26.5 PRA (61%, proj 27.2, actual 30): no stable stat pointed the other way
- Nikola Jokic OVER 45.5 PRA (61%, proj 47.6, actual 42): no stable stat pointed the other way
- Bones Hyland UNDER 13.5 PTS (61%, proj 11.5, actual 32): no stable stat pointed the other way
- Collin Gillespie UNDER 10.5 PTS (61%, proj 10.4, actual 17): no stable stat pointed the other way
- Naz Reid OVER 25.5 PRA (61%, proj 27.5, actual 13): no stable stat pointed the other way
- Cedric Coward OVER 15.5 PTS (61%, proj 16.4, actual 12): no stable stat pointed the other way
- Jalen Brunson UNDER 6.5 AST (61%, proj 6.3, actual 9): volatility
- Jakob Poeltl UNDER 12.0 PTS (61%, proj 10.5, actual 16): no stable stat pointed the other way
- Keon Ellis UNDER 4.5 PTS (61%, proj 4.8, actual 8): no stable stat pointed the other way
- Collin Gillespie UNDER 17.5 PRA (60%, proj 16.9, actual 29): no stable stat pointed the other way
- Payton Pritchard UNDER 20.5 PRA (60%, proj 21.0, actual 24): no stable stat pointed the other way
- Zach Edey OVER 14.5 PRA (60%, proj 16.5, actual 13): no stable stat pointed the other way
- Julian Champagnie OVER 10.5 PTS (60%, proj 12.8, actual 0): no stable stat pointed the other way
- Cedric Coward OVER 26.5 PRA (60%, proj 27.1, actual 25): no stable stat pointed the other way
- Precious Achiuwa OVER 16.5 PRA (60%, proj 18.1, actual 4): no stable stat pointed the other way
- Aaron Gordon OVER 5.0 REB (60%, proj 5.0, actual 2): no stable stat pointed the other way
- Keldon Johnson OVER 16.5 PRA (60%, proj 16.5, actual 7): no stable stat pointed the other way
- Miles Bridges OVER 24.5 PRA (60%, proj 25.4, actual 21): no stable stat pointed the other way
- Christian Anderson UNDER 2.5 AST (60%, proj 3.3, actual 3): volatility
- Duncan Robinson OVER 16.5 PRA (60%, proj 18.0, actual 14): no stable stat pointed the other way
- Cam Spencer UNDER 3.0 REB (60%, proj 2.6, actual 7): volatility
- Derik Queen UNDER 10.5 PTS (59%, proj 11.4, actual 12): no stable stat pointed the other way
- Christian Braun OVER 2.5 AST (59%, proj 2.7, actual 2): no stable stat pointed the other way
- Aaron Nesmith UNDER 11.5 PTS (59%, proj 11.1, actual 16): no stable stat pointed the other way
- Aaron Nesmith UNDER 17.5 PRA (59%, proj 17.3, actual 23): no stable stat pointed the other way
- Julius Randle OVER 1.5 3PM (59%, proj 1.9, actual 0): no stable stat pointed the other way
- Mikel Brown Jr. UNDER 19.5 PRA (58%, proj 18.4, actual 33): no stable stat pointed the other way
- Michael Porter Jr. OVER 6.5 REB (58%, proj 7.1, actual 6): no stable stat pointed the other way
- Darius Acuff Jr. OVER 36.5 PRA (58%, proj 37.2, actual 30): no stable stat pointed the other way
- Kenrich Williams OVER 14.5 PRA (58%, proj 14.8, actual 12): no stable stat pointed the other way
- Cam Spencer OVER 10.5 PTS (58%, proj 12.6, actual 10): no stable stat pointed the other way
- Christian Braun OVER 11.5 PTS (58%, proj 13.1, actual 7): no stable stat pointed the other way
- De'Aaron Fox UNDER 23.5 PRA (58%, proj 22.8, actual 27): no stable stat pointed the other way
- Payton Pritchard UNDER 13.5 PTS (58%, proj 13.6, actual 16): no stable stat pointed the other way
- OG Anunoby UNDER 16.5 PTS (58%, proj 16.4, actual 20): no stable stat pointed the other way
- Miles Bridges OVER 6.5 REB (58%, proj 7.0, actual 4): no stable stat pointed the other way
- Trey Lyles OVER 13.5 PRA (58%, proj 14.3, actual 8): no stable stat pointed the other way
- John Collins OVER 11.5 PTS (58%, proj 12.8, actual 8): no stable stat pointed the other way
- Devin Booker OVER 5.5 AST (57%, proj 5.7, actual 4): no stable stat pointed the other way
- De'Aaron Fox UNDER 14.5 PTS (57%, proj 13.3, actual 19): no stable stat pointed the other way
- Jared McCain OVER 18.5 PRA (57%, proj 18.2, actual 13): no stable stat pointed the other way
- Cameron Johnson OVER 12.5 PTS (57%, proj 13.8, actual 11): no stable stat pointed the other way
- Bennett Stirtz OVER 1.5 3PM (57%, proj 2.1, actual 0): no stable stat pointed the other way
- Derrick White UNDER 20.5 PRA (57%, proj 21.2, actual 24): no stable stat pointed the other way
- Paul George OVER 4.5 REB (57%, proj 4.9, actual 1): no stable stat pointed the other way
- Matisse Thybulle OVER 5.5 PTS (56%, proj 7.5, actual 2): no stable stat pointed the other way
- Domantas Sabonis OVER 11.5 REB (56%, proj 11.2, actual 11): no stable stat pointed the other way
- Jayson Tatum UNDER 7.0 REB (56%, proj 7.8, actual 11): volatility
- Ivica Zubac OVER 11.0 REB (56%, proj 11.5, actual 4): fg_pct_luck
- Jaden McDaniels OVER 1.5 3PM (56%, proj 1.7, actual 1): no stable stat pointed the other way
- Tyrese Maxey UNDER 37.5 PRA (56%, proj 34.8, actual 44): no stable stat pointed the other way
- Naji Marshall OVER 10.5 PTS (56%, proj 11.2, actual 4): no stable stat pointed the other way
- Dyson Daniels UNDER 10.5 PTS (56%, proj 9.9, actual 16): no stable stat pointed the other way
- Jayson Tatum OVER 2.5 3PM (56%, proj 3.0, actual 0): no stable stat pointed the other way
- Nickeil Alexander-Walker OVER 26.5 PRA (56%, proj 27.2, actual 14): no stable stat pointed the other way
- Isaiah Stewart OVER 8.5 PTS (56%, proj 10.4, actual 6): no stable stat pointed the other way
- Darius Acuff Jr. OVER 3.5 REB (56%, proj 3.6, actual 3): no stable stat pointed the other way
- Julian Champagnie OVER 17.5 PRA (56%, proj 19.9, actual 7): no stable stat pointed the other way
- Jayson Tatum OVER 39.5 PRA (56%, proj 40.1, actual 35): no stable stat pointed the other way
- Ziaire Williams UNDER 2.5 REB (56%, proj 2.4, actual 4): volatility
- Franz Wagner UNDER 23.5 PTS (56%, proj 24.3, actual 26): no stable stat pointed the other way
- Keegan Murray OVER 19.5 PRA (56%, proj 19.1, actual 14): no stable stat pointed the other way
- Christian Braun OVER 19.5 PRA (55%, proj 20.6, actual 14): no stable stat pointed the other way
- Jamal Murray OVER 5.0 AST (55%, proj 5.4, actual 3): no stable stat pointed the other way
- Noah Clowney UNDER 3.5 REB (55%, proj 3.9, actual 6): volatility
- Brayden Burries OVER 2.5 AST (55%, proj 2.6, actual 1): no stable stat pointed the other way
- Brook Lopez UNDER 1.5 AST (55%, proj 1.8, actual 2): volatility
- De'Aaron Fox OVER 5.5 AST (55%, proj 5.8, actual 5): no stable stat pointed the other way
- Precious Achiuwa OVER 9.5 PTS (55%, proj 10.6, actual 2): no stable stat pointed the other way
- Tyler Herro OVER 20.5 PTS (55%, proj 22.4, actual 19): no stable stat pointed the other way

## 2026-12-03

Graded picks at 55%+: 55-49 that day. Tested against 20,083 past projections (4,705 live, the rest replayed) and 1,231 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 9 miss(es) (does not pass every check yet)
- minutes_trend on REB: 3 miss(es) (does not pass every check yet)
- volatility on AST: 3 miss(es) (does not pass every check yet)

**Each miss:**
- Meleek Thomas OVER 1.5 3PM (75%, proj 2.3, actual 1): no stable stat pointed the other way
- Trae Young OVER 26.5 PRA (72%, proj 30.4, actual 24): no stable stat pointed the other way
- Keyonte George OVER 29.5 PRA (71%, proj 33.2, actual 25): no stable stat pointed the other way
- Meleek Thomas OVER 15.5 PRA (69%, proj 17.6, actual 7): no stable stat pointed the other way
- Jalen Smith UNDER 8.5 REB (69%, proj 7.2, actual 10): volatility
- Meleek Thomas OVER 10.5 PTS (68%, proj 12.9, actual 5): no stable stat pointed the other way
- Donovan Mitchell UNDER 4.5 REB (67%, proj 4.3, actual 6): volatility
- Buddy Hield UNDER 13.5 PTS (67%, proj 11.6, actual 17): no stable stat pointed the other way
- Keyonte George OVER 5.0 AST (66%, proj 6.4, actual 3): no stable stat pointed the other way
- Jusuf Nurkic OVER 6.5 AST (66%, proj 8.6, actual 2): no stable stat pointed the other way
- Jarrett Allen UNDER 27.5 PRA (65%, proj 25.3, actual 35): no stable stat pointed the other way
- Bilal Coulibaly OVER 6.5 PTS (65%, proj 8.7, actual 0): no stable stat pointed the other way
- Scoot Henderson UNDER 1.5 3PM (65%, proj 1.5, actual 4): no stable stat pointed the other way
- Jusuf Nurkic OVER 23.5 PRA (64%, proj 26.7, actual 11): no stable stat pointed the other way
- Jarrett Allen UNDER 9.5 REB (64%, proj 9.2, actual 12): volatility
- Alex Sarr OVER 8.5 PTS (64%, proj 11.3, actual 4): no stable stat pointed the other way
- Jarrett Allen UNDER 15.5 PTS (64%, proj 14.2, actual 22): no stable stat pointed the other way
- Bilal Coulibaly OVER 11.5 PRA (63%, proj 14.6, actual 3): no stable stat pointed the other way
- Buddy Hield UNDER 19.5 PRA (63%, proj 17.2, actual 26): no stable stat pointed the other way
- Tre Johnson OVER 1.5 REB (62%, proj 1.9, actual 1): minutes_trend
- Scoot Henderson UNDER 13.5 PTS (62%, proj 13.4, actual 26): no stable stat pointed the other way
- Toumani Camara UNDER 2.5 3PM (62%, proj 2.7, actual 4): no stable stat pointed the other way
- Trae Young OVER 16.5 PTS (62%, proj 18.8, actual 12): no stable stat pointed the other way
- Anthony Davis OVER 22.5 PTS (62%, proj 24.1, actual 19): no stable stat pointed the other way
- Sidy Cissoko UNDER 1.5 AST (62%, proj 1.7, actual 2): volatility
- James Harden UNDER 7.0 AST (61%, proj 6.7, actual 9): volatility
- Jrue Holiday UNDER 4.0 REB (61%, proj 4.3, actual 5): volatility
- Scoot Henderson UNDER 2.5 REB (60%, proj 3.0, actual 3): minutes_trend, volatility
- Ja Morant OVER 27.5 PRA (60%, proj 29.0, actual 19): no stable stat pointed the other way
- Alex Sarr OVER 15.5 PRA (60%, proj 18.5, actual 12): no stable stat pointed the other way
- Ja Morant OVER 6.5 AST (58%, proj 6.8, actual 4): no stable stat pointed the other way
- Jrue Holiday OVER 22.5 PRA (58%, proj 25.1, actual 20): no stable stat pointed the other way
- Sam Merrill UNDER 9.0 PTS (58%, proj 9.3, actual 14): no stable stat pointed the other way
- Tre Jones UNDER 12.5 PTS (58%, proj 12.4, actual 13): no stable stat pointed the other way
- Nic Claxton OVER 7.5 PTS (58%, proj 8.7, actual 4): no stable stat pointed the other way
- Kyshawn George UNDER 4.5 REB (58%, proj 4.7, actual 6): volatility
- Jusuf Nurkic OVER 8.0 REB (57%, proj 9.1, actual 4): minutes_trend
- Ace Bailey OVER 14.5 PTS (57%, proj 14.8, actual 13): no stable stat pointed the other way
- Sam Merrill UNDER 2.5 REB (57%, proj 3.0, actual 3): volatility
- Klay Thompson UNDER 18.5 PRA (56%, proj 19.1, actual 23): no stable stat pointed the other way
- Pelle Larsson OVER 10.5 PTS (56%, proj 11.4, actual 0): no stable stat pointed the other way
- Bobby Portis UNDER 5.0 REB (56%, proj 5.1, actual 8): volatility
- Ryan Conwell UNDER 7.5 PTS (56%, proj 8.2, actual 13): no stable stat pointed the other way
- Peyton Watson UNDER 19.5 PRA (56%, proj 18.8, actual 24): no stable stat pointed the other way
- Meleek Thomas OVER 2.5 REB (55%, proj 2.7, actual 2): no stable stat pointed the other way
- Kyshawn George UNDER 15.5 PTS (55%, proj 16.3, actual 28): no stable stat pointed the other way
- Darryn Peterson OVER 3.5 AST (55%, proj 3.9, actual 3): no stable stat pointed the other way
- Bam Adebayo UNDER 3.5 AST (55%, proj 3.8, actual 9): volatility
- Jaylon Tyson UNDER 4.5 REB (55%, proj 4.1, actual 5): volatility

## 2026-12-04

Graded picks at 55%+: 35-29 that day. Tested against 20,267 past projections (4,889 live, the rest replayed) and 1,295 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 4 miss(es) (does not pass every check yet)
- volatility on AST: 1 miss(es) (does not pass every check yet)

**Each miss:**
- Kentavious Caldwell-Pope OVER 4.5 PTS (76%, proj 7.4, actual 4): no stable stat pointed the other way
- Kentavious Caldwell-Pope OVER 8.5 PRA (75%, proj 12.3, actual 4): no stable stat pointed the other way
- Stephon Castle OVER 29.0 PRA (72%, proj 33.2, actual 27): no stable stat pointed the other way
- Nickeil Alexander-Walker UNDER 20.5 PTS (71%, proj 19.6, actual 21): no stable stat pointed the other way
- Anfernee Simons UNDER 1.5 AST (67%, proj 1.4, actual 2): volatility
- Stephon Castle OVER 17.5 PTS (66%, proj 19.7, actual 14): no stable stat pointed the other way
- VJ Edgecombe UNDER 1.5 3PM (66%, proj 1.6, actual 2): no stable stat pointed the other way
- Devin Vassell OVER 1.5 3PM (66%, proj 2.1, actual 1): no stable stat pointed the other way
- Julian Champagnie OVER 15.5 PRA (64%, proj 18.2, actual 10): no stable stat pointed the other way
- Luguentz Dort OVER 3.0 REB (62%, proj 3.4, actual 0): no stable stat pointed the other way
- Dylan Harper UNDER 27.5 PRA (62%, proj 27.6, actual 38): no stable stat pointed the other way
- Devin Vassell OVER 11.5 PTS (62%, proj 12.6, actual 7): no stable stat pointed the other way
- Stephon Castle UNDER 5.5 REB (62%, proj 5.8, actual 9): volatility
- Morez Johnson Jr. OVER 5.5 PTS (60%, proj 6.0, actual 4): no stable stat pointed the other way
- Tyrese Maxey UNDER 3.5 REB (59%, proj 3.3, actual 4): volatility
- Morez Johnson Jr. OVER 11.5 PRA (59%, proj 12.2, actual 7): no stable stat pointed the other way
- LeBron James UNDER 32.5 PRA (59%, proj 32.7, actual 36): no stable stat pointed the other way
- Anfernee Simons OVER 8.5 PTS (59%, proj 10.7, actual 0): no stable stat pointed the other way
- Nickeil Alexander-Walker OVER 2.5 AST (58%, proj 3.1, actual 2): no stable stat pointed the other way
- Julian Champagnie OVER 9.5 PTS (58%, proj 11.6, actual 6): no stable stat pointed the other way
- Stephon Castle OVER 6.5 AST (57%, proj 7.8, actual 4): no stable stat pointed the other way
- Devin Vassell OVER 18.0 PRA (57%, proj 20.0, actual 11): no stable stat pointed the other way
- Julian Champagnie OVER 4.5 REB (57%, proj 5.0, actual 2): no stable stat pointed the other way
- Dyson Daniels UNDER 10.5 PTS (57%, proj 10.0, actual 17): no stable stat pointed the other way
- Dominick Barlow OVER 8.5 PTS (56%, proj 10.2, actual 8): no stable stat pointed the other way
- P.J. Washington UNDER 6.5 REB (56%, proj 7.0, actual 8): volatility
- Devin Vassell OVER 2.5 AST (55%, proj 3.1, actual 2): no stable stat pointed the other way
- Cooper Flagg UNDER 6.5 REB (55%, proj 6.6, actual 7): volatility
- Max Christie OVER 5.5 PTS (55%, proj 7.4, actual 3): no stable stat pointed the other way

## 2026-12-05

Graded picks at 55%+: 41-37 that day. Tested against 20,466 past projections (5,088 live, the rest replayed) and 1,373 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 5 miss(es) (does not pass every check yet)
- fg_pct_luck on REB: 1 miss(es) (does not pass every check yet)
- minutes_trend on REB: 1 miss(es) (does not pass every check yet)
- minutes_trend on PRA: 1 miss(es) (does not pass every check yet)
- volatility on AST: 1 miss(es) (does not pass every check yet)

**Each miss:**
- Sam Hauser OVER 1.5 3PM (84%, proj 2.3, actual 0): no stable stat pointed the other way
- Duncan Robinson OVER 2.5 3PM (76%, proj 3.5, actual 1): no stable stat pointed the other way
- Paul Reed OVER 17.5 PRA (75%, proj 21.2, actual 5): no stable stat pointed the other way
- Kris Murray UNDER 12.5 PRA (72%, proj 10.1, actual 20): minutes_trend
- Duncan Robinson OVER 12.5 PTS (71%, proj 15.2, actual 10): no stable stat pointed the other way
- Kris Murray UNDER 4.5 REB (70%, proj 3.3, actual 7): minutes_trend, volatility
- Paul Reed OVER 6.0 REB (69%, proj 7.3, actual 1): no stable stat pointed the other way
- Sam Hauser OVER 6.0 PTS (69%, proj 8.2, actual 2): no stable stat pointed the other way
- Kris Murray UNDER 7.0 PTS (67%, proj 5.4, actual 9): no stable stat pointed the other way
- Duncan Robinson OVER 16.5 PRA (67%, proj 19.5, actual 14): no stable stat pointed the other way
- Isaiah Stewart UNDER 4.5 REB (67%, proj 3.9, actual 7): volatility
- Neemias Queta OVER 18.5 PRA (66%, proj 21.6, actual 18): no stable stat pointed the other way
- Paul George OVER 2.5 3PM (65%, proj 3.2, actual 0): no stable stat pointed the other way
- Jayson Tatum UNDER 25.5 PTS (65%, proj 26.1, actual 27): no stable stat pointed the other way
- Taylor Hendricks UNDER 4.5 REB (64%, proj 3.9, actual 5): volatility
- Scoot Henderson UNDER 1.5 3PM (63%, proj 1.7, actual 3): no stable stat pointed the other way
- Jayson Tatum OVER 6.5 AST (63%, proj 6.7, actual 6): no stable stat pointed the other way
- Sam Hauser OVER 2.5 REB (63%, proj 3.1, actual 2): no stable stat pointed the other way
- Toumani Camara UNDER 1.5 AST (63%, proj 1.7, actual 3): volatility
- Paul Reed OVER 9.5 PTS (63%, proj 11.9, actual 2): no stable stat pointed the other way
- Robert Williams III OVER 5.5 PTS (62%, proj 6.6, actual 0): no stable stat pointed the other way
- Donovan Clingan OVER 12.5 REB (61%, proj 12.4, actual 6): no stable stat pointed the other way
- Mitchell Robinson OVER 6.0 REB (61%, proj 6.7, actual 5): no stable stat pointed the other way
- Robert Williams III UNDER 6.5 REB (60%, proj 6.3, actual 10): fg_pct_luck, volatility
- Jaylen Wells OVER 9.5 PTS (60%, proj 10.7, actual 9): no stable stat pointed the other way
- Ausar Thompson UNDER 7.5 REB (60%, proj 7.4, actual 13): volatility
- Sam Hauser OVER 10.5 PRA (60%, proj 12.5, actual 4): no stable stat pointed the other way
- Mitchell Robinson OVER 11.5 PRA (60%, proj 12.4, actual 9): no stable stat pointed the other way
- Ausar Thompson UNDER 23.5 PRA (59%, proj 23.0, actual 41): no stable stat pointed the other way
- Ja Morant UNDER 19.5 PTS (59%, proj 17.6, actual 26): no stable stat pointed the other way
- Jayson Tatum OVER 40.5 PRA (58%, proj 41.6, actual 39): no stable stat pointed the other way
- Ty Jerome OVER 4.0 AST (58%, proj 4.9, actual 3): no stable stat pointed the other way
- Paul George OVER 17.5 PTS (57%, proj 19.5, actual 16): no stable stat pointed the other way
- Daniss Jenkins UNDER 23.5 PRA (57%, proj 21.2, actual 27): no stable stat pointed the other way
- Isaiah Joe UNDER 21.5 PRA (56%, proj 20.4, actual 22): no stable stat pointed the other way
- Neemias Queta OVER 7.0 REB (56%, proj 8.6, actual 6): no stable stat pointed the other way
- Isaiah Joe UNDER 15.5 PTS (56%, proj 15.3, actual 21): no stable stat pointed the other way

## 2026-12-06

Graded picks at 55%+: 123-103 that day. Tested against 21,081 past projections (5,703 live, the rest replayed) and 1,599 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 10 miss(es) (does not pass every check yet)
- volatility on AST: 7 miss(es) (does not pass every check yet)
- minutes_trend on REB: 2 miss(es) (does not pass every check yet)
- minutes_trend on AST: 2 miss(es) (does not pass every check yet)

**Each miss:**
- Keaton Wagler OVER 13.5 PRA (82%, proj 17.8, actual 11): no stable stat pointed the other way
- Terrence Shannon Jr. UNDER 17.5 PTS (77%, proj 14.2, actual 18): no stable stat pointed the other way
- Jalen Suggs UNDER 11.5 PTS (75%, proj 9.3, actual 13): no stable stat pointed the other way
- DeMar DeRozan UNDER 15.5 PRA (74%, proj 12.7, actual 26): no stable stat pointed the other way
- Khaman Maluach UNDER 6.5 REB (73%, proj 5.8, actual 7): volatility
- Brayden Burries OVER 4.5 REB (73%, proj 5.8, actual 3): no stable stat pointed the other way
- Bones Hyland UNDER 24.5 PRA (72%, proj 19.0, actual 26): no stable stat pointed the other way
- Goga Bitadze UNDER 14.5 PRA (72%, proj 12.0, actual 18): no stable stat pointed the other way
- Jonathan Kuminga UNDER 17.5 PTS (71%, proj 15.1, actual 21): no stable stat pointed the other way
- Brandon Ingram UNDER 28.5 PRA (71%, proj 25.8, actual 43): no stable stat pointed the other way
- Darius Garland UNDER 6.5 AST (70%, proj 6.0, actual 7): volatility
- Bones Hyland UNDER 2.5 REB (69%, proj 2.1, actual 5): minutes_trend, volatility
- Ace Bailey OVER 5.5 REB (69%, proj 6.1, actual 5): no stable stat pointed the other way
- Domantas Sabonis OVER 31.5 PRA (68%, proj 34.8, actual 25): no stable stat pointed the other way
- Tari Eason OVER 14.5 PRA (68%, proj 17.2, actual 14): no stable stat pointed the other way
- Tre Johnson OVER 9.5 PRA (68%, proj 12.5, actual 1): no stable stat pointed the other way
- Karl-Anthony Towns OVER 1.5 3PM (68%, proj 2.2, actual 1): no stable stat pointed the other way
- Brandon Ingram UNDER 18.5 PTS (68%, proj 16.0, actual 35): no stable stat pointed the other way
- Brice Sensabaugh UNDER 22.5 PRA (67%, proj 20.0, actual 23): no stable stat pointed the other way
- Goga Bitadze UNDER 6.0 PTS (67%, proj 5.5, actual 8): no stable stat pointed the other way
- Donovan Mitchell UNDER 4.5 REB (66%, proj 4.4, actual 5): volatility
- Jabari Smith Jr. UNDER 21.5 PRA (66%, proj 20.5, actual 29): no stable stat pointed the other way
- Tre Johnson OVER 6.5 PTS (66%, proj 9.3, actual 0): no stable stat pointed the other way
- Shai Gilgeous-Alexander OVER 30.5 PTS (65%, proj 33.2, actual 23): no stable stat pointed the other way
- Jusuf Nurkic OVER 0.5 3PM (65%, proj 0.9, actual 0): no stable stat pointed the other way
- Luka Doncic OVER 45.5 PRA (65%, proj 49.2, actual 45): no stable stat pointed the other way
- Marcus Smart OVER 9.5 PRA (65%, proj 12.3, actual 8): no stable stat pointed the other way
- Fred VanVleet OVER 2.5 3PM (65%, proj 2.8, actual 1): no stable stat pointed the other way
- Karl-Anthony Towns OVER 21.5 PTS (65%, proj 22.9, actual 20): no stable stat pointed the other way
- Domantas Sabonis OVER 13.5 PTS (65%, proj 16.6, actual 8): no stable stat pointed the other way
- DeMar DeRozan UNDER 8.5 PTS (65%, proj 9.1, actual 19): no stable stat pointed the other way
- Collin Gillespie UNDER 3.5 REB (65%, proj 3.6, actual 6): volatility
- Keegan Murray UNDER 1.5 3PM (64%, proj 1.1, actual 5): no stable stat pointed the other way
- Shai Gilgeous-Alexander OVER 41.5 PRA (64%, proj 43.1, actual 41): no stable stat pointed the other way
- Brook Lopez OVER 17.5 PRA (64%, proj 21.1, actual 9): no stable stat pointed the other way
- Goga Bitadze UNDER 6.0 REB (64%, proj 5.5, actual 9): minutes_trend, volatility
- Wendell Carter Jr. OVER 8.0 REB (64%, proj 8.8, actual 7): no stable stat pointed the other way
- Jonathan Kuminga UNDER 27.5 PRA (63%, proj 24.1, actual 29): no stable stat pointed the other way
- Brice Sensabaugh UNDER 2.5 3PM (63%, proj 2.4, actual 3): no stable stat pointed the other way
- Brice Sensabaugh UNDER 15.5 PTS (63%, proj 13.9, actual 19): no stable stat pointed the other way
- Jaxson Hayes UNDER 1.5 AST (63%, proj 1.5, actual 2): volatility
- Jabari Smith Jr. UNDER 13.5 PTS (63%, proj 13.3, actual 20): no stable stat pointed the other way
- Aaron Gordon UNDER 19.5 PRA (63%, proj 18.1, actual 20): no stable stat pointed the other way
- Kenrich Williams UNDER 1.5 3PM (63%, proj 1.6, actual 3): no stable stat pointed the other way
- Alex Sarr OVER 8.5 PTS (63%, proj 11.9, actual 2): no stable stat pointed the other way
- Joan Beringer UNDER 5.5 PTS (63%, proj 6.7, actual 8): no stable stat pointed the other way
- Khaman Maluach UNDER 15.5 PRA (63%, proj 13.6, actual 20): no stable stat pointed the other way
- Bilal Coulibaly OVER 10.5 PRA (62%, proj 12.2, actual 10): no stable stat pointed the other way
- Brandon Ingram OVER 5.5 REB (62%, proj 5.6, actual 4): no stable stat pointed the other way
- Terrence Shannon Jr. UNDER 1.5 3PM (62%, proj 1.5, actual 2): no stable stat pointed the other way
- Jusuf Nurkic OVER 23.5 PRA (62%, proj 25.5, actual 21): no stable stat pointed the other way
- Sandro Mamukelashvili UNDER 4.0 REB (62%, proj 4.2, actual 6): volatility
- Isaiah Hartenstein UNDER 7.5 PTS (62%, proj 7.6, actual 8): no stable stat pointed the other way
- Kevin Durant OVER 3.5 AST (62%, proj 4.1, actual 3): no stable stat pointed the other way
- Alex Sarr OVER 15.5 PRA (62%, proj 19.8, actual 9): no stable stat pointed the other way
- Collin Gillespie UNDER 3.5 AST (62%, proj 3.6, actual 8): volatility
- Quentin Grimes UNDER 1.5 3PM (61%, proj 2.1, actual 2): no stable stat pointed the other way
- Franz Wagner UNDER 6.5 AST (61%, proj 6.7, actual 7): volatility
- Devin Booker UNDER 25.5 PTS (61%, proj 24.6, actual 31): no stable stat pointed the other way
- Brook Lopez OVER 11.5 PTS (61%, proj 13.9, actual 1): no stable stat pointed the other way
- Donovan Mitchell UNDER 4.5 AST (61%, proj 5.0, actual 8): volatility
- Jared McCain UNDER 13.5 PTS (61%, proj 13.8, actual 21): no stable stat pointed the other way
- Brayden Burries OVER 10.5 PTS (61%, proj 12.4, actual 7): no stable stat pointed the other way
- Fred VanVleet OVER 12.5 PTS (61%, proj 13.3, actual 9): no stable stat pointed the other way
- Christian Braun OVER 11.5 PTS (61%, proj 13.5, actual 7): no stable stat pointed the other way
- Amen Thompson UNDER 3.5 AST (60%, proj 3.5, actual 4): volatility
- Derrick Jones Jr. UNDER 4.0 REB (60%, proj 4.3, actual 5): volatility
- Karl-Anthony Towns OVER 39.5 PRA (60%, proj 41.5, actual 35): no stable stat pointed the other way
- Terrence Shannon Jr. UNDER 3.5 AST (60%, proj 2.9, actual 5): minutes_trend, volatility
- Austin Reaves UNDER 4.0 REB (60%, proj 4.0, actual 5): volatility
- Luka Doncic OVER 31.5 PTS (60%, proj 34.8, actual 27): no stable stat pointed the other way
- Devin Booker UNDER 33.5 PRA (60%, proj 32.8, actual 36): no stable stat pointed the other way
- Christian Braun OVER 18.5 PRA (59%, proj 21.0, actual 11): no stable stat pointed the other way
- Jalen Brunson UNDER 37.5 PRA (59%, proj 36.0, actual 47): no stable stat pointed the other way
- Josh Hart UNDER 9.5 PTS (58%, proj 8.8, actual 15): no stable stat pointed the other way
- De'Andre Hunter UNDER 4.5 REB (58%, proj 4.5, actual 10): volatility
- Rui Hachimura OVER 20.5 PRA (58%, proj 22.2, actual 9): no stable stat pointed the other way
- Kevin Durant OVER 29.5 PRA (58%, proj 30.5, actual 19): no stable stat pointed the other way
- Christian Braun OVER 4.5 REB (58%, proj 4.8, actual 2): no stable stat pointed the other way
- Bones Hyland UNDER 2.5 3PM (58%, proj 2.6, actual 3): no stable stat pointed the other way
- Jalen Brunson UNDER 27.5 PTS (58%, proj 25.9, actual 37): no stable stat pointed the other way
- Quentin Grimes OVER 2.5 REB (57%, proj 3.1, actual 1): no stable stat pointed the other way
- Kyle Kuzma OVER 1.5 3PM (57%, proj 1.9, actual 0): no stable stat pointed the other way
- Walker Kessler OVER 11.5 PTS (57%, proj 13.5, actual 6): no stable stat pointed the other way
- Jake LaRavia OVER 1.5 AST (57%, proj 1.9, actual 1): no stable stat pointed the other way
- James Harden OVER 28.5 PRA (57%, proj 31.0, actual 22): no stable stat pointed the other way
- Rui Hachimura OVER 13.5 PTS (57%, proj 14.6, actual 7): no stable stat pointed the other way
- Jamal Murray OVER 34.5 PRA (57%, proj 36.4, actual 24): no stable stat pointed the other way
- Keaton Wagler OVER 2.5 REB (57%, proj 3.5, actual 1): no stable stat pointed the other way
- Kyle Kuzma OVER 13.5 PTS (57%, proj 14.6, actual 4): no stable stat pointed the other way
- Bennett Stirtz UNDER 8.5 PTS (57%, proj 8.2, actual 12): no stable stat pointed the other way
- Anthony Black OVER 19.5 PRA (56%, proj 24.3, actual 19): no stable stat pointed the other way
- Darryn Peterson UNDER 27.5 PRA (56%, proj 26.6, actual 28): no stable stat pointed the other way
- Ajay Mitchell OVER 3.5 REB (56%, proj 3.8, actual 2): no stable stat pointed the other way
- Precious Achiuwa UNDER 4.5 REB (56%, proj 4.6, actual 5): volatility
- James Harden OVER 6.0 AST (56%, proj 6.5, actual 5): no stable stat pointed the other way
- Franz Wagner UNDER 37.5 PRA (56%, proj 38.0, actual 51): no stable stat pointed the other way
- James Harden OVER 18.5 PTS (55%, proj 19.9, actual 12): no stable stat pointed the other way
- Anthony Black OVER 11.5 PTS (55%, proj 14.5, actual 8): no stable stat pointed the other way
- Anthony Black OVER 3.5 AST (55%, proj 5.1, actual 3): minutes_trend
- Karl-Anthony Towns OVER 4.0 AST (55%, proj 4.8, actual 2): no stable stat pointed the other way
- Walker Kessler OVER 25.5 PRA (55%, proj 26.6, actual 23): no stable stat pointed the other way
- Kyle Kuzma OVER 5.0 REB (55%, proj 5.4, actual 0): no stable stat pointed the other way

## 2026-12-07

Graded picks at 55%+: 73-56 that day. Tested against 21,459 past projections (6,081 live, the rest replayed) and 1,728 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 7 miss(es) (does not pass every check yet)
- opp_pace on PRA: 6 miss(es) (does not pass every check yet)
- volatility on AST: 4 miss(es) (does not pass every check yet)
- fg_pct_luck on REB: 1 miss(es) (does not pass every check yet)
- minutes_trend on AST: 1 miss(es) (does not pass every check yet)

**Each miss:**
- Ryan Kalkbrenner OVER 3.5 REB (78%, proj 5.2, actual 2): no stable stat pointed the other way
- Saddiq Bey OVER 19.5 PRA (78%, proj 24.6, actual 14): no stable stat pointed the other way
- Saddiq Bey OVER 4.0 REB (76%, proj 5.2, actual 3): no stable stat pointed the other way
- Klay Thompson UNDER 2.5 AST (73%, proj 2.1, actual 4): volatility
- Trey Murphy III OVER 24.5 PRA (72%, proj 28.4, actual 16): no stable stat pointed the other way
- Ivica Zubac UNDER 25.5 PRA (71%, proj 21.3, actual 32): opp_pace
- Coby White OVER 25.5 PRA (69%, proj 27.5, actual 25): no stable stat pointed the other way
- Ivica Zubac UNDER 12.5 PTS (68%, proj 10.3, actual 16): no stable stat pointed the other way
- Grant Williams OVER 6.5 PTS (68%, proj 8.4, actual 0): no stable stat pointed the other way
- Andrew Nembhard OVER 6.5 AST (68%, proj 8.2, actual 6): no stable stat pointed the other way
- Saddiq Bey OVER 13.5 PTS (68%, proj 16.4, actual 7): no stable stat pointed the other way
- Herbert Jones OVER 9.5 PRA (67%, proj 13.6, actual 7): no stable stat pointed the other way
- Trey Murphy III OVER 4.5 REB (67%, proj 5.4, actual 2): no stable stat pointed the other way
- Brandin Podziemski OVER 15.5 PTS (67%, proj 17.6, actual 12): no stable stat pointed the other way
- Trey Murphy III OVER 17.5 PTS (66%, proj 19.7, actual 12): no stable stat pointed the other way
- Andrew Nembhard OVER 24.5 PRA (65%, proj 26.5, actual 13): no stable stat pointed the other way
- Gui Santos UNDER 9.5 PTS (65%, proj 9.0, actual 13): no stable stat pointed the other way
- Yves Missi OVER 6.5 REB (65%, proj 7.9, actual 5): fg_pct_luck
- Trey Murphy III OVER 2.5 3PM (64%, proj 2.8, actual 1): no stable stat pointed the other way
- Derik Queen OVER 9.5 PTS (64%, proj 11.6, actual 7): no stable stat pointed the other way
- Grant Williams OVER 11.5 PRA (64%, proj 12.5, actual 5): no stable stat pointed the other way
- Day'Ron Sharpe UNDER 8.5 REB (63%, proj 8.2, actual 9): volatility
- Charles Bassey UNDER 8.0 REB (62%, proj 7.0, actual 11): volatility
- Draymond Green UNDER 16.5 PRA (62%, proj 15.6, actual 24): opp_pace
- Tre Jones UNDER 5.0 AST (62%, proj 5.0, actual 6): minutes_trend, volatility
- Ivica Zubac UNDER 10.5 REB (61%, proj 9.3, actual 12): volatility
- Kelly Oubre Jr. UNDER 1.5 3PM (61%, proj 1.6, actual 4): no stable stat pointed the other way
- Davion Mitchell OVER 14.5 PTS (61%, proj 15.6, actual 11): no stable stat pointed the other way
- Kelly Oubre Jr. UNDER 4.0 REB (61%, proj 4.1, actual 5): volatility
- Jakob Poeltl UNDER 19.5 PRA (61%, proj 19.3, actual 30): opp_pace
- Davion Mitchell OVER 8.5 AST (61%, proj 8.7, actual 8): no stable stat pointed the other way
- Andrew Nembhard OVER 14.5 PTS (60%, proj 15.7, actual 5): no stable stat pointed the other way
- Herbert Jones OVER 5.5 PTS (60%, proj 7.8, actual 3): no stable stat pointed the other way
- Obi Toppin UNDER 3.5 REB (60%, proj 3.6, actual 6): volatility
- Brandin Podziemski OVER 24.5 PRA (60%, proj 26.1, actual 22): no stable stat pointed the other way
- Michael Porter Jr. OVER 30.5 PRA (59%, proj 31.1, actual 28): no stable stat pointed the other way
- Brandin Podziemski UNDER 5.0 REB (59%, proj 4.7, actual 9): volatility
- Noa Essengue OVER 6.5 PTS (59%, proj 6.6, actual 6): no stable stat pointed the other way
- Tre Jones UNDER 20.5 PRA (59%, proj 20.2, actual 21): opp_pace
- Al Horford OVER 4.0 REB (59%, proj 4.0, actual 3): no stable stat pointed the other way
- Draymond Green UNDER 6.0 AST (59%, proj 5.4, actual 9): volatility
- Immanuel Quickley OVER 2.5 3PM (58%, proj 2.8, actual 1): no stable stat pointed the other way
- Keon Ellis UNDER 5.5 PTS (58%, proj 5.3, actual 9): no stable stat pointed the other way
- Derik Queen OVER 18.5 PRA (57%, proj 21.0, actual 13): no stable stat pointed the other way
- Day'Ron Sharpe UNDER 4.0 AST (57%, proj 3.9, actual 5): volatility
- Patrick Williams OVER 5.5 PTS (57%, proj 6.1, actual 5): no stable stat pointed the other way
- Aaron Nesmith UNDER 19.5 PRA (57%, proj 18.9, actual 23): opp_pace
- De'Anthony Melton OVER 1.5 3PM (57%, proj 2.2, actual 0): no stable stat pointed the other way
- T.J. McConnell OVER 15.5 PRA (57%, proj 16.8, actual 12): no stable stat pointed the other way
- Ja'Kobe Walter UNDER 3.5 REB (57%, proj 3.3, actual 4): volatility
- De'Anthony Melton OVER 15.5 PRA (56%, proj 18.6, actual 14): no stable stat pointed the other way
- Yaxel Lendeborg OVER 30.5 PRA (56%, proj 31.8, actual 21): no stable stat pointed the other way
- Derik Queen OVER 6.0 REB (56%, proj 7.2, actual 4): no stable stat pointed the other way
- Michael Porter Jr. OVER 21.5 PTS (56%, proj 21.8, actual 21): no stable stat pointed the other way
- Bam Adebayo OVER 20.5 PTS (56%, proj 20.4, actual 20): no stable stat pointed the other way
- Danny Wolf UNDER 17.5 PRA (55%, proj 16.0, actual 36): opp_pace

## 2026-12-08

Graded picks at 55%+: 40-33 that day. Tested against 21,643 past projections (6,265 live, the rest replayed) and 1,801 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- volatility on REB: 3 miss(es) (does not pass every check yet)
- opp_pace on PRA: 1 miss(es) (does not pass every check yet)
- volatility on AST: 1 miss(es) (does not pass every check yet)

**Each miss:**
- Sam Hauser OVER 5.5 PTS (81%, proj 7.5, actual 3): no stable stat pointed the other way
- Sam Hauser OVER 1.5 3PM (75%, proj 2.2, actual 1): no stable stat pointed the other way
- Baylor Scheierman OVER 2.5 REB (74%, proj 3.3, actual 2): no stable stat pointed the other way
- Zuby Ejiofor OVER 3.5 REB (70%, proj 3.9, actual 1): no stable stat pointed the other way
- Stephon Castle OVER 5.0 REB (70%, proj 5.6, actual 4): no stable stat pointed the other way
- Sam Hauser OVER 9.5 PRA (69%, proj 11.5, actual 6): no stable stat pointed the other way
- Keldon Johnson OVER 12.5 PRA (69%, proj 15.0, actual 9): no stable stat pointed the other way
- Jalen Johnson OVER 36.5 PRA (66%, proj 39.3, actual 25): no stable stat pointed the other way
- Neemias Queta OVER 18.5 PRA (66%, proj 21.4, actual 17): no stable stat pointed the other way
- Kingston Flemings UNDER 0.5 3PM (66%, proj 0.5, actual 1): no stable stat pointed the other way
- Jaylen Wells OVER 1.5 3PM (65%, proj 1.9, actual 1): no stable stat pointed the other way
- Jalen Johnson OVER 9.5 REB (64%, proj 10.3, actual 7): no stable stat pointed the other way
- Stephon Castle OVER 29.5 PRA (64%, proj 31.1, actual 28): no stable stat pointed the other way
- Isaiah Stewart UNDER 4.5 REB (64%, proj 4.3, actual 6): volatility
- Jayson Tatum UNDER 25.5 PTS (64%, proj 26.0, actual 33): no stable stat pointed the other way
- Dylan Harper OVER 4.5 REB (62%, proj 5.0, actual 1): no stable stat pointed the other way
- Keldon Johnson OVER 7.0 PTS (62%, proj 8.5, actual 6): no stable stat pointed the other way
- Sam Hauser OVER 2.5 REB (61%, proj 2.9, actual 2): no stable stat pointed the other way
- Devin Vassell OVER 3.5 REB (61%, proj 3.9, actual 3): no stable stat pointed the other way
- Taylor Hendricks UNDER 4.0 REB (61%, proj 3.8, actual 7): volatility
- Cam Spencer UNDER 14.5 PTS (60%, proj 14.2, actual 15): no stable stat pointed the other way
- Keldon Johnson OVER 4.0 REB (59%, proj 4.7, actual 2): no stable stat pointed the other way
- Jaylen Wells OVER 14.5 PRA (59%, proj 15.8, actual 12): no stable stat pointed the other way
- Jayson Tatum UNDER 8.0 REB (58%, proj 8.3, actual 10): volatility
- Jalen Johnson OVER 20.5 PTS (58%, proj 22.2, actual 14): no stable stat pointed the other way
- Neemias Queta OVER 9.5 PTS (57%, proj 11.4, actual 8): no stable stat pointed the other way
- De'Aaron Fox UNDER 23.5 PRA (57%, proj 23.3, actual 24): opp_pace
- Baylor Scheierman OVER 8.5 PRA (57%, proj 10.1, actual 6): no stable stat pointed the other way
- De'Aaron Fox UNDER 5.5 AST (56%, proj 5.7, actual 7): volatility
- Nickeil Alexander-Walker UNDER 19.5 PTS (56%, proj 19.1, actual 20): no stable stat pointed the other way
- Dylan Harper OVER 18.5 PTS (55%, proj 19.0, actual 5): no stable stat pointed the other way
- Julian Champagnie OVER 9.0 PTS (55%, proj 10.8, actual 6): no stable stat pointed the other way
- Isaiah Stewart OVER 9.5 PTS (55%, proj 10.6, actual 8): no stable stat pointed the other way

## 2026-12-10

Graded picks at 55%+: 209-197 that day. Tested against 22,816 past projections (7,438 live, the rest replayed) and 2,207 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- rest_days on AST: 20 miss(es) (does not pass every check yet)
- volatility on REB: 19 miss(es) (does not pass every check yet)
- opp_pace on PRA: 17 miss(es) (does not pass every check yet)
- volatility on AST: 14 miss(es) (does not pass every check yet)
- minutes_trend on REB: 11 miss(es) (does not pass every check yet)
- team_pace on 3PM: 9 miss(es) (does not pass every check yet)
- minutes_trend on PRA: 6 miss(es) (does not pass every check yet)
- minutes_trend on AST: 3 miss(es) (does not pass every check yet)

**Each miss:**
- Austin Reaves UNDER 6.5 AST (83%, proj 4.9, actual 7): volatility
- Isaiah Joe UNDER 3.5 REB (81%, proj 2.7, actual 5): minutes_trend, volatility
- Grayson Allen OVER 2.5 3PM (80%, proj 3.3, actual 2): no stable stat pointed the other way
- Collin Sexton UNDER 18.5 PRA (76%, proj 13.5, actual 21): opp_pace
- Austin Reaves UNDER 39.5 PRA (75%, proj 34.8, actual 44): opp_pace
- Klay Thompson UNDER 2.5 AST (74%, proj 2.1, actual 5): volatility
- Collin Sexton UNDER 13.5 PTS (74%, proj 9.8, actual 16): no stable stat pointed the other way
- Trey Murphy III OVER 2.5 AST (73%, proj 3.0, actual 2): rest_days
- Day'Ron Sharpe UNDER 9.0 REB (72%, proj 7.6, actual 13): minutes_trend, volatility
- LeBron James OVER 30.5 PRA (72%, proj 33.5, actual 24): no stable stat pointed the other way
- Ace Bailey OVER 4.5 REB (72%, proj 5.6, actual 2): no stable stat pointed the other way
- Shai Gilgeous-Alexander OVER 40.5 PRA (72%, proj 42.9, actual 36): no stable stat pointed the other way
- Stephen Curry OVER 25.0 PTS (72%, proj 29.2, actual 23): no stable stat pointed the other way
- Stephen Curry OVER 32.5 PRA (71%, proj 37.2, actual 30): minutes_trend
- Matisse Thybulle UNDER 2.5 REB (71%, proj 2.6, actual 5): volatility
- Derrick Jones Jr. OVER 8.5 PTS (71%, proj 10.8, actual 6): no stable stat pointed the other way
- Andrew Nembhard OVER 5.5 AST (71%, proj 7.4, actual 4): rest_days
- LeBron James OVER 17.5 PTS (71%, proj 19.8, actual 12): no stable stat pointed the other way
- Aday Mara OVER 10.5 PTS (71%, proj 12.2, actual 10): no stable stat pointed the other way
- Jaden McDaniels OVER 6.0 REB (70%, proj 6.3, actual 5): no stable stat pointed the other way
- Quentin Grimes UNDER 23.5 PRA (70%, proj 18.7, actual 29): opp_pace
- James Harden OVER 2.5 3PM (70%, proj 3.3, actual 2): no stable stat pointed the other way
- Austin Reaves UNDER 29.5 PTS (70%, proj 25.8, actual 34): no stable stat pointed the other way
- Nic Claxton OVER 5.5 PTS (69%, proj 8.0, actual 5): no stable stat pointed the other way
- Scottie Barnes UNDER 6.0 AST (69%, proj 5.6, actual 11): volatility
- Dennis Schroder OVER 2.5 AST (69%, proj 4.2, actual 2): minutes_trend, rest_days
- Quentin Grimes UNDER 14.5 PTS (69%, proj 12.9, actual 24): no stable stat pointed the other way
- Dennis Schroder OVER 1.5 REB (69%, proj 3.0, actual 0): minutes_trend
- Bones Hyland UNDER 2.5 REB (68%, proj 2.4, actual 3): minutes_trend, volatility
- Grayson Allen OVER 2.5 REB (68%, proj 3.6, actual 2): no stable stat pointed the other way
- Khaman Maluach UNDER 7.0 REB (68%, proj 6.0, actual 9): minutes_trend, volatility
- Yves Missi OVER 5.5 REB (67%, proj 7.3, actual 5): minutes_trend
- Tyrese Maxey OVER 22.5 PTS (67%, proj 23.8, actual 19): no stable stat pointed the other way
- Saddiq Bey OVER 12.5 PTS (67%, proj 14.8, actual 11): no stable stat pointed the other way
- Donovan Mitchell OVER 35.5 PRA (67%, proj 39.2, actual 28): no stable stat pointed the other way
- Tre Jones UNDER 0.5 3PM (67%, proj 0.3, actual 1): team_pace
- Sandro Mamukelashvili UNDER 8.5 PTS (67%, proj 7.9, actual 10): no stable stat pointed the other way
- Trae Young UNDER 2.5 REB (67%, proj 2.4, actual 5): volatility
- Mikel Brown Jr. UNDER 22.5 PRA (67%, proj 19.8, actual 35): minutes_trend, opp_pace
- Goga Bitadze UNDER 7.0 REB (67%, proj 6.4, actual 9): minutes_trend, volatility
- Dennis Schroder OVER 11.5 PRA (66%, proj 16.4, actual 3): minutes_trend
- Tyrese Maxey OVER 30.5 PRA (66%, proj 33.0, actual 27): no stable stat pointed the other way
- Kris Dunn OVER 11.0 PRA (66%, proj 13.6, actual 7): no stable stat pointed the other way
- Andrew Nembhard UNDER 2.5 REB (66%, proj 2.3, actual 3): volatility
- Jordan Goodwin OVER 1.5 AST (66%, proj 2.4, actual 0): rest_days
- Isaiah Joe UNDER 2.5 AST (66%, proj 2.3, actual 8): minutes_trend, volatility
- Alperen Sengun OVER 0.5 3PM (66%, proj 0.8, actual 0): no stable stat pointed the other way
- Ausar Thompson UNDER 26.5 PRA (66%, proj 25.8, actual 30): opp_pace
- Josh Giddey UNDER 1.5 3PM (65%, proj 1.2, actual 3): team_pace
- Brook Lopez OVER 15.5 PRA (65%, proj 19.3, actual 10): no stable stat pointed the other way
- Klay Thompson UNDER 18.5 PRA (65%, proj 17.6, actual 21): opp_pace
- Jabari Smith Jr. OVER 1.5 AST (65%, proj 1.9, actual 1): rest_days
- Daniss Jenkins UNDER 5.0 AST (65%, proj 4.7, actual 6): volatility
- Tre Johnson UNDER 1.5 3PM (65%, proj 1.4, actual 3): team_pace
- Wendell Carter Jr. OVER 1.5 AST (65%, proj 1.8, actual 0): rest_days
- Pelle Larsson OVER 2.5 AST (64%, proj 3.3, actual 1): rest_days
- Andrew Nembhard OVER 1.5 3PM (64%, proj 1.8, actual 0): no stable stat pointed the other way
- Brook Lopez OVER 4.5 REB (64%, proj 5.0, actual 2): no stable stat pointed the other way
- Saddiq Bey OVER 19.0 PRA (64%, proj 22.1, actual 18): no stable stat pointed the other way
- Brook Lopez OVER 9.5 PTS (64%, proj 12.7, actual 7): no stable stat pointed the other way
- Jared McCain OVER 2.5 REB (64%, proj 3.0, actual 1): no stable stat pointed the other way
- Shai Gilgeous-Alexander OVER 30.5 PTS (64%, proj 32.7, actual 25): no stable stat pointed the other way
- Moussa Diabate OVER 9.5 REB (64%, proj 10.9, actual 9): no stable stat pointed the other way
- Domantas Sabonis OVER 29.5 PRA (64%, proj 32.0, actual 19): minutes_trend
- Jaden McDaniels UNDER 3.5 AST (64%, proj 3.5, actual 7): volatility
- Donovan Mitchell OVER 25.5 PTS (64%, proj 29.1, actual 20): no stable stat pointed the other way
- Rudy Gobert UNDER 23.5 PRA (63%, proj 21.1, actual 25): opp_pace
- Jalen Smith UNDER 7.5 REB (63%, proj 6.7, actual 9): volatility
- Brandon Ingram UNDER 29.5 PRA (63%, proj 28.6, actual 30): opp_pace
- Sidy Cissoko UNDER 7.5 PTS (63%, proj 7.7, actual 14): no stable stat pointed the other way
- Bam Adebayo UNDER 9.5 REB (63%, proj 8.9, actual 11): volatility
- John Collins UNDER 21.5 PRA (63%, proj 19.0, actual 23): opp_pace
- James Harden OVER 29.5 PRA (63%, proj 34.1, actual 29): no stable stat pointed the other way
- Obi Toppin OVER 9.5 PTS (63%, proj 11.5, actual 9): no stable stat pointed the other way
- Donovan Mitchell UNDER 4.5 REB (63%, proj 4.6, actual 5): volatility
- Brice Sensabaugh UNDER 2.5 3PM (63%, proj 2.5, actual 3): team_pace
- Matisse Thybulle UNDER 11.5 PRA (63%, proj 10.8, actual 18): opp_pace
- Ayo Dosunmu UNDER 4.0 REB (63%, proj 3.9, actual 5): volatility
- Mikel Brown Jr. UNDER 4.5 AST (63%, proj 3.9, actual 5): minutes_trend, volatility
- Fred VanVleet OVER 2.5 3PM (63%, proj 2.4, actual 2): no stable stat pointed the other way
- Alex Caruso UNDER 3.5 REB (62%, proj 3.5, actual 4): minutes_trend, volatility
- Jarrett Allen OVER 12.5 PTS (62%, proj 14.1, actual 7): no stable stat pointed the other way
- Kris Dunn OVER 4.5 PTS (62%, proj 6.3, actual 0): no stable stat pointed the other way
- Bones Hyland UNDER 22.5 PRA (62%, proj 19.9, actual 25): minutes_trend, opp_pace
- Donovan Mitchell OVER 4.5 AST (62%, proj 5.6, actual 3): rest_days
- Giannis Antetokounmpo OVER 45.5 PRA (62%, proj 45.9, actual 32): no stable stat pointed the other way
- VJ Edgecombe OVER 4.0 AST (62%, proj 4.7, actual 3): rest_days
- Jaylon Tyson OVER 3.5 REB (62%, proj 4.0, actual 3): no stable stat pointed the other way
- Giannis Antetokounmpo OVER 28.0 PTS (62%, proj 28.9, actual 21): no stable stat pointed the other way
- John Collins UNDER 13.5 PTS (62%, proj 13.1, actual 18): no stable stat pointed the other way
- Toumani Camara UNDER 2.5 3PM (62%, proj 2.7, actual 4): team_pace
- Aaron Nesmith UNDER 4.0 REB (62%, proj 4.0, actual 6): minutes_trend, volatility
- Tyrese Maxey OVER 5.0 AST (62%, proj 5.7, actual 4): rest_days
- Zion Williamson UNDER 3.5 AST (62%, proj 3.2, actual 6): volatility
- Alex Caruso OVER 8.5 PTS (62%, proj 10.2, actual 5): no stable stat pointed the other way
- Keyonte George UNDER 2.5 3PM (61%, proj 2.6, actual 4): team_pace
- Ryan Rollins OVER 4.0 REB (61%, proj 4.6, actual 1): no stable stat pointed the other way
- Anthony Davis OVER 38.5 PRA (61%, proj 39.5, actual 36): no stable stat pointed the other way
- Sidy Cissoko OVER 3.5 REB (61%, proj 3.7, actual 2): no stable stat pointed the other way
- Obi Toppin OVER 15.5 PRA (61%, proj 17.1, actual 14): no stable stat pointed the other way
- Rui Hachimura UNDER 5.0 REB (61%, proj 5.2, actual 11): volatility
- Kentavious Caldwell-Pope OVER 9.5 PRA (61%, proj 10.9, actual 5): no stable stat pointed the other way
- Aaron Gordon OVER 5.0 REB (61%, proj 5.2, actual 3): no stable stat pointed the other way
- Coby White UNDER 2.5 3PM (61%, proj 2.8, actual 4): team_pace
- Peyton Watson OVER 18.5 PRA (61%, proj 20.6, actual 7): no stable stat pointed the other way
- Ayo Dosunmu UNDER 26.5 PRA (61%, proj 25.4, actual 28): opp_pace
- Rudy Gobert UNDER 10.5 PTS (61%, proj 9.3, actual 11): no stable stat pointed the other way
- Ronald Holland II UNDER 5.5 PTS (61%, proj 6.2, actual 8): no stable stat pointed the other way
- Kyrie Irving UNDER 5.0 AST (61%, proj 4.9, actual 6): volatility
- Gui Santos UNDER 8.5 PTS (61%, proj 9.7, actual 16): no stable stat pointed the other way
- Jalen Green OVER 13.5 PTS (61%, proj 15.5, actual 12): no stable stat pointed the other way
- Franz Wagner OVER 6.5 REB (61%, proj 6.8, actual 5): no stable stat pointed the other way
- Kevin Durant UNDER 20.5 PTS (61%, proj 20.5, actual 33): no stable stat pointed the other way
- Jakob Poeltl OVER 10.5 PTS (60%, proj 11.8, actual 10): no stable stat pointed the other way
- Ja Morant OVER 6.5 AST (60%, proj 6.7, actual 0): rest_days
- Brandon Miller UNDER 4.0 REB (60%, proj 4.1, actual 5): volatility
- Tristan da Silva OVER 2.5 3PM (60%, proj 3.1, actual 1): no stable stat pointed the other way
- Kevin Durant UNDER 3.5 AST (60%, proj 3.7, actual 8): volatility
- Jake LaRavia UNDER 3.5 REB (60%, proj 4.4, actual 4): volatility
- Giannis Antetokounmpo OVER 12.0 REB (60%, proj 11.9, actual 4): no stable stat pointed the other way
- Ja Morant OVER 28.5 PRA (60%, proj 29.6, actual 15): no stable stat pointed the other way
- Jake LaRavia OVER 13.5 PRA (60%, proj 13.4, actual 9): no stable stat pointed the other way
- Oso Ighodaro OVER 12.5 PRA (60%, proj 14.1, actual 9): no stable stat pointed the other way
- Josh Giddey OVER 8.5 AST (60%, proj 9.1, actual 4): rest_days
- Sam Merrill OVER 12.5 PRA (60%, proj 14.7, actual 6): no stable stat pointed the other way
- Isaiah Hartenstein UNDER 8.5 PTS (60%, proj 8.4, actual 10): no stable stat pointed the other way
- Peyton Watson OVER 11.5 PTS (60%, proj 13.5, actual 2): no stable stat pointed the other way
- Darryn Peterson OVER 24.5 PRA (60%, proj 25.4, actual 16): no stable stat pointed the other way
- Daniel Gafford UNDER 9.5 PTS (59%, proj 10.4, actual 22): no stable stat pointed the other way
- Miles Bridges OVER 22.5 PRA (59%, proj 24.1, actual 16): no stable stat pointed the other way
- Fred VanVleet UNDER 2.5 REB (59%, proj 2.3, actual 3): volatility
- Ace Bailey OVER 20.5 PRA (59%, proj 22.8, actual 17): no stable stat pointed the other way
- P.J. Washington OVER 20.5 PRA (59%, proj 22.7, actual 20): no stable stat pointed the other way
- Giannis Antetokounmpo UNDER 5.0 AST (59%, proj 5.1, actual 7): volatility
- Darryn Peterson OVER 15.5 PTS (59%, proj 17.0, actual 6): no stable stat pointed the other way
- Collin Murray-Boyles UNDER 16.5 PRA (59%, proj 14.5, actual 21): opp_pace
- Jaylon Tyson UNDER 7.5 PTS (59%, proj 8.7, actual 10): no stable stat pointed the other way
- Pelle Larsson OVER 10.5 PTS (59%, proj 11.1, actual 10): no stable stat pointed the other way
- Davion Mitchell OVER 8.5 AST (58%, proj 8.5, actual 5): rest_days
- Jeremiah Fears OVER 4.0 REB (58%, proj 4.6, actual 2): no stable stat pointed the other way
- Tristan da Silva OVER 17.5 PRA (58%, proj 19.3, actual 6): no stable stat pointed the other way
- Bam Adebayo UNDER 3.5 AST (58%, proj 3.6, actual 6): volatility
- Bilal Coulibaly OVER 6.5 PTS (58%, proj 7.8, actual 5): no stable stat pointed the other way
- Sam Merrill OVER 1.5 3PM (58%, proj 2.2, actual 0): no stable stat pointed the other way
- Isaiah Joe UNDER 23.5 PRA (58%, proj 21.3, actual 25): minutes_trend, opp_pace
- Alex Sarr OVER 14.5 PRA (58%, proj 18.2, actual 13): no stable stat pointed the other way
- Grant Williams OVER 11.5 PRA (58%, proj 11.4, actual 11): no stable stat pointed the other way
- VJ Edgecombe OVER 12.5 PTS (58%, proj 14.3, actual 7): no stable stat pointed the other way
- Jonathan Kuminga OVER 24.5 PRA (58%, proj 24.6, actual 15): no stable stat pointed the other way
- Aaron Nesmith UNDER 18.5 PRA (58%, proj 18.2, actual 20): opp_pace
- Kyle Kuzma OVER 4.0 REB (58%, proj 4.4, actual 2): minutes_trend
- LeBron James OVER 6.0 AST (57%, proj 6.8, actual 4): rest_days
- Bam Adebayo UNDER 32.5 PRA (57%, proj 32.3, actual 37): opp_pace
- Anfernee Simons OVER 7.5 PTS (57%, proj 9.9, actual 6): no stable stat pointed the other way
- Ajay Mitchell OVER 3.5 REB (57%, proj 3.8, actual 3): no stable stat pointed the other way
- VJ Edgecombe OVER 23.5 PRA (57%, proj 24.6, actual 13): no stable stat pointed the other way
- Collin Murray-Boyles UNDER 9.5 PTS (57%, proj 8.4, actual 15): no stable stat pointed the other way
- Egor Demin OVER 13.5 PRA (57%, proj 15.3, actual 7): no stable stat pointed the other way
- Oso Ighodaro OVER 5.5 PTS (57%, proj 6.2, actual 3): no stable stat pointed the other way
- Tyler Herro UNDER 4.5 AST (57%, proj 4.6, actual 7): volatility
- Derik Queen OVER 5.5 REB (57%, proj 6.8, actual 5): minutes_trend
- Christian Braun OVER 11.5 PTS (57%, proj 12.8, actual 10): no stable stat pointed the other way
- Mikal Bridges OVER 2.5 AST (57%, proj 3.1, actual 2): rest_days
- Jarrett Allen OVER 23.5 PRA (57%, proj 24.8, actual 12): no stable stat pointed the other way
- Darius Acuff Jr. UNDER 6.5 AST (56%, proj 6.8, actual 7): volatility
- Kyle Kuzma OVER 11.5 PTS (56%, proj 12.1, actual 10): no stable stat pointed the other way
- Herbert Jones OVER 5.5 PTS (56%, proj 6.5, actual 3): no stable stat pointed the other way
- Christian Braun OVER 4.5 REB (56%, proj 4.6, actual 4): no stable stat pointed the other way
- Jakob Poeltl OVER 21.5 PRA (56%, proj 22.9, actual 19): no stable stat pointed the other way
- Mikel Brown Jr. UNDER 15.5 PTS (56%, proj 13.9, actual 29): no stable stat pointed the other way
- Andrew Nembhard OVER 22.5 PRA (56%, proj 23.0, actual 11): no stable stat pointed the other way
- Jaden McDaniels OVER 1.5 3PM (56%, proj 1.7, actual 0): no stable stat pointed the other way
- Ja'Kobe Walter OVER 9.5 PTS (56%, proj 10.9, actual 5): no stable stat pointed the other way
- Julius Randle OVER 1.5 3PM (56%, proj 1.6, actual 1): no stable stat pointed the other way
- Shai Gilgeous-Alexander OVER 5.5 AST (56%, proj 6.0, actual 2): rest_days
- Julius Randle UNDER 34.5 PRA (56%, proj 32.8, actual 42): opp_pace
- Desmond Bane OVER 26.5 PRA (56%, proj 26.8, actual 23): no stable stat pointed the other way
- Jalen Brunson OVER 2.5 3PM (56%, proj 2.7, actual 1): no stable stat pointed the other way
- Miles Bridges OVER 2.5 AST (56%, proj 3.1, actual 2): rest_days
- Klay Thompson UNDER 3.5 3PM (56%, proj 3.3, actual 4): team_pace
- James Harden OVER 6.5 AST (56%, proj 7.2, actual 4): rest_days
- Brandon Ingram UNDER 1.5 3PM (56%, proj 1.4, actual 2): team_pace
- AJ Dybantsa OVER 18.5 PTS (56%, proj 18.1, actual 16): no stable stat pointed the other way
- Cameron Johnson UNDER 11.5 PTS (56%, proj 11.6, actual 13): no stable stat pointed the other way
- Max Strus OVER 2.5 AST (56%, proj 2.9, actual 1): rest_days
- Jaxson Hayes UNDER 8.5 PTS (56%, proj 9.3, actual 19): no stable stat pointed the other way
- Jamal Murray OVER 4.0 REB (56%, proj 4.1, actual 2): no stable stat pointed the other way
- Yves Missi UNDER 4.5 PTS (56%, proj 4.5, actual 7): no stable stat pointed the other way
- Brandin Podziemski UNDER 5.0 REB (56%, proj 5.0, actual 7): volatility
- Darius Acuff Jr. UNDER 24.5 PTS (56%, proj 24.8, actual 29): no stable stat pointed the other way
- Herbert Jones OVER 10.5 PRA (55%, proj 11.2, actual 7): no stable stat pointed the other way
- Aaron Gordon OVER 11.0 PTS (55%, proj 12.2, actual 2): no stable stat pointed the other way
- Jalen Brunson OVER 6.0 AST (55%, proj 6.3, actual 5): rest_days
- Jusuf Nurkic UNDER 7.5 PTS (55%, proj 7.2, actual 8): no stable stat pointed the other way
- Bilal Coulibaly OVER 11.5 PRA (55%, proj 12.9, actual 8): no stable stat pointed the other way
- Bilal Coulibaly OVER 3.5 REB (55%, proj 4.0, actual 2): no stable stat pointed the other way
- Miles Bridges OVER 6.5 REB (55%, proj 6.8, actual 3): no stable stat pointed the other way

## 2026-12-11

Graded picks at 55%+: 21-16 that day. Tested against 22,905 past projections (7,527 live, the rest replayed) and 2,244 graded PrizePicks picks.

**Candidates that pass every check** (same direction early, mid and late season; lower error on held-out games; our side lost more than it won when the stat disagreed with it):
- None today.

**Stable stats that would have flagged that day's misses** (count of misses flagged):
- rest_days on AST: 2 miss(es) (does not pass every check yet)
- volatility on REB: 1 miss(es) (does not pass every check yet)
- volatility on AST: 1 miss(es) (does not pass every check yet)

**Each miss:**
- Dylan Harper UNDER 4.0 AST (74%, proj 3.4, actual 7): volatility
- Sam Hauser OVER 1.5 3PM (73%, proj 1.9, actual 0): no stable stat pointed the other way
- Payton Pritchard OVER 4.0 AST (72%, proj 4.6, actual 2): rest_days
- Julian Champagnie OVER 16.0 PRA (66%, proj 19.2, actual 13): no stable stat pointed the other way
- Devin Vassell UNDER 4.0 REB (64%, proj 3.9, actual 6): volatility
- Payton Pritchard OVER 20.5 PRA (62%, proj 22.5, actual 10): no stable stat pointed the other way
- Neemias Queta OVER 18.5 PRA (60%, proj 21.1, actual 15): no stable stat pointed the other way
- Sam Hauser OVER 5.5 PTS (59%, proj 6.8, actual 2): no stable stat pointed the other way
- Derrick White OVER 4.5 AST (59%, proj 5.0, actual 2): rest_days
- Victor Wembanyama OVER 45.5 PRA (59%, proj 49.6, actual 45): no stable stat pointed the other way
- Mitchell Robinson UNDER 5.5 PTS (58%, proj 5.3, actual 6): no stable stat pointed the other way
- Julian Champagnie OVER 9.5 PTS (58%, proj 11.8, actual 5): no stable stat pointed the other way
- Jayson Tatum OVER 39.5 PRA (58%, proj 40.5, actual 39): no stable stat pointed the other way
- Payton Pritchard OVER 13.5 PTS (56%, proj 14.7, actual 7): no stable stat pointed the other way
- Jayson Tatum OVER 2.5 3PM (56%, proj 2.9, actual 0): no stable stat pointed the other way
- Neemias Queta OVER 10.0 PTS (55%, proj 11.4, actual 7): no stable stat pointed the other way

