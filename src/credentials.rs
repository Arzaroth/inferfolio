//! Read-only conventions for the credential store shared by both applications.
//! Callers choose the root and enforce their own permission and error policies.

use std::fs::ReadDir;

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

#[cfg(test)]
mod tests {
    use super::*;
    use std::fs;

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
