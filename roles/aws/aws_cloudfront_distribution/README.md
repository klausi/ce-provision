# AWS CloudFront distribution
Creates a new AWS CloudFront distribution (CDN) for content delivery.
<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
aws_cloudfront_distribution:
#  functions:
#    repo_domain: "gitlab.example.com"
#    repo_group: "functions"
#    list:
#      - function-viewer-response
  aws_profile: "{{ _aws_profile }}"
  region: "{{ _aws_region }}"
  tags: {}
  state: present
  aliases: # A list of aliases to serve on.
    - "{{ _domain_name }}"
  validate_certs: false
  viewer_certificate:
    cloudfront_default_certificate: false
    acm_certificate_arn: "" # The certificate must be in us-east-1 for CloudFront.
    ssl_support_method: "sni-only" # Do not include if cloudfront_default_certificate is true.
    minimum_protocol_version: "TLSv1.2_2021" # Allowed values here: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cloudfront-distribution-viewercertificate.html#cfn-cloudfront-distribution-viewercertificate-minimumprotocolversion
  origins:
    - custom_origin_config:
        http_port: 80
        https_port: 443
        origin_keepalive_timeout: 5
        origin_read_timeout: 60
        origin_protocol_policy: "https-only"
        origin_ssl_protocols:
          items:
            - "TLSv1.2"
      # custom_headers: # pass a custom header to the origin.
      #   - header_name: name
      #     header_value: "value"
      domain_name: "backend.example.com" # Back end domain name, e.g. the DNS name of the ALB.
      id: "backend-example-com" # Identifying string.
      origin_path: "" # Optional if you to prepend back end calls with a path.
  #s3_origin_access_identity_enabled: false
  cache_policies:
    - Name: drupal-default
      Comment: ""
      DefaultTTL: 0
      MaxTTL: 31536000
      MinTTL: 0
      ParametersInCacheKeyAndForwardedToOrigin:
        EnableAcceptEncodingGzip: true
        EnableAcceptEncodingBrotli: true
        HeadersConfig:
          HeaderBehavior: whitelist
          Headers:
            Quantity: 2
            Items: ["Authorization", "Host"]
        CookiesConfig:
          CookieBehavior: whitelist
          Cookies:
            Quantity: 2
            Items: ["SESS*", "SSESS*"]
        QueryStringsConfig:
          QueryStringBehavior: all
    # - Name: custom-cache-policy
    #   Comment: ""
    #   DefaultTTL: 3600
    #   MaxTTL: 31536000
    #   MinTTL: 0
    #   ParametersInCacheKeyAndForwardedToOrigin:
    #     EnableAcceptEncodingGzip: true
    #     EnableAcceptEncodingBrotli: true
    #     HeadersConfig:
    #       HeaderBehavior: whitelist
    #       Headers:
    #         Quantity: 3
    #         Items: ["Host", "CloudFront-Viewer-Country", "Accept-Language"]
    #     CookiesConfig:
    #       CookieBehavior: whitelist
    #       Cookies:
    #         Quantity: 1
    #         Items: ["PHPSESSID"]
    #     QueryStringsConfig:
    #       QueryStringBehavior: all
  origin_request_policies: [] # For custom policies. Default is AWS Managed-AllViewer.
    ## https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-origin-request-policies.html
    # - Name: custom-origin-request-policy
    #   Comment: ""
    #   CookiesConfig:
    #     CookieBehavior: all
    #   HeadersConfig:
    #     HeaderBehavior: allViewerAndWhitelistCloudFront
    #     Headers:
    #       Quantity: 2
    #       Items: ["CloudFront-Viewer-Address", "CloudFront-Is-Mobile-Viewer"]
    #   QueryStringsConfig:
    #     QueryStringBehavior: all
  default_cache_behavior:
    target_origin_id: "backend-example-com" # Must match the desired origin: id.
    viewer_protocol_policy: redirect-to-https
    allowed_methods:
      items:
        - GET
        - HEAD
        - OPTIONS
        - PUT
        - POST
        - PATCH
        - DELETE
      cached_methods:
        - GET
        - HEAD
        - OPTIONS
    smooth_streaming: false
    compress: true
    cache_policy_id: "{{ _cf_cache_policy_ids['drupal-default'] }}" # Or set AWS-managed policy ID https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html
    origin_request_policy_id: "216adef6-5c7f-47e4-b989-5492eafa07d3" # AWS Managed-AllViewer. Or set your custom policy "{{ _cf_origin_request_policy_ids['custom-origin-request-policy'] }}"
  cache_behaviors: [] # A list of cache behaviors same as default_cache_behavior with additional path_pattern var required.
  enabled: true
  purge_existing: true # Set to false to append entries instead of replacing them.
  web_acl: false # Set to true to create Web ACL for WAF.

```

<!--ENDROLEVARS-->
