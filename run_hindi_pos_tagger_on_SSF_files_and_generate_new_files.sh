input_folder=$1
pos_model_path=$2
features_folder=$3
pos_prediction_folder=$4
output_folder=$5
if [ ! -d $features_folder ];then
	mkdir $features_folder
fi
if [ ! -d $pos_prediction_folder ];then
	mkdir $pos_prediction_folder
fi
if [ ! -d $output_folder ];then
	mkdir $output_folder
fi
python create_features_for_crf_pos_model_from_ssf_data.py --input $input_folder --output $features_folder
for fl in $(ls $features_folder);do
	echo $fl
	file_name=$(echo $fl | sed 's/\-features\-for\-pos\.txt//g')
	echo $file_name
	input_path=$features_folder"/"$fl
	output_pos_path=$features_folder"/"$file_name"-features-with-pos.txt" 
	token_pos_path=$pos_prediction_folder"/"$file_name"-token-and-pos.txt"
	crf_test -m $pos_model_path $input_path > $output_pos_path
	cut -f1,14 $output_pos_path > $token_pos_path
done
python create_ssf_files_from_crf_predicted_outputs.py --input $pos_prediction_folder --output $output_folder
rm -rf $features_folder
rm -rf $pos_prediction_folder
