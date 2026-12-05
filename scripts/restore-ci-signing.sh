#!/usr/bin/env bash
# Pull requests can run without secrets; trusted/release builds must use the configured key.
set -euo pipefail
if [[ -z "${KEYSTORE_B64:-}" || -z "${KEYSTORE_PROPERTIES:-}" ]]; then
    if [[ "${CI_SIGNING_REQUIRED:-true}" == false && -z "${KEYSTORE_B64:-}" && -z "${KEYSTORE_PROPERTIES:-}" ]]; then
        echo 'Pull request without signing secrets: using an ephemeral test key.'
        exit 0
    fi
    echo '::error::Both ANDROID_KEYSTORE_B64 and ANDROID_KEYSTORE_PROPERTIES are required. Refusing a temporary release signing key.' >&2
    exit 1
fi
umask 077
mkdir -p keystore
printf '%s' "$KEYSTORE_B64" | base64 --decode > keystore/release.keystore
[[ -s keystore/release.keystore ]] || { echo '::error::Decoded signing key is empty.' >&2; exit 1; }
printf '%s\n' "$KEYSTORE_PROPERTIES" > keystore/keystore.properties
echo 'Restored configured Android signing key.'
