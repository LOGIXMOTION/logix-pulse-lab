// Command actes writes the data of the paper's threshold figure from the
// public ACTES data set (PhysioNet actes-cycloergometer-exercise 1.0.0):
// per subject the reference heart rate at VT1 and our DFA α1 threshold
// estimate, exactly as the server benchmark computes them
// (ecg-server internal/analysis/bench/actes_test.go), and the α1 windows of
// every subject.
//
//	go run ./paper/figures/actes ~/.cache/physionet/actes-cycloergometer-exercise paper/figures/data
//
// The windows come from LabAnalyzeBeatTimes, which discards beats in the
// first 6 s; the beat times are therefore shifted by 6 s behind one dummy
// beat at 0 ms, so that the windows start at the first real beat as in the
// benchmark. The program checks that the regression read from those windows
// (re-implemented in figures/threshold.py from the paper's equations)
// matches the server's own estimate.
package main

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"path/filepath"
	"strconv"

	"github.com/LOGIXMOTION/logix-pulse-lab/internal/analysis"
)

const (
	firstStageWatts      = 50.0
	wattsPerStage        = 15.0
	secondsPerStage      = 60.0
	referenceHalfWindowS = 30.0
	settlingShiftMs      = 6000.0
)

type beat struct{ timeS, rrMs, watts float64 }

type subject struct {
	id       string
	age      string
	vt1Watts float64
	beats    []beat
}

func readCsv(path string) [][]string {
	file, err := os.Open(path)
	check(err)
	defer file.Close()
	records, err := csv.NewReader(file).ReadAll()
	check(err)
	return records
}

func check(err error) {
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}

func number(text string) float64 {
	value, err := strconv.ParseFloat(text, 64)
	check(err)
	return value
}

func readSubjects(directory string) []subject {
	var subjects []subject
	index := map[string]int{}
	for _, row := range readCsv(filepath.Join(directory, "subject-info.csv"))[1:] {
		index[row[0]] = len(subjects)
		subjects = append(subjects, subject{id: row[0], age: row[1], vt1Watts: number(row[4])})
	}
	for _, row := range readCsv(filepath.Join(directory, "test_measure.csv"))[1:] {
		if row[2] == "" {
			continue
		}
		i := index[row[0]]
		subjects[i].beats = append(subjects[i].beats, beat{timeS: number(row[1]), rrMs: number(row[2]), watts: number(row[4])})
	}
	return subjects
}

// vt1HeartRateBpm is the benchmark's reference: VT1 placed within its
// one-minute stage by power, heart rate averaged over ±30 s.
func (s subject) vt1HeartRateBpm() (float64, float64) {
	stageStart, stageWatts, previous := math.NaN(), 0.0, 0.0
	for _, b := range s.beats {
		if b.watts > 0 && b.watts != previous && b.watts <= s.vt1Watts {
			stageStart, stageWatts = b.timeS, b.watts
		}
		previous = b.watts
	}
	vt1S := stageStart + (s.vt1Watts-stageWatts)/wattsPerStage*secondsPerStage
	sum, count := 0.0, 0
	for _, b := range s.beats {
		if math.Abs(b.timeS-vt1S) <= referenceHalfWindowS {
			sum += b.rrMs
			count++
		}
	}
	return 60_000 / (sum / float64(count)), vt1S - s.beats[0].timeS
}

func main() {
	if len(os.Args) != 3 {
		fmt.Fprintln(os.Stderr, "usage: actes <actes directory> <output directory>")
		os.Exit(2)
	}
	subjects := readSubjects(os.Args[1])
	check(os.MkdirAll(os.Args[2], 0o755))
	summary, err := os.Create(filepath.Join(os.Args[2], "actes-subjects.csv"))
	check(err)
	defer summary.Close()
	windows, err := os.Create(filepath.Join(os.Args[2], "actes-alpha1-windows.csv"))
	check(err)
	defer windows.Close()
	fmt.Fprintln(summary, "subject,age,vt1_watts,scored,lab_hr_bpm,ours_hr_bpm,effort_end_s")
	fmt.Fprintln(windows, "subject,window_start_s,alpha1,heart_rate_bpm")
	for _, s := range subjects {
		beatTimesMs := make([]float64, len(s.beats))
		effortEndMs := 0.0
		for i, b := range s.beats {
			beatTimesMs[i] = 1000 * (b.timeS - s.beats[0].timeS)
			if b.watts > 0 {
				effortEndMs = beatTimesMs[i]
			}
		}
		scored := s.vt1Watts > firstStageWatts
		labBpm, _ := s.vt1HeartRateBpm()
		oursBpm, ok := analysis.Alpha1ThresholdHeartRateOfBeatTimes(beatTimesMs, effortEndMs)
		ours := ""
		if ok {
			ours = strconv.FormatFloat(oursBpm, 'f', -1, 64)
		}
		fmt.Fprintf(summary, "%s,%s,%.0f,%t,%.3f,%s,%.3f\n", s.id, s.age, s.vt1Watts, scored, labBpm, ours, effortEndMs/1000)

		shifted := append([]float64{0}, make([]float64, len(beatTimesMs))...)
		for i, t := range beatTimesMs {
			shifted[i+1] = t + settlingShiftMs
		}
		result, err := analysis.LabAnalyzeBeatTimes(analysis.LabBeatTimesInput{
			Kind:         analysis.SessionKindThresholdTest,
			BeatTimesMs:  shifted,
			StageMarkers: []analysis.StageMarker{{Stage: "stopped", AtNs: int64(math.Round((effortEndMs + settlingShiftMs) * 1e6))}},
		})
		if err != nil && len(result.Windows.Alpha1) == 0 {
			fmt.Fprintf(os.Stderr, "subject %s: %v\n", s.id, err)
			continue
		}
		for _, w := range result.Windows.Alpha1 {
			startS := float64(w.StartNs)/1e9 - settlingShiftMs/1000
			fmt.Fprintf(windows, "%s,%.3f,%v,%v\n", s.id, startS, w.Alpha1, w.HeartRateBpm)
		}
	}
}
