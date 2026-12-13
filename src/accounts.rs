//! How each provider's logins are told apart, where remuda files them and
//! TokenGauge finds the live one among them. Both derive the same string from
//! the same fields, so it is spelled once, here.

/// The stable account id for an API key in both the store and the live login.
pub fn api_key(key: &str) -> String {
    let digest = crate::credentials::digest(key.trim().as_bytes());
    format!("key-{}", &digest[..16])
}

/// A Claude login: one account in one organization. An account that is both a
/// personal plan and a seat on a Team holds a login per organization, which
/// share the `accountUuid` and differ in `organizationUuid`. An `oauthAccount`
/// that names no organization keeps the bare account id.
pub fn claude(account_uuid: &str, organization_uuid: Option<&str>) -> String {
    match organization_uuid.map(str::trim).filter(|o| !o.is_empty()) {
        Some(org) => format!("{account_uuid}__{org}"),
        None => account_uuid.to_owned(),
    }
}

/// The `accountUuid` a [`claude`] id was derived from.
pub fn claude_account(account_id: &str) -> &str {
    account_id
        .split_once("__")
        .map_or(account_id, |(account, _)| account)
}

/// Cursor uses the second component of the token subject as the user id.
pub fn cursor_user(subject: &str) -> Option<&str> {
    subject
        .split('|')
        .nth(1)
        .map(str::trim)
        .filter(|s| !s.is_empty())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn cursor_subjects() {
        assert_eq!(cursor_user("issuer| user |extra"), Some("user"));
        assert_eq!(cursor_user("issuer| "), None);
        assert_eq!(cursor_user("issuer"), None);
    }

    #[test]
    fn a_key_ignores_surrounding_whitespace() {
        assert_eq!(api_key(" abc\n"), "key-ba7816bf8f01cfea");
    }

    #[test]
    fn one_account_in_two_organizations_is_two_logins() {
        let personal = claude("u-1", Some("o-personal"));
        let team = claude("u-1", Some("o-team"));
        assert_ne!(personal, team);
        assert_eq!(personal, "u-1__o-personal");
    }

    #[test]
    fn no_organization_keeps_the_account_id() {
        assert_eq!(claude("u-1", None), "u-1");
        assert_eq!(claude("u-1", Some("")), "u-1");
        assert_eq!(claude("u-1", Some("  ")), "u-1");
    }

    #[test]
    fn the_account_comes_back_out() {
        assert_eq!(claude_account(&claude("u-1", Some("o-1"))), "u-1");
        assert_eq!(claude_account("u-1"), "u-1");
    }
}
