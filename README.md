# CT-based WMH segmentation from amyloid PET/CT

Code for "Deep Learning-Based Segmentation of White Matter Hyperintensities on Attenuation-Correction CT from Amyloid PET/CT: A Clinical Evaluation".

## Setup
```
pip install -r requirements.txt
```

## Files
| File | Description |
|---|---|
| `preprocess.py` | HU clipping (−100 to 300) and resampling to a 1 mm, 256³ grid. No MR registration. |
| `infer.py` | nnU-Net v2.5.1 inference with the final checkpoint. |
| `model_config.json` | Training and inference configuration. |
| `extract_bpf.py` | Brain parenchymal fraction (BPF) from a FreeSurfer `aseg.stats` file. |
| `analyze.py` | WMH-cognition regression in six domains, with and without BPF adjustment (HC3 95% CI, FDR). |

## Usage
```
python preprocess.py --input ct.nii.gz --output case_0000.nii.gz
python infer.py --input <input_dir> --output <output_dir> --model <model_dir> --model-fold all
python extract_bpf.py --stats aseg.stats
python analyze.py --input data.csv --output results.csv
```

## License
CC BY-NC-ND 4.0. See `LICENSE`.
