use std::hint::black_box;

fn main() {
    for i in 0..500_000 {
        let id = if i % 2 == 0 { "pro" } else { "promax" };
        let plan = inferfolio::catalog::plan("codex", black_box(id)).unwrap();
        black_box(plan.current().unwrap());
    }
}
