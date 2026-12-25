use std::io::Write;

// The collector acknowledges STOP only after any in-flight clock read has finished.
pub fn boundary(phase: &str) {
    if std::env::var_os("COLMAT_PROBE_FREQ_SCOPE").is_none() {
        return;
    }
    let mut stdout = std::io::stdout().lock();
    writeln!(stdout, "colmat-frequency:{phase}").expect("write frequency boundary");
    stdout.flush().expect("flush frequency boundary");
    drop(stdout);
    let mut ack = String::new();
    std::io::stdin().read_line(&mut ack).expect("read frequency acknowledgement");
    assert_eq!(ack, "ok\n", "frequency observer disconnected");
}
