# Public data sets: where they appear here, their licences, the credit they require

Besides the author's own recordings, this repository holds numbers computed
from public data sets and, in a few places named below, short excerpts of them.
Those numbers and excerpts are **not** the author's data: they remain under the
licence of the data set they come from, which is stated here. The licence of
this repository's own data (`LICENSE-DATA`) does not replace it.

Licences as stated on each data set's page (checked 21 November 2026):

| Data set (version) | Licence | Where it appears in this repository | Excerpt of the data? |
|---|---|---|---|
| MIT-BIH Arrhythmia Database (1.0.0), [doi:10.13026/C2F305](https://doi.org/10.13026/C2F305) | [ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/) | `data/benchmarks/` (summary figures) | no |
| MIT-BIH Noise Stress Test Database (1.0.0), [doi:10.13026/C2HS3T](https://doi.org/10.13026/C2HS3T) | ODC-By 1.0 | `data/benchmarks/` | no |
| MIT-BIH Atrial Fibrillation Database (1.0.0), [doi:10.13026/C2MW2D](https://doi.org/10.13026/C2MW2D) | ODC-By 1.0 | `data/benchmarks/` | no |
| PhysioNet/Computing in Cardiology Challenge 2017 (1.0.0), [doi:10.13026/d3hm-sf11](https://doi.org/10.13026/d3hm-sf11) | ODC-By 1.0 | `data/benchmarks/` | no |
| QT Database (1.0.0), [doi:10.13026/C24K53](https://doi.org/10.13026/C24K53) | ODC-By 1.0 | `data/benchmarks/` | no |
| Lobachevsky University Electrocardiography Database, LUDB (1.0.1), [doi:10.13026/eegm-h675](https://doi.org/10.13026/eegm-h675) | ODC-By 1.0 | `data/benchmarks/`; **excerpts**: lead II of records 4 and 5, looped and played into the strap on the bench (`data/bench/h10_bench_ludb4_ii/original.csv`, `data/bench/h10_bench_ludb5_ii/original.csv`, the generator buffers `codes.npy` and the wave positions in `meta.json` of the runs `*-ecg-ludb4-ii` and `*-ecg-ludb5-ii`); recordings of that played signal (`pod.csv`, the runs' `scope.npz` and `strap_samples.npz`, the stretches of `data/bench/app/*-ecg.csv` during those runs); its median beat (`data/figures/strap-beat.csv`, column `played_uv`) | **yes** |
| PTB-XL (1.0.3), [doi:10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | `data/benchmarks/` | no |
| PTB-XL+ (1.0.1), [doi:10.13026/g6h6-7g88](https://doi.org/10.13026/g6h6-7g88) | CC BY 4.0 | `data/benchmarks/` (GE 12SL and Glasgow measurements as reference) | no |
| BIDMC PPG and Respiration Dataset (1.0.0), [doi:10.13026/C2208R](https://doi.org/10.13026/C2208R) | ODC-By 1.0 | `data/benchmarks/` | no |
| Cardiorespiratory measurement from graded cycloergometer exercise testing, ACTES (1.0.0), [doi:10.13026/2qs3-kh43](https://doi.org/10.13026/2qs3-kh43) | ODC-By 1.0 | `data/benchmarks/`; `data/figures/actes-*.csv` (values computed from its beat intervals); **excerpt**: the columns `age` and `vt1_watts` of `data/figures/actes-subjects.csv` are copied from its `subject-info.csv` | **yes** (two columns, 18 rows) |
| ECG Effects of Ranolazine, Dofetilide, Verapamil, and Quinidine (1.0.0), [doi:10.13026/C2HP45](https://doi.org/10.13026/C2HP45) | ODC-By 1.0 | `data/benchmarks/` | no |
| ECG Effects of Dofetilide, Moxifloxacin, Dofetilide+Mexiletine, Dofetilide+Lidocaine and Moxifloxacin+Diltiazem (1.0.0), [doi:10.13026/C2D016](https://doi.org/10.13026/C2D016) | ODC-By 1.0 | `data/benchmarks/` | no |

The paper also uses the Fantasia, Apnea-ECG and CEBS databases (PhysioNet,
ODC-By 1.0) and PPG-DaLiA (UCI Machine Learning Repository, CC BY 4.0); no
number or excerpt of these is in this repository's files.

## Notices

Contains information from the MIT-BIH Arrhythmia Database, the MIT-BIH Noise
Stress Test Database, the MIT-BIH Atrial Fibrillation Database, the
PhysioNet/Computing in Cardiology Challenge 2017, the QT Database, the
Lobachevsky University Electrocardiography Database, the BIDMC PPG and
Respiration Dataset, the ACTES cycloergometer data set and the two FDA ECG
studies named above, which are made available under the ODC Attribution
License (ODC-By 1.0, https://opendatacommons.org/licenses/by/1-0/). The
excerpts of LUDB and ACTES listed above are conveyed under that licence.

Contains numbers computed from PTB-XL and PTB-XL+, licensed under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/); they were changed: the ECGs
were resampled to 130 Hz, passed through a model of the strap's filter where
stated, analysed, and summarised, as the paper describes.

## Credit to give

Each PhysioNet data set asks for its own citation (below, as its page gives
it) and the standard citation for PhysioNet:

Pollard, T., Moody, B. E., Lehman, L., Gow, B., Fernandes, C., Xie, C.,
Johnson, A., Mark, R. G., & Heldt, T. (2026). PhysioNet as a global platform
for biomedical research. Nature Health. https://doi.org/10.1038/s44360-026-00096-z

| Data set | Citation its page requests |
|---|---|
| MIT-BIH Arrhythmia | Moody, G., & Mark, R. (2005). MIT-BIH Arrhythmia Database (version 1.0.0). PhysioNet. https://doi.org/10.13026/C2F305 |
| MIT-BIH Noise Stress Test | Moody GB, Muldrow WE, Mark RG. A noise stress test for arrhythmia detectors. Computers in Cardiology 1984; 11:381-384. |
| MIT-BIH Atrial Fibrillation | Moody GB, Mark RG. A new method for detecting atrial fibrillation using R-R intervals. Computers in Cardiology 10:227-230 (1983). |
| Challenge 2017 | Clifford GD, Liu C, Moody B, Li-wei HL, Silva I, Li Q, Johnson AE, Mark RG. AF classification from a short single lead ECG recording: The PhysioNet/computing in cardiology challenge 2017. Computing in Cardiology 2017. https://doi.org/10.22489/CinC.2017.065-469 |
| QT Database | Laguna P, Mark RG, Goldberger AL, Moody GB. A Database for Evaluation of Algorithms for Measurement of QT and Other Waveform Intervals in the ECG. Computers in Cardiology 24:673-676 (1997). |
| LUDB | Kalyakulina, A., Yusipov, I., Moskalenko, V., Nikolskiy, A., Kosonogov, K., Zolotykh, N., & Ivanchenko, M. (2021). Lobachevsky University Electrocardiography Database (version 1.0.1). PhysioNet. https://doi.org/10.13026/eegm-h675 |
| PTB-XL | Wagner, P., Strodthoff, N., Bousseljot, R., Samek, W., & Schaeffter, T. (2022). PTB-XL, a large publicly available electrocardiography dataset (version 1.0.3). PhysioNet. https://doi.org/10.13026/kfzx-aw45 |
| PTB-XL+ | Strodthoff, N., Mehari, T., Nagel, C., Aston, P., Sundar, A., Graff, C., Kanters, J., Haverkamp, W., Doessel, O., Loewe, A., Bär, M., & Schaeffter, T. (2023). PTB-XL+, a comprehensive electrocardiographic feature dataset (version 1.0.1). PhysioNet. https://doi.org/10.13026/g6h6-7g88 |
| BIDMC | Pimentel, M.A.F. et al. Towards a Robust Estimation of Respiratory Rate from Pulse Oximeters. IEEE Transactions on Biomedical Engineering, 64(8), pp.1914-1923, 2016. https://doi.org/10.1109/TBME.2016.2613124 |
| ACTES | Chabert, C., Mongin, D., Hermand, E., Collado, A., & Hue, O. (2022). Cardiorespiratory measurement from graded cycloergometer exercise testing (version 1.0.0). PhysioNet. https://doi.org/10.13026/2qs3-kh43 |
| FDA, ranolazine study | Johannesen L, Vicente J, Mason JW, et al. Differentiating Drug-Induced Multichannel Block on the Electrocardiogram: Randomized Study of Dofetilide, Quinidine, Ranolazine, and Verapamil. Clin Pharmacol Ther. 2014. https://doi.org/10.1038/clpt.2014.155 |
| FDA, late sodium study | Johannesen L, Vicente J, Mason JW, et al. Late sodium current block for drug-induced long QT syndrome: Results from a prospective clinical trial. Clin Pharmacol Ther. 2016;99(2):214-23. https://doi.org/10.1002/cpt.205 |

The paper's reference list gives the same works with their data set DOIs.
