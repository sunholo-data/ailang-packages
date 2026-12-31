# Background jobs for AILANG agents

An agent starts a long test, a server or a helper, goes on with something else, and is told when it ends. The model gets one tool, `background`,
which can start, check, wait for and stop jobs.

Jobs go on when the program that started them ends, so this also fits a harness that runs a process for each message. They
don't outlive the program the person sees: a small shell watches each job, and stops it and all it started when that program is gone.

[AGENT.md](AGENT.md) has the interface. [Oh My AILANG](https://github.com/sunholo-data/ohmyailang) uses it.

```sh
ailang install sunholo/background_jobs
```

It needs `sh`, on macOS or Linux. `harness-tests/run background-jobs` in the repository runs real jobs; no model is called.
