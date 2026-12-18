# Wi-Fi Window FAQ

## 1. What can I learn from one snapshot?

Imagine your video calls keep freezing at the kitchen table. Take a reading there, then try again beside the router. Look for your network name and compare its signal percentage in both places. A big drop gives you a reason to investigate coverage. If the figures barely change, try a call closer to the router before buying anything. Each row also includes a channel when the computer reports one. You can use that detail to tell two readings apart when a single network name appears more than once. Keep the laptop facing the same direction throughout. Repeat the walk tomorrow.

## 2. How do I try it without installing anything extra?

Open a terminal in the folder containing wifi_window.py and run python wifi_window.py --demo. On Windows, try py in place of python if the first command fails. You should see four rows, including two named Studio. Those names come from a short example inside the script. You can disconnect from the internet, switch off Wi-Fi, or even use a desktop without a wireless card. The example will still work. Once the table looks right, remove --demo to ask your operating system for its network list. That second step needs a supported computer with wireless hardware. Use the same terminal for both.

## 3. Why does Studio appear twice?

Think of a house with one wireless unit downstairs and another upstairs. Both can advertise the same name so family members only have to remember one network. A single router with multiple radios can produce a similar result. In the example, Studio appears on channels 36 and 11. Combining those rows would hide a useful detail about coverage. Wi-Fi Window keeps both readings and puts the stronger one first. You cannot tell how many physical boxes are in the house by counting rows. You also cannot tell which radio your laptop currently uses from this table alone. Check Windows Settings.

## 4. Does 86 percent mean I get 86 percent of my internet speed?

No. The percentage describes the signal quality reported by your computer. A laptop beside the router might show a lovely high number while a large download elsewhere in the house leaves your video call struggling. Try an ordinary speed test on your own connection if download performance is the question. For a coverage check, keep the computer and test conditions consistent, then compare several readings. A change from 86 to 45 that happens every time you enter a room deserves more attention than a brief dip from 86 to 83 while sitting still. Write down the room beside each reading.

## 5. Why is my network missing on Linux?

Start by opening the Wi-Fi menu on your desktop. If your network appears there, wait a moment and run the script again. The Linux command asks NetworkManager for its existing list and explicitly skips requesting a fresh scan. A recently enabled hotspot might take a while to appear. Check your spelling too, especially if you supplied --ssid. Running without a filter helps separate a missing name from a typing mistake. If the desktop menu is empty as well, check whether airplane mode is enabled and whether NetworkManager manages your wireless adapter. A phone hotspot makes a convenient second test network.

## 6. What should I do about a missing nmcli command?

Type nmcli --version in the same terminal you used for Python. If the shell cannot find it, check whether your distribution uses NetworkManager. Some lightweight installations use a different network manager, and installing a second one can complicate a working setup. Consult your distribution’s package documentation before changing anything. On a managed laptop, ask the administrator whether NetworkManager is available. Installing requirements.txt again will have no effect here because pip handles Python packages. You can still run the demo and the automated tests while deciding whether live mode suits your machine. Check the command from your usual user account first.

## 7. Why does Windows mention location access?

Nearby network names can reveal something about where a computer is being used. Windows may therefore limit which applications can see wireless details. Run netsh wlan show networks mode=bssid in the same terminal to check whether Windows itself reports a permissions issue. Review the location settings on a computer you own and decide whether the access makes sense for you. Leave workplace policies to your administrator. The script cannot grant itself access. If you only want to learn how the table works, run the demo instead. It skips the Windows command entirely. No location information is needed for that example.

## 8. Will it work on a Windows computer set to another language?

The Windows parser looks for English labels such as Signal and Channel. A translated label can make a perfectly good reading impossible to interpret. Try the native command listed in the README and compare the labels with the sample in test_wifi_window.py. If you want to contribute support for another language, replace real network names and hardware addresses with invented examples before sharing anything. Keep the spacing, punctuation and translated field names intact. Those details help reproduce parsing problems. Changing the display language of your entire computer just for this utility would be excessive. Start with a sample containing two radios.

## 9. What does the hidden label mean?

It means the operating system supplied an empty name for that row. The table substitutes a visible label because a blank space at the end of a line is easy to miss. JSON keeps the original empty string, which makes it possible to distinguish a blank name from a network literally called <hidden>. There is no attempt to discover the missing text. If you run your own router and expected its name to appear, check its broadcast settings and compare the result with the network menu on another device you own. Check the spelling there before trying the filter again.

## 10. Can I save a reading for later?

Yes. Create a folder called snapshots inside the project directory, then redirect the JSON output to a file there. For example, run python wifi_window.py --json > snapshots/desk.json in a Bash terminal. Pick a different filename for the next reading because the shell can overwrite an existing file before Python starts. Open the saved file and check that it contains a complete array. The repository ignores the snapshots folder by default. That helps prevent accidental commits, although anyone with access to the computer may still be able to read those files. Delete old readings when you no longer need the comparison.

## 11. How do I show only my home network?

Put the exact name after --ssid and surround it with quotes if it contains spaces. Try python wifi_window.py --demo --ssid "Studio" first. You should get two lines because both example radios share that name. Now try "studio" with a lowercase letter. That gives you an empty result because the comparison respects capitalization. The filter runs inside Python after the system command finishes. It does not send your search term to a shell or ask the wireless adapter to search for that particular name. Quoting rules still depend on your terminal. Names containing dollar signs deserve particular care in double quotes.

## 12. What does a question mark in the channel column mean?

Sometimes the computer returns a signal reading without a usable channel number. The table prints a question mark for that row and JSON uses null. This lets you keep the useful part of the reading without treating a missing value as a real channel. If you are calculating averages or drawing a chart, handle that case before converting the field to an integer. You can reproduce it by running the Windows parser test. The second example radio deliberately lacks a channel so the test can catch accidental reuse of the previous value. Both radios belong to the same fictional network.

## 13. Can this help me choose a better spot for my router?

Pick two realistic locations with power and a suitable cable connection. Before moving anything, write down readings from the places where you actually use Wi-Fi. Include the awkward corner where calls drop, even if the rest of the room works well. Move the router, give it time to settle, then repeat the same route with the same laptop. Compare the weakest rooms first. A small improvement beside the router matters less if the bedroom loses coverage completely. Finish with a real call or file transfer in the room that caused trouble. Write down any tradeoffs before choosing the final position.

## 14. Why do my phone and laptop disagree?

The two devices have different antennas, cases, drivers and ways of turning radio measurements into bars or percentages. Even the way you hold a phone can affect what it receives. Check that both devices are looking at the same network and, where possible, the same channel. Then compare how each device behaves when you move from the desk to the hallway. If both lose signal near the same doorway, that pattern is useful even when the numbers disagree. For a repeatable comparison, use one device for the whole walk. A laptop on a tray makes that surprisingly easy to repeat.

## 15. Can I run the scanner on macOS?

You can run the demo, read the code and exercise the portable tests on a Mac with a suitable Python interpreter. Live mode currently supports Windows and Linux. On macOS the program returns an error explaining that limitation. A useful Mac contribution would start with a supported way to obtain nearby network information under the permissions available on your machine. Keep platform details inside a separate function and return the same three fields as the existing readers. Add a small fictional sample so contributors without a Mac can test the parser too. Include an example with a missing channel number.

## 16. Why does the demo work inside a virtual machine while live mode fails?

A guest operating system often sees a virtual Ethernet adapter even when the host laptop uses wireless networking. That gives the guest internet access without exposing the physical radio or the list of nearby networks. Open the guest’s network settings and see what type of adapter appears. If you only see Ethernet, run the script directly on the host when it supports live mode. The demo succeeds because it reads a few lines of text embedded in the program. It never checks whether a radio exists or a driver is installed. The same limitation often applies inside a development container.

## 17. Does running it change my connection?

The program asks the operating system for network information and prints the result. It contains no command to join a network, disconnect your laptop, change router settings or save a wireless profile. On Linux it explicitly requests the existing network list. Windows decides what information its own command returns. Your computer can still roam between access points independently while you work. If a call drops during a reading, check the connection history and try to reproduce the problem before blaming the script. The table alone cannot explain why a disconnect happened. Note the exact time to help compare those records.

## 18. Can I tell which channel is least crowded?

You can count the entries reported on each channel, but that count leaves out a crucial detail. One busy household transferring large files can use more airtime than several quiet networks combined. Channel width also affects how much spectrum a network occupies. Wi-Fi Window collects neither airtime nor width. Use the table to form a question, then check the diagnostics available on your own router. If you change a setting, record the original value and test the same activity in the same room afterward. Change one thing at a time. Keep a copy of your earlier readings for comparison afterward.

## 19. How do I read the JSON in Python?

Start with a file saved from the demo so you know exactly what to expect. Import json and pathlib, then assign rows = json.loads(pathlib.Path("desk.json").read_text(encoding="utf-8")) in a Python session opened beside that file. The result is a list of dictionaries. Each dictionary has ssid, signal and channel keys. Try printing rows[0]["signal"] to see the strongest example reading. In a real program, check that the list contains something before accessing its first element. An empty list is a valid response when your filter matches nothing or the system reports no networks. With the supplied example, the first signal value should be 86.

## 20. Why are some characters in a network name displayed strangely?

Network names pass through the wireless driver, the system utility and your terminal before you see them. Each step can affect how text appears. The Windows reader uses the OEM encoding, while the Linux reader expects UTF-8. Unreadable bytes may appear as replacement characters. The table also escapes control characters so a strange name cannot easily rearrange your terminal display. Compare the native command with the JSON output to narrow down where the difference appeared. A JSON escape such as \u00e9 represents a character that a JSON reader can restore. A replacement character usually means some information was already lost.

## 21. What should I include in a bug report?

Start with your operating system, Python version, terminal and the command that failed. Explain what you expected and what actually appeared. Mention whether the demo works because that separates many installation problems from live scanning problems. For a parsing issue, include the smallest example that reproduces it. Replace real names with invented ones and remove hardware addresses, account names and personal folder paths. Preserve any unusual punctuation that seems connected to the failure. A short text example is easier to copy into a test than a screenshot of an entire desktop. Include the terminal language when reporting Windows parsing errors.

## 22. What do the exit codes mean?

A successful run returns zero, including when a filter finds no matching rows. A problem reading the operating system’s network list returns one. An invalid option or a missing argument normally returns two through Python’s argument parser. In PowerShell, inspect $LASTEXITCODE immediately after the command. In Bash, use echo $? before running anything else. This distinction matters when saving results automatically. An empty JSON array means the program completed its work. An empty file might mean a command failed before producing output, so check the exit code before processing it. Send diagnostic messages to a separate log if you redirect.

## 23. Can I share a screenshot of the results?

Take a moment to read every visible name first. A network name can contain a family surname, an apartment number or a business name. A terminal prompt can reveal your computer name and personal folders too. For a tutorial, use the demo and crop the picture to the table. When reporting a real problem, recreate it with fictional names whenever possible. The application leaves hardware addresses out of its results, but the native Windows command can display them. Review that output separately before including any part of it in a public issue. Even a cropped image can include nearby names.

## 24. How can I check whether the program works on my laptop?

Run the demo and compare the four rows against the README. Next, run the unit tests from the project folder. Once those pass, open your normal Wi-Fi menu and make sure you can see your own network. Run the program without --demo and look for the same name. Try the exact name filter and check that unrelated entries disappear. Finally, compare the channel with the native command where available. Small differences in signal can occur between readings. A missing network or a persistent mismatch deserves a closer look at the raw output. Record your operating system and terminal language too.

## 25. What do the automated tests actually prove?

The tests feed invented readings through the parsers and compare the results with known values. They check details like escaped punctuation, duplicate names, missing channels and a Windows permissions message. Several tests start a separate Python process to exercise the command as a user would. On Linux, a temporary stand-in for nmcli checks the arguments and simulates success and failure. This catches mistakes that a parser test alone could miss. Passing the suite still leaves a practical question open. Can your operating system supply usable data from your particular wireless adapter? Only a live comparison can settle that last question.
