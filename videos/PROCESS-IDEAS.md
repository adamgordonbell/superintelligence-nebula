# Possible Video Processes - Open Questions

Exploring different workflows for recording Neo demos where the agent is slow and we want good eye contact.

## The Problem

- Agent demos have waiting/loading time
- Recording screen + talking head together means looking at screen, not camera
- Editing in Screen Studio is slow
- Want both shorts (45 sec) and wide (3+ min) versions

## Tool Strengths

| Tool | Good For |
|------|----------|
| Screen Studio | Recording, zooms, animations, webcam overlay |
| Descript | Fast editing, cutting dead parts, subtitles |
| Auto-Editor | Speeding up/removing silence automatically |

## Possible Approaches

### A. Current: All-in-One Take

```
Record screen+head together → Edit in Screen Studio → Descript for subtitles
```

- ✅ Simple
- ❌ Eye contact suffers (looking at screen)
- ❌ Hard to get good take when agent is slow

### B. Separate Click-Through + Talking Head

```
1. Record click-through (screen only, no talking)
2. Record talking head watching the click-through
3. Combine in Descript
```

- ✅ Better eye contact (watching playback, talking to camera)
- ✅ Can re-record head without re-doing demo
- ❓ How to sync them?
- ❓ Does Screen Studio export screen-only easily?

### C. Auto-Editor for Speed-Up

```
1. Record in Screen Studio (screen + head)
2. Export
3. Run through Auto-Editor to speed up silence/waiting
4. Import into Descript for final edit
```

- ✅ Handles slow agent waiting automatically
- ❓ Does Auto-Editor preserve quality?
- ❓ Does speeding up look weird with talking head?

### D. Separate Versions + Auto-Editor

```
1. Record in Screen Studio
2. Export two versions:
   - With talking head
   - Screen only (click-through)
3. Run both through Auto-Editor
4. Combine in Descript
```

- ✅ Maximum flexibility
- ❌ More complex
- ❓ How to keep them in sync after speed-up?

### E. Screen First, Narrate After (K8S Revamp style)

```
1. Record screen demo (no talking)
2. Edit/speed up screen
3. Watch edited screen, record narration/head to match
4. Combine
```

- ✅ Perfect timing (narration matches edited video)
- ✅ Good eye contact (watching playback)
- ❌ More steps
- ❓ Need to see screen while recording head?

## Open Questions

1. **Auto-Editor quality** — Does it handle 4K well? Artifacts?
2. **Sync problem** — If we speed up screen and head separately, how to keep in sync?
3. **Screen Studio export** — Can it export screen-only (hide webcam) easily?
4. **Narration setup** — How to watch edited screen while recording head? Mirror to teleprompter?
5. **Descript multi-track** — Can it composite screen + head from separate files?

## Evidence from Existing Videos

### Neo Shorts - Compliance Policies (All-in-One)

Single Screen Studio recording with screen + mic + webcam together.

```text
001mp4.mp4              (219 sec) - Take 1, discarded
002.screenstudio/       (182 sec) - Take 2, used
002-edit3.mp4           (44 sec)  - Screen Studio export, no head
002-edit3-head.mp4      (44 sec)  - Screen Studio export, with head
compliance-with-zoom-descript.mp4 (43 sec) - Final, Descript subtitles
```

### what-is IDP (Separate Narration)

Main screen recording + separate narration file combined.

```text
what-is-idp.mp4             (868 sec / 14 min) - Main screen recording
what-is-idp-narration.mp4   (194 sec / 3 min)  - Separate narration
what-is-idp-final.mp4       (868 sec)          - Combined final
```

### windsurf aws (Separate Intro + Coding)

Long coding screencast + short intro recorded separately.

```text
coding.mp4              (489 sec / 8 min)  - Main screencast
intro.mp4               (34 sec)           - Separate intro
003-intro/              - Folder with intro Screen Studio project
Descript-version.mp4    (523 sec)          - Combined in Descript
```

### devin_lamda Part 2 (Segments)

Short beginning + setup + main part as separate recordings.

```text
beginning.mp4           (17 sec)  - Intro segment
setup.mp4               (36 sec)  - Setup segment
part2.mp4               (214 sec) - Main content
combined.mp4            (74 sec)  - Combined result
```

### K8S Revamp (Complex - Multiple Scenes + Narration)

10 scene folders, compiled screenshares, separate narration file.

```text
raw/1-new-pulumi/       - Scene 1 Screen Studio project
raw/2-pulumi-eks-code/  - Scene 2
...
raw/10-more/            - Scene 10
all-screenshares.mp4    (833 sec / 14 min) - Compiled screen recordings
narration.mp4           (726 sec / 12 min) - Head recorded separately to match
final1.mp4 ... final4.mp4 - Combined iterations
```

## Next Steps

- [ ] Test Auto-Editor on a Screen Studio export
- [ ] Try recording screen-only, then head watching playback
- [ ] Check Descript multi-track compositing
