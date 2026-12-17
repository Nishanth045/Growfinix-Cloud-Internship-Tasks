# Archiving video assets

On 17 December 2026 I uploaded a 5-second, 1280 × 720 animation to `videos/Eclipse.mov` in Sydney. S3 reported success and displayed 6.9 MB. The enabled ArchiveVideos rule matches the videos/ prefix and schedules a transition to Glacier Flexible Retrieval after 30 days. The upload and rule were verified. The actual storage transition has not been observed.

## Repeat the check

Use a private training bucket. In Management, create a rule matching lifecycle.json and keep unrelated rules intact. Upload a sample larger than 128 KB under videos/. Set BUCKET to the bucket name before running these read-only commands.

```sh
aws s3api get-bucket-lifecycle-configuration --bucket "$BUCKET" --query 'Rules[?ID==`ArchiveVideos`]'
aws s3api head-object --bucket "$BUCKET" --key videos/Eclipse.mov --query '{Bytes:ContentLength,Class:StorageClass}'
```

The sample is 7,201,044 bytes. A missing StorageClass field is normal for Standard. After the transition runs, check for GLACIER. The rule has no expiration action. A file outside videos/ does not match this rule.

## Walkthrough illustration

![Animated walkthrough still](walkthrough.png)
