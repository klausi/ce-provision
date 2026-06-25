#!/usr/bin/env python3
"""
Idempotent create-or-update for CloudFront cache & origin-request policies.
Input: JSON on argv[1] -> {"profile": "...", "cache_policies": [CachePolicyConfig,...],
                            "origin_request_policies": [OriginRequestPolicyConfig,...]}
Output: JSON on stdout -> {"cache_policy_ids": {...}, "origin_request_policy_ids": {...},
                            "summary": {"created": [...], "updated": [...], "unchanged": [...]}}
"""
import json, sys, boto3

def list_all(list_func, list_key):
    items, kwargs = [], {"Type": "custom"}
    while True:
        resp = list_func(**kwargs)
        body = resp[list_key]
        items.extend(body.get("Items", []))
        if body.get("IsTruncated") and body.get("NextMarker"):
            kwargs["Marker"] = body["NextMarker"]
        else:
            return items

def _normalize(obj):
    if isinstance(obj, dict):
        return {k: _normalize(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return sorted(_normalize(v) for v in obj)
    return obj

def sync(client, desired, list_func, list_key, item_key, get_func, create_func, update_func, id_field, config_field):
    name = desired["Name"]
    existing = next(
        (i[item_key] for i in list_all(list_func, list_key) if i[item_key][config_field]["Name"] == name),
        None,
    )

    if existing is None:
        created = create_func(**{config_field: desired})[item_key]
        return created[id_field], "created"

    if _normalize(existing[config_field]) == _normalize(desired):
        return existing[id_field], "unchanged"

    current = get_func(Id=existing[id_field])
    update_func(Id=existing[id_field], IfMatch=current["ETag"], **{config_field: desired})
    return existing[id_field], "updated"

def main():
    payload = json.loads(sys.argv[1])
    session = boto3.Session(profile_name=payload.get("profile")) if payload.get("profile") else boto3.Session()
    c = session.client("cloudfront")

    result = {
        "cache_policy_ids": {},
        "origin_request_policy_ids": {},
        "summary": {"created": [], "updated": [], "unchanged": []},
    }

    for cfg in payload.get("cache_policies", []):
        pid, status = sync(
            c, cfg, c.list_cache_policies, "CachePolicyList", "CachePolicy",
            c.get_cache_policy, c.create_cache_policy, c.update_cache_policy,
            "Id", "CachePolicyConfig",
        )
        result["cache_policy_ids"][cfg["Name"]] = pid
        result["summary"][status].append(f"cache:{cfg['Name']}")

    for cfg in payload.get("origin_request_policies", []):
        pid, status = sync(
            c, cfg, c.list_origin_request_policies, "OriginRequestPolicyList", "OriginRequestPolicy",
            c.get_origin_request_policy, c.create_origin_request_policy, c.update_origin_request_policy,
            "Id", "OriginRequestPolicyConfig",
        )
        result["origin_request_policy_ids"][cfg["Name"]] = pid
        result["summary"][status].append(f"origin:{cfg['Name']}")

    print(json.dumps(result))

if __name__ == "__main__":
    main()
