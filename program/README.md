# Logix Pulse Lab (the program)

Logix Pulse Lab (working name) runs the analysis code of server version 0.12.0,
the analysis version 1 of the paper describes, on your own recordings: Polar H10 recordings
in the Logix Pulse app's format and recordings of other ECG and beat-interval
recorders. It serves its screen to a browser on the same computer and
contacts no other address. Every result lists where its run departs from the
server's path for an app recording (the paper's Code availability statement
lists these departures). Version 2 of the paper describes server version
0.13.0, which differs in one rule: it shows no QT and no QTc for a recording
whose single beats disagree, where this program (0.2.0-rc1) still shows the
QT, marked less certain.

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
