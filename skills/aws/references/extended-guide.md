# aws — Extended Reference Guide

## 2. Serverless Lambda & S3 Infrastructure (TypeScript CDK)

```typescript
import * as cdk from "aws-cdk-lib";
import * as s3 from "aws-cdk-lib/aws-s3";
import * as lambda from "aws-cdk-lib/aws-lambda";
import { Construct } from "constructs";

export class SecureStorageStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // Private-by-default encrypted S3 bucket
    const secureBucket = new s3.Bucket(this, "ArtifactVault", {
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
      encryption: s3.BucketEncryption.S3_MANAGED,
      enforceSSL: true,
      versioned: true,
      removalPolicy: cdk.RemovalPolicy.RETAIN
    });

    // Bounded Lambda function
    const processor = new lambda.Function(this, "EventProcessor", {
      runtime: lambda.Runtime.NODEJS_20_X,
      handler: "index.handler",
      code: lambda.Code.fromAsset("dist"),
      timeout: cdk.Duration.seconds(15),
      memorySize: 512,
      environment: {
        BUCKET_NAME: secureBucket.bucketName
      }
    });

    secureBucket.grantReadWrite(processor);
  }
}
```

---

## 3. Defensive SQS Event Handling with Idempotency

```typescript
import type { SQSEvent, SQSBatchResponse } from "aws-lambda";

export async function handler(event: SQSEvent): Promise<SQSBatchResponse> {
  const batchItemFailures: { itemIdentifier: string }[] = [];

  for (const record of event.Records) {
    try {
      const payload = JSON.parse(record.body);
      const idempotencyKey = record.messageAttributes?.IdempotencyKey?.stringValue || record.messageId;

      await processTransaction(idempotencyKey, payload);
    } catch (err) {
      console.error(`Failed processing message ${record.messageId}:`, err);
      // Mark individual failed record for retry rather than failing entire batch
      batchItemFailures.push({ itemIdentifier: record.messageId });
    }
  }

  return { batchItemFailures };
}
```

---

## 4. AWS Hygiene & Security Verification CLI

Audit infrastructure definitions and code for static credentials and insecure storage configurations:

```bash
python3 skills/aws/scripts/verify_aws_hygiene.py --path . --strict
```

Audited Rules:
- `AWS-STATIC-ACCESS-KEY`: Detects hardcoded `AKIA...` access key IDs.
- `AWS-S3-PUBLIC-EXPOSURE`: Flags S3 buckets missing explicit public access blocks.
- `AWS-S3-UNENCRYPTED`: Flags S3 bucket declarations without server-side encryption.
- `AWS-LAMBDA-UNBOUNDED-TIMEOUT`: Warns on Lambda functions with timeouts $> 60\text{s}$ on API routes.
- `AWS-DESTRUCTIVE-REMOVAL-POLICY`: Flags `RemovalPolicy.DESTROY` or `force_destroy = true` on storage/database constructs without explicit user approval (`@user-approved-deletion`).
