//! Shared AI provider data and file formats for Remuda and TokenGauge.
//!
//! [`accounts`] identifies logins. [`catalog`] and [`plans`] describe and
//! combine subscriptions. [`brands`] supplies provider marks. [`usage`]
//! connects Remuda's attribution records to TokenGauge's priced exports.

#![forbid(unsafe_code)]

pub mod accounts;
pub mod brands;
pub mod catalog;
pub mod credentials;
pub mod plans;
pub mod snapshot;
pub mod usage;
