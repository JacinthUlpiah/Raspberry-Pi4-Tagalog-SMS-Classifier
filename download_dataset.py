import kagglehub

dataset_path = kagglehub.dataset_download(
    "scottleechua/ph-spam-marketing-sms-w-timestamps",
    output_dir="data/raw/ph_spam_marketing"
)

print("Dataset downloaded to:", dataset_path)
