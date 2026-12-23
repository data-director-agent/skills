# Reading the folder check's results

`check_folder` gives each check as `met`, `not_met` or `not_applicable`, with the files it rests on.
It looks for whether something is present. It does not judge whether it is any good.

| Check | `not_met` means | Remember |
|---|---|---|
| `readme` | No README at the top of the folder | A one-line README counts as met, so read it before relying on it |
| `licence` | No licence file or SPDX line at the top | Reused material may need a different licence from the rest |
| `citation` | No `CITATION.cff`, `codemeta.json` or `.zenodo.json` | Useful but optional: the repository's own record can carry this |
| `data_dictionary` | A table's columns are not explained in any file it recognises | Usually matters most to someone reusing the data |
| `tables_well_formed` | A table has blank or repeated headings, uneven or blank rows, or several codes for missing values | A few comment lines above the headings can cause this |
| `units` | A numeric column has no unit in its name or the data dictionary | It also lists columns that need no unit, such as survey answers, counts, scores and flags. Leave those out. It can misread a name: check that a unit it found makes sense |
| `file_formats` | A file is in a proprietary format, such as Excel | Suggest an open copy beside the original, not instead of it, where formatting or formulas matter |
| `text_formats` | A file is not plain text, or needs proprietary software | Images, PDF, HDF5 and NetCDF are listed here and are usually fine |
| `dependencies` | There is code, but no file names what it needs | Only for folders with code |
| `environment` | There is code, but no lock file or container describes its environment | Helpful for rerunning an analysis, rarely essential for sharing data |
| `relative_paths` | Code points to a place on one person's computer | It may also give away a user name |

## What it does not look at

- Personal data, consent, confidentiality, secrets or sensitive locations.
- Whether values are right or plausible, or whether two files agree.
- Rows after the first 10,000 in a table.
- Hidden folders. Its `limitations` name those it left out.

Every check being met does not mean that the dataset is ready to share.
