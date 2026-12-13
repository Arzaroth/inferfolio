//! Read-only conventions for the credential store shared by both applications.
//! Callers choose the root and enforce their own permission and error policies.

use std::fs::ReadDir;

use serde::{Deserialize, Serialize};
use serde_json::Value;
use sha2::{Digest, Sha256};

/// Sorted login names from an open provider directory. Ignore sidecars and
/// hidden state files. Enumerating names never reads the credentials.
pub fn names(entries: ReadDir) -> Vec<String> {
    let mut names: Vec<_> = entries
        .filter_map(|entry| entry.ok()?.file_name().into_string().ok())
        .filter(|file| !file.starts_with('.') && !file.ends_with(".meta.json"))
        .filter_map(|file| file.strip_suffix(".json").map(str::to_owned))
        .collect();
    names.sort();
    names
}

/// The sidecar's `credsDigest`. Pass the exact bytes that were parsed or saved,
/// including whitespace, to detect mismatched writes.
pub fn digest(bytes: &[u8]) -> String {
    format!("{:x}", Sha256::digest(bytes))
}

/// Complete metadata written alongside a stored credential.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Meta {
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub label: Option<String>,
    pub account_id: String,
    pub email: String,
    pub captured_at: i64,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub oauth_account: Option<Value>,
    /// SHA-256 of the credential file this sidecar was written with. The two
    /// files are two renames; a sidecar that names other tokens than the ones
    /// beside it is caught by this.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub creds_digest: Option<String>,
}

impl Meta {
    /// The writer expects canonical hex. Legacy files have no digest.
    pub fn matches(&self, bytes: &[u8]) -> bool {
        self.creds_digest
            .as_ref()
            .is_none_or(|d| *d == digest(bytes))
    }
}

/// A sidecar, minus what TokenGauge never reads: `email` stays on the machine
/// and out of every file TokenGauge writes, and `oauthAccount` is remuda's to
/// restore on a switch, read here for its `seatTier` and `userRateLimitTier`
/// alone.
#[derive(Deserialize)]
#[serde(rename_all = "camelCase")]
struct Sidecar {
    account_id: String,
    #[serde(default)]
    label: Option<String>,
    #[serde(default)]
    creds_digest: Option<String>,
    #[serde(default)]
    oauth_account: Option<serde_json::Value>,
}

/// The fields a read-only consumer can use without retaining the full sidecar.
pub struct Profile {
    pub account_id: String,
    pub label: Option<String>,
    pub seat_tier: Option<String>,
    pub user_rate_limit_tier: Option<String>,
}

/// Read labels and tiers only when the sidecar matches the supplied bytes.
/// The read-only format also accepts uppercase hex and legacy files without
/// a digest. A digest detects mismatched writes, not malicious replacements.
/// The caller must enforce file and directory permissions before reading.
pub fn verified_profile(meta: &str, bytes: &[u8]) -> serde_json::Result<Option<Profile>> {
    let sidecar: Sidecar = serde_json::from_str(meta)?;
    if sidecar
        .creds_digest
        .is_some_and(|d| !d.eq_ignore_ascii_case(&digest(bytes)))
    {
        return Ok(None);
    }
    let clean = |s: &str| (!s.trim().is_empty()).then(|| s.trim().to_owned());
    let tier = |key: &str| clean(sidecar.oauth_account.as_ref()?.get(key)?.as_str()?);
    Ok(Some(Profile {
        account_id: sidecar.account_id,
        label: sidecar.label.as_deref().and_then(clean),
        seat_tier: tier("seatTier"),
        user_rate_limit_tier: tier("userRateLimitTier"),
    }))
}

/// Expiry in Unix seconds from decoded claims. This does not authenticate a token.
pub fn expiry_seconds(claims: &Value) -> Option<i64> {
    claims.get("exp")?.as_i64()
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::fs;

    #[test]
    fn writer_and_reader_agree_on_the_original_file() {
        let bytes = b"{}";
        let mut meta = Meta {
            account_id: "one".into(),
            email: String::new(),
            captured_at: 10,
            label: Some(" Work ".into()),
            creds_digest: Some(digest(bytes)),
            oauth_account: Some(serde_json::json!({"seatTier":" team ", "userRateLimitTier":" "})),
        };
        let text = serde_json::to_string(&meta).unwrap();
        let p = verified_profile(&text, bytes).unwrap().unwrap();
        assert_eq!(p.account_id, "one");
        assert_eq!(p.label.as_deref(), Some("Work"));
        assert_eq!(p.seat_tier.as_deref(), Some("team"));
        assert!(p.user_rate_limit_tier.is_none());
        assert!(meta.matches(bytes));
        assert!(!meta.matches(b"{} "));
        assert!(verified_profile(&text, b"{} ").unwrap().is_none());
        meta.creds_digest = Some(digest(bytes).to_uppercase());
        assert!(!meta.matches(bytes));
        assert!(
            verified_profile(&serde_json::to_string(&meta).unwrap(), bytes)
                .unwrap()
                .is_some()
        );
        meta.creds_digest = None;
        assert!(meta.matches(bytes));
        assert!(
            verified_profile(r#"{"accountId":"old"}"#, bytes)
                .unwrap()
                .is_some()
        );
        assert!(verified_profile("{}", bytes).is_err());
    }

    #[test]
    fn jwt_expiry_is_an_integer() {
        assert_eq!(expiry_seconds(&serde_json::json!({"exp":123})), Some(123));
        assert_eq!(expiry_seconds(&serde_json::json!({"exp":"123"})), None);
        assert_eq!(expiry_seconds(&Value::Null), None);
    }

    #[test]
    fn only_login_names_count() {
        let dir = crate::usage::temp_store("names");
        for file in [
            "work.json",
            "work.meta.json",
            "a.b.json",
            ".dirs.json",
            "lock",
        ] {
            fs::write(dir.join(file), b"").unwrap();
        }
        assert_eq!(names(fs::read_dir(&dir).unwrap()), ["a.b", "work"]);
        fs::remove_dir_all(dir).unwrap();
    }

    #[test]
    fn digest_covers_the_original_bytes() {
        assert_eq!(
            digest(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        );
        assert_ne!(digest(b"{}"), digest(b"{}\n"));
    }
}
