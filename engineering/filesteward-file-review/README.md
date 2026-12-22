# FileSteward AI | What if a file changes after review?

I’m building an Android file manager that lets you ask an AI to clean up a folder. The part I care about is what happens between “that rename looks right” and the actual write. You can leave the review screen open while another app edits the file. Your approval was for the file you saw. [Try the early-access Android build](https://filesteward-ai.vercel.app/)

In the Android app, the agent proposes changes. You choose which ones to apply. FileSteward checks the selected batch for stale files and duplicate targets before it starts, then checks the individual file again immediately before each write. Those checks catch two different problems. The second one makes the gap small, but it doesn't close it. On Google Drive, another app can still write between the check and the rename.

| What happens | What the user should see |
| --- | --- |
| One selected file changed while the review screen was open | The batch stops before the first write. The other selected files still have their original names. |
| Two selected changes want the same destination | The conflict comes back for review. |
| A file changes after the first rename has succeeded | The first rename is recorded. The changed file is skipped and the batch shows a partial result. |
| The user leaves a proposal unchecked | That file stays put and is excluded from the count. |

## Run the example

From this directory, run the four cases with Python 3.10 or newer.

```sh
python3 -m unittest -v test_review
```

This is a small model written for the walkthrough. Its whole filesystem is a dictionary of invented names and revision numbers. Follow the two checks in [review.py](./review.py), then look at the test that changes a revision between writes. The Android implementation uses Kotlin and tracks the actual file operations. The model makes the timing of the failure reproducible without touching your files.
