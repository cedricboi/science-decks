# QC anchors

Byte-exact copies of published lesson decks, for QC chats that cannot copy large artifacts themselves. Copied on 10 December 2026. Each file's sha256 matches the sha256 the artifact server reported for that version.

Before using a file, check that its artifact is still on the version below (`get_artifact`). If the version has moved on, the copy here is out of date. Copy the artifact again with the steps in the project note "How to copy large artifacts for QC".

| File | Artifact | Slug | Version | Size (bytes) | sha256 |
|---|---|---|---|---|---|
| `LSS-Ch10-Heat.html` | LSS Ch10 Heat (lesson), https://claude.ai/artifact/FGewWy988m1gLv7LySh8BA | 738f7aa6-faec-48d1-9386-37d2ebaf2ad9 | 1796571662-864a | 11701632 | f7077f4ed181ae34ef0c54f4917870b7cddc456d45c02dc531cf044bb0d98531 |
| `K223-T8-Waves.html` | K223 T8 General Wave Properties (lesson), https://claude.ai/artifact/C3ZqmG2RqBu3vN14Da2Huq | 5970406a-9cd3-4d1c-9797-f051d0871cb0 | 1796908662-a7f3 | 9684533 | 54920635fbb6d3e3939548514348c6940a0ad6b4d0d96f3673dc62c5aa1f33c6 |
| `K223-T8-Waves-studio.html` | K223 T8 General Wave Properties (Studio), https://claude.ai/artifact/PmhfCkCjHxqQbPKzXJcyDK | b866d54c-0b0e-40f0-a231-a23cc1e81432 | 1796908664-4fe8 | 11339802 | 3959f6b4aa22baafaeb49692567cb91f6ab2c42e4680fa3f13f059e016462505 |

Notes:

- The LSS Ch10 Heat Studio twin (slug 9e3da7cb-f604-4519-99ac-01fe2c9cf4a6) is not here yet.
- The two K223 files are the versions published after the independent QC of 10 December 2026 (WebKit crash fix and wording fixes). The project note "K223 T8 waves deck rebuild 10 Dec 2026" lists those changes.
- The Heat lesson still has the blur in its slide-entrance animations, which crashes headless WebKit under load (2 of 3 test runs). Expect that if you run WebKit tests on it.
