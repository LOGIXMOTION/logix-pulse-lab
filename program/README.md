# Logix Pulse Lab (the program)

Logix Pulse Lab (working name) runs the Logix Pulse analysis on your own
recordings: Polar H10 recordings in the Logix Pulse app's format and
recordings of other ECG and beat-interval recorders, compared with your
reference values and gas-analyser files. Version 0.2.0-rc3 runs the analysis
code of server commit 6658d31 (0.15.0-6658d31), the analysis the Logix Pulse
app runs on the phone. It serves its screen to a browser on the same computer
and contacts no other address. Every result lists where its run departs from
the server's path for an app recording (the paper's Code availability
statement lists these departures).

Version 2 of the paper describes server version 0.13.0 and names the
program's 0.2.0-rc1, which still showed the QT and QTc where server 0.13.0
withholds them; from 0.2.0-rc2 the program applies that rule too: no QT and
no QTc for a recording whose single beats disagree. Otherwise its analysis
has the rules and module versions of server 0.13.0; it works through long
recordings with far less memory, and it refuses a recording whose beats span
more than 7 days.

**Downloads** are on this repository's
[Releases page](https://github.com/LOGIXMOTION/logix-pulse-lab/releases): one
zip each for Windows, macOS and Linux, on x86-64 and ARM64. Each zip holds the
program and a `README.txt` that explains how to start it. The program's
source code is not public at present.

- `PROGRAM-LICENSE.txt`: the terms of use (free to use; research use only;
  not a medical device; no warranty).
- `THIRD-PARTY-NOTICES.txt`: the licences of the open-source components
  built into the program.

Research use only. Logix Pulse Lab is not a medical device.

Contact: Aneesh Prasobhan, LOGIXMOTION, aneesh@logixmotion.com.
