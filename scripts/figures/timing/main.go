// Command timing repeats the strap timing check with the current beat
// detector: on the owner's own H10 test recordings that carry the strap's
// RR file, our sub-sample beat intervals against the strap's own 0x2A37 RR
// values (stored by the app in whole milliseconds).
//
//	go run ./paper/figures/timing [paper/figures/data/strap-timing.csv]
//
// Beats, labels and the corrected RR series come from
// analysis.LabBeatTimeline, which runs beat detection and beat correction
// exactly as Analyze does (settling included). Each strap value stamped at t
// is matched as the server's RR cross-check matches it
// (h10RrDisagreementFraction in beat_correction.go): among the corrected
// intervals ending in [t − 4000, t + 500] ms, the one that minimises the
// summed |difference| over it and two neighbours on each side. Only matches
// whose corrected interval is a raw interval between two consecutive
// detected beats that are both normal (no gap between them) are compared:
// no interpolated, inserted or merged interval enters. The program prints,
// per recording, the strap values, the matched ones, the compared ones and
// the median and 95th percentile of |ours − strap|, and writes every
// compared pair to the CSV.
package main

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"path/filepath"
	"sort"
	"strconv"

	"github.com/LOGIXMOTION/logix-pulse-lab/internal/analysis"
)

const (
	searchBeforeMs   = 4000.0
	searchAfterMs    = 500.0
	patternHalfWidth = 2
	nominalRateHz    = 130
)

type recording struct {
	name string
	dir  string
	kind analysis.SessionKind
}

var recordings = []recording{
	{"h10_0031_morning_check_185s", "internal/analysis/testdata/h10_0031_morning_check_185s", analysis.SessionKindMorningCheck},
	{"h10_0128_rest_156s", "internal/analysis/testdata/h10_0128_rest_156s", analysis.SessionKindRest},
	{"h10_1134_rest_167s", "internal/analysis/testdata/h10_1134_rest_167s", analysis.SessionKindRest},
	{"h10_2142_rest_138s", "internal/analysis/testdata/h10_2142_rest_138s", analysis.SessionKindRest},
	{"h10_2201_rest_163s", "internal/analysis/testdata/h10_2201_rest_163s", analysis.SessionKindRest},
	{"h10_1752_cycling_303s", "internal/analysis/testdata/h10_1752_cycling_303s", analysis.SessionKindWorkout},
	{"h10_1758_cycling_301s", "internal/analysis/testdata/h10_1758_cycling_301s", analysis.SessionKindWorkout},
	{"paced_breathing_r1", "internal/usecase/testdata/paced_breathing_r1", analysis.SessionKindRest},
}

func readCsv(path string) [][]string {
	file, err := os.Open(path)
	check(err)
	defer file.Close()
	records, err := csv.NewReader(file).ReadAll()
	check(err)
	return records[1:]
}

func check(err error) {
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}

func parseInt(text string) int64 {
	value, err := strconv.ParseInt(text, 10, 64)
	check(err)
	return value
}

type strapValue struct{ timeMs, rrMs float64 }

type pair struct {
	recording       string
	strapTimeMs     float64
	strapMs, oursMs float64
}

func quantile(sorted []float64, q float64) float64 {
	// linear interpolation between order statistics, as statistics.go does
	position := q * float64(len(sorted)-1)
	lower := int(math.Floor(position))
	upper := int(math.Ceil(position))
	return sorted[lower] + (position-float64(lower))*(sorted[upper]-sorted[lower])
}

func main() {
	out := ""
	if len(os.Args) > 1 {
		out = os.Args[1]
	}
	fmt.Printf("beat_detection %s, beat_correction %s\n", analysis.ModuleVersions()["beat_detection"], analysis.ModuleVersions()["beat_correction"])
	fmt.Println("recording | kind | strap RR values | matched | compared (both beats normal, consecutive) | median |d| ms | 95th pct |d| ms | max |d| ms | mean d ms")
	var all []pair
	var allAbs []float64
	for _, rec := range recordings {
		input := analysis.SessionInput{Kind: rec.kind, NominalSampleRateHz: nominalRateHz}
		for _, row := range readCsv(filepath.Join(rec.dir, "ecg.csv")) {
			input.EcgTimestampsNs = append(input.EcgTimestampsNs, parseInt(row[0]))
			input.EcgMicrovolts = append(input.EcgMicrovolts, int32(parseInt(row[1])))
		}
		startNs := input.EcgTimestampsNs[0]
		var strap []strapValue
		for _, row := range readCsv(filepath.Join(rec.dir, "rr.csv")) {
			if rr := parseInt(row[1]); rr > 0 {
				strap = append(strap, strapValue{timeMs: float64(parseInt(row[0])-startNs) / 1e6, rrMs: float64(rr)})
			}
		}
		beats, intervals, err := analysis.LabBeatTimeline(input)
		check(err)

		// Raw intervals between two consecutive detected beats, both normal,
		// the later not after a gap, keyed by their end time.
		raw := map[float64]float64{}
		for index := 1; index < len(beats); index++ {
			previous, beat := beats[index-1], beats[index]
			if previous.Label == analysis.BeatNormal && beat.Label == analysis.BeatNormal && !beat.FollowsRecordingGap {
				raw[beat.TimeMs] = beat.TimeMs - previous.TimeMs
			}
		}

		analysedFromMs := intervals[0].EndMs - intervals[0].DurationMs
		cost := func(strapIndex, intervalIndex int) float64 {
			sum := 0.0
			for offset := -patternHalfWidth; offset <= patternHalfWidth; offset++ {
				s, c := strapIndex+offset, intervalIndex+offset
				if s >= 0 && s < len(strap) && c >= 0 && c < len(intervals) {
					sum += math.Abs(strap[s].rrMs - intervals[c].DurationMs)
				}
			}
			return sum
		}
		matched := 0
		var abs []float64
		sumD := 0.0
		for strapIndex, value := range strap {
			if value.timeMs-searchBeforeMs < analysedFromMs {
				continue
			}
			first := sort.Search(len(intervals), func(i int) bool { return intervals[i].EndMs >= value.timeMs-searchBeforeMs })
			best, bestCost := -1, math.Inf(1)
			for i := first; i < len(intervals) && intervals[i].EndMs <= value.timeMs+searchAfterMs; i++ {
				if c := cost(strapIndex, i); c < bestCost {
					best, bestCost = i, c
				}
			}
			if best < 0 {
				continue
			}
			matched++
			ours, ok := raw[intervals[best].EndMs]
			if !ok || !intervals[best].Accepted || math.Abs(ours-intervals[best].DurationMs) > 1e-9 {
				continue
			}
			d := ours - value.rrMs
			abs = append(abs, math.Abs(d))
			sumD += d
			all = append(all, pair{rec.name, value.timeMs, value.rrMs, ours})
		}
		sort.Float64s(abs)
		allAbs = append(allAbs, abs...)
		if len(abs) == 0 {
			fmt.Printf("%s | %s | %d | %d | 0 | - | - | - | -\n", rec.name, rec.kind, len(strap), matched)
			continue
		}
		fmt.Printf("%s | %s | %d | %d | %d | %.2f | %.2f | %.2f | %+.2f\n", rec.name, rec.kind, len(strap), matched, len(abs),
			quantile(abs, 0.5), quantile(abs, 0.95), abs[len(abs)-1], sumD/float64(len(abs)))
	}
	sort.Float64s(allAbs)
	fmt.Printf("all | | | | %d | %.2f | %.2f | %.2f |\n", len(allAbs), quantile(allAbs, 0.5), quantile(allAbs, 0.95), allAbs[len(allAbs)-1])
	if out != "" {
		file, err := os.Create(out)
		check(err)
		defer file.Close()
		writer := csv.NewWriter(file)
		check(writer.Write([]string{"recording", "strap_time_s", "strap_rr_ms", "ours_rr_ms", "difference_ms"}))
		for _, p := range all {
			check(writer.Write([]string{p.recording, strconv.FormatFloat(p.strapTimeMs/1000, 'f', 3, 64),
				strconv.FormatFloat(p.strapMs, 'f', 0, 64), strconv.FormatFloat(p.oursMs, 'f', 3, 64),
				strconv.FormatFloat(p.oursMs-p.strapMs, 'f', 3, 64)}))
		}
		writer.Flush()
		check(writer.Error())
	}
}
