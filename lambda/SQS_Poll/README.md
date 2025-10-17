# Order Processing Service with AWS Lambda and SQS

## Overview
This project demonstrates a **serverless order processing system** using **AWS Lambda** and **Amazon SQS FIFO queues**. It simulates accepting orders from customers, sending them to an SQS queue, and processing them in a consumer Lambda function that stores results in **DynamoDB**.

The architecture mimics a **real-world order processing pipeline** where multiple orders are queued and handled asynchronously.

---

## Features
- **Producer Lambda:** Accepts order data, validates it, and sends it to an SQS FIFO queue.
- **Consumer Lambda:** Reads messages from the queue, simulates order processing (inventory check, payment validation, etc.), and stores results in DynamoDB.
- **FIFO Queue:** Ensures **first-in-first-out** message processing and supports **deduplication** to prevent processing duplicate orders.
- **Message Attributes:** Supports additional metadata like `OrderType` and `Priority` for more advanced workflows.

---

## How It Works
1. **Sending Orders**
   - In a real-world setup, the **Producer Lambda** would be triggered by an **API Gateway endpoint**. 
   - In this project, we mock the input using **Lambda test events** for demonstration.
   - Each order includes:
     ```json
     {
       "customerId": "CUST12345",
       "items": [
         {
           "productId": "P001",
           "quantity": 2,
           "price": 150
         },
         {
           "productId": "P002",
           "quantity": 1,
           "price": 200
         }
       ],
       "totalAmount": 350
     }
     ```

2. **Queueing Orders**
   - Orders are sent to an **SQS FIFO queue**.
   - `MessageDeduplicationId` can be set to prevent duplicates.
     - Currently, we use `orderId` generated with `uuid.uuid4()`, so deduplication does not trigger by default.
     - For testing deduplication:
       - Use a **fixed `MessageDeduplicationId`**, or
       - Enable **content-based deduplication** to automatically detect duplicate message bodies.

3. **Processing Orders**
   - The **Consumer Lambda** reads messages from the queue, simulates processing, and saves the order to DynamoDB.
   - Processed orders include additional fields like:
     - `status: processed`
     - `processedAt: <timestamp>`

---

## API Gateway Integration
- In production, you would expose the **Producer Lambda** via an **API Gateway HTTP or REST API endpoint**.
- This allows external applications to send orders directly via HTTP `POST` requests.
- For testing, we use **mock Lambda events**, but the API Gateway integration would simply pass the HTTP request body to the Lambda as `event['body']`.

---

## Deduplication
- FIFO queues prevent **duplicate messages within a 5-minute window**.
- Deduplication works in two ways:
  1. **Explicit ID:** Set `MessageDeduplicationId` manually. Duplicate IDs within 5 minutes are ignored.
  2. **Content-based:** Enable content-based deduplication to let SQS compute a hash of the message body automatically.

> Note: Currently, each order generates a new `orderId`, so SQS treats every message as unique. To test deduplication, you need a fixed ID or identical message content.

---

## Note
- This project **does not require an API Gateway** to run. You can test the producer Lambda using **Lambda test events**.
- The **consumer Lambda** can be triggered manually by sending messages to SQS, but in production, you would attach an **SQS trigger**.

---

## Requirements
- AWS Account with permissions for Lambda, SQS, and DynamoDB
- Python 3.13
- `boto3` library

---

## Testing
1. Create an SQS FIFO queue.
2. Deploy producer and consumer Lambdas.
3. Send test events to the producer Lambda.
4. Check messages in SQS (optional via AWS CLI or console).
5. Activate the SQS trigger on the consumer Lambda.
6. Verify processed orders in DynamoDB.

---

