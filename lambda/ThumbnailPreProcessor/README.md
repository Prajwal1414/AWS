# AWS Lambda Image Thumbnail Generator

This repository contains an AWS Lambda function, written in Python, that automatically generates a $200 \times 200$ pixel thumbnail for any image uploaded to a specified Amazon S3 bucket.

---

## 🚀 How It Works

This function is designed to be triggered by an **S3:ObjectCreated** event.

1.  An image file is uploaded to the **source S3 bucket**.
2.  The S3 upload event triggers the **`lambda_handler`** function.
3.  The function downloads the original image data using `boto3`.
4.  It uses the **Pillow (PIL)** library to open the image and resize it to fit within $200 \times 200$ pixels, maintaining the aspect ratio.
5.  The resulting thumbnail is saved back to a **destination S3 bucket** (hardcoded as `original-thumbnail-photos`), using the same key (filename) as the original image.

---

## 📋 Prerequisites

To deploy and run this function, you will need:

1.  An **AWS Account**.
2.  Two Amazon S3 Buckets:
    * **Source Bucket:** Where original images are uploaded (this triggers the Lambda).
    * **Destination Bucket:** Where the generated thumbnails are stored (hardcoded as `original-thumbnail-photos`).
3.  A **Lambda Execution Role** with necessary permissions for:
    * `s3:GetObject` on the source bucket.
    * `s3:PutObject` on the destination bucket.
    * `s3.ListBucket` on both the buckets
    * Logging to AWS CloudWatch.

---

## 📦 Deployment and Dependencies

The function relies on the **Pillow** library, which is not included in the standard AWS Lambda Python runtime. This requires creating a deployment package.

1. Create a dir called python where your function lives.
2. Install pillow in the python dir
```bash
    pip install pillow -t python
    zip -r pillow-layer.zip python
```
3. Then you can upload the zip as a layer by clicking on add layer > upload zip. 
4. Then attach the layer to the function and you are ready to go.

---

### Note: Reading and writing to the same s3 bucket can cause a loop. Make sure you do not use the same bucket for read and write just to be safe. 
