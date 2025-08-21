# CRF-Based-Hindi-POS-Tagger-Handling-SSF-Inputs
- This code will handle the conversion of SSF formatted files to CoNLL format, extract features for a CRF-based Hindi POS model, and create SSF files from the predicted outputs.
- The codes work on folder level.
- The output SSF files will be saved in the specified output directory.
- Temporary folders created during processing will be removed after completion.
- How to run the code?
  - Make sure you have Python installed along with the necessary libraries.
  - Run the `run_hindi_pos_tagger_on_SSF_files_and_generate_new_files.sh` script with the appropriate arguments.
  - sh run_hindi_pos_tagger_on_SSF_files_and_generate_new_files.sh <input_folder> <pos_model_path> <features_folder> <pos_prediction_folder> <output_folder>
  - Example Run:
    - sh run_hindi_pos_tagger_on_SSF_files_and_generate_new_files.sh Sample-Input hindi-pos-model.m Sample-Features Sample-Predictions Sample-Output
  - Make sure to replace the placeholders with actual paths.
  - Install the CRF++ toolkit, or for installing CRF++, go to the website: (https://taku910.github.io/crfpp/)
- To cite this work, please use the following BibTeX entry:
```
@article{mishra2024multi,
  title={Multi task learning based shallow parsing for indian languages},
  author={Mishra, Pruthwik and Mujadia, Vandan and Sharma, Dipti Misra},
  journal={ACM Transactions on Asian and Low-Resource Language Information Processing},
  volume={23},
  number={9},
  pages={1--18},
  year={2024},
  publisher={ACM New York, NY}
}
```