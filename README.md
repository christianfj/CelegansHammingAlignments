# *C. elegans* Hamming Alignments

Two C++ programs that compare short sequences with a dictionary of words and report, for every query, how many dictionary
words lie at Hamming distance 0, 1, 2, 3 and 4 (the number of positions at which two sequences of equal length differ).
The comparison is exhaustive, not a heuristic, and runs in parallel on all processor cores (OpenMP).

**What it was used for.** The piRNAi app designs synthetic guide piRNAs that are specific to one gene. For that, every possible 20-mer of every
*C. elegans* and *C. briggsae* protein-coding transcript was compared with all 20-mers of all transcripts, and its distance to the closest other
sequence was recorded. This took about three days on a university cluster with 400 threads (Priyadarshini *et al.*, 2022, Supplementary Discussion).
The results were processed into the `DataBase` folder of the [piRNAi](https://github.com/christianfj/piRNAi) app (scripts in its `src` folder).

* Paper: Priyadarshini, M., Ni, J.Z., Vargas-Velazquez, A.M., Gu, S.G. and Frøkjær-Jensen, C. *Reprogramming the piRNA pathway for multiplexed and
  transgenerational gene silencing in C. elegans.* Nat Methods 19, 187-194 (2022). [doi:10.1038/s41592-021-01369-z](https://doi.org/10.1038/s41592-021-01369-z)
* The other repositories of the project (the app, the first BLAST-based method, the sequencing analysis) are listed in the README of
  [piRNAi](https://github.com/christianfj/piRNAi).

## Files
* `src/read_mRNA_hamming_omp.cpp`: for each query, counts the dictionary words at distance 0 to 4.
* `src/read_mRNA_hamming_omp_fm.cpp`: the same counts, and also lists the matching words for each query (the full matrix of alignments; mind the memory
  needed when there are many matches).
* `examples/queries.txt`, `examples/dictionary.txt`: small example input (20-mers). The example queries have no neighbour within four mismatches, so
  the example output is all zeros; use `tests/data/` to see non-zero results.
* `tests/`: a test with planted near-matches (see below).

## Compile
Any C++ compiler with OpenMP, for example [g++](https://man7.org/linux/man-pages/man1/g++.1.html) with the option `-fopenmp`:

```sh
g++ -fopenmp -O2 -o read_mRNA_hamming_omp src/read_mRNA_hamming_omp.cpp
g++ -fopenmp -O2 -o read_mRNA_hamming_omp_fm src/read_mRNA_hamming_omp_fm.cpp
```
(g++ 13 prints warnings about a deprecated function; they are harmless. The standard compiler of macOS has no OpenMP; install `gcc` or compile in a Linux container.)

## Run
In an empty folder, put the compiled program and two text files, one word per line: `queries.txt` (the sequences to look up) and `dictionary.txt` (the
sequences to compare with), then run the program without arguments. Both programs write their results into the **current folder**, with the same file
names, so run each one in its own folder.

* `Hist.txt`: one line per query: the query, then five numbers, the count of dictionary words at distance 0, 1, 2, 3 and 4. A query that must be
  unique to a gene needs 0 at the distances below the specificity you want (for "at least 4 mismatches to every other sequence": zeros for 0 to 3).
* `Matches.txt`: the first program writes only the queries; the `_fm` program writes, after each query, its neighbours as `distance:word`.

## Test
`sh tests/run_test.sh` compiles both programs and compares their `Hist.txt` with brute-force counts for 150 random queries against 1,657 words that include
planted copies of the queries at 0 to 5 mismatches (`tests/make_test_data.py` makes the data with a fixed seed). Both programs agree with the brute-force
counts for all 150 queries (tested with g++ 13.3 and OpenMP).

## Who made it
Written by Amhed M. Vargas-Velazquez in the Frøkjær-Jensen laboratory (KAUST). This copy of the repository is archived and maintained for the scientific
record by Christian Frøkjær-Jensen; the source files are unchanged. Contact: Christian Frøkjær-Jensen, <christianfj@gmail.com>.

## Licence and citation
GNU General Public License v3.0, see [LICENSE](LICENSE). Please cite the paper above (GitHub's "Cite this repository" button gives it).

To cite the software itself (the archived code, with its metadata):
* version 1.0.0 (released 2026-12-07): [10.5281/zenodo.24916118](https://doi.org/10.5281/zenodo.24916118)
* all versions (this DOI always points to the latest): [10.5281/zenodo.24916117](https://doi.org/10.5281/zenodo.24916117)
