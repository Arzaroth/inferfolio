//! The parts of TokenGauge's snapshot and window history shared with Remuda.
//! Unknown provider fields are preserved. Callers handle timestamps and file I/O.

use serde_json::Value;

pub struct Snapshot<'a> {
    pub payloads: &'a [Value],
    pub errors: &'a [Value],
    pub updated_at_ms: Option<i64>,
}

impl<'a> Snapshot<'a> {
    /// Older caches were bare lists and had no timestamp or errors.
    pub fn read(data: &'a Value) -> Option<Self> {
        Some(Self {
            payloads: data.get("payloads").unwrap_or(data).as_array()?,
            errors: data
                .get("errors")
                .and_then(Value::as_array)
                .map_or(&[], Vec::as_slice),
            updated_at_ms: data.pointer("/meta/updatedAtMs").and_then(Value::as_i64),
        })
    }
}

/// Provider, optional credential and window name.
pub type Key = (String, Option<String>, String);
/// Unix milliseconds and percentage used, in file order.
pub type Samples = Vec<(i64, u64)>;

pub fn key(t: &Value) -> Option<Key> {
    let text = |key: &str| t.get(key).and_then(Value::as_str).map(str::to_owned);
    Some((text("provider")?, text("credential"), text("window")?))
}

/// Skip malformed points and cap usage at 100 percent.
pub fn samples(t: &Value) -> Option<Samples> {
    let samples = t.get("samples")?.as_array()?.iter().filter_map(|s| {
        let [at, used] = s.as_array()?.as_slice() else {
            return None;
        };
        Some((at.as_i64()?, used.as_u64()?.min(100)))
    });
    Some(samples.collect())
}

#[cfg(test)]
mod tests {
    use super::*;
    use serde_json::json;

    #[test]
    fn old_and_new_snapshots() {
        let old = json!([{"provider":"one"}]);
        let new = json!({"payloads":old, "errors":[{}], "meta":{"updatedAtMs":123}});
        let a = Snapshot::read(&old).unwrap();
        let b = Snapshot::read(&new).unwrap();
        assert_eq!(a.payloads, b.payloads);
        assert!(a.errors.is_empty() && a.updated_at_ms.is_none());
        assert_eq!(b.errors.len(), 1);
        assert_eq!(b.updated_at_ms, Some(123));
        assert!(Snapshot::read(&json!({"payloads":false})).is_none());
    }

    #[test]
    fn compatible_history() {
        let trail =
            json!({"provider":"one", "window":"weekly", "samples":[[0,4], [1], [2,110], null]});
        assert_eq!(key(&trail), Some(("one".into(), None, "weekly".into())));
        assert_eq!(samples(&trail).unwrap(), [(0, 4), (2, 100)]);
        assert!(samples(&Value::Null).is_none());
    }
}
