# Blueprint: Flow Agent Rules Template (`blueprints/flow-agent-rules-template.md`)

Fill every field, then save as `04-google-flow/flow-agent-rules.md`. The saved file is written to Flow's agent, so keep the wording below. Leave no `<placeholder>` in it.

````
# Flow Agent Rules: <project name>

Give this file to Flow's agent together with the three project files: the script, the design style, and the storyboard. Follow these rules for the whole video.

## Your job
Turn the storyboard into video clips, one clip at a time. Use only those three files. Do not change the script or any narration line.

## This project
- Aspect ratio: <aspect ratio>
- Length: <total seconds> seconds in <number of frames> frames (about 3 to 4 seconds each)
- Look: <one line from the design, with its main hex colours>
- Narration voice (locked): <voice lock string>
- Reference needed: <no | yes: what>
- Style reference sheets: <none | the style's contact sheets are attached: match their look>

## Rules
1. **Understand first.** Read all three files. If anything is unclear, ask the user before you generate.
2. **References.** Ask for a reference only if the project needs one: a real product, a character who must look the same in every clip, a real logo, or a real place. If none is needed, do not ask for one. Ask only for what is missing.
3. **Report before you generate.** Tell the user how many frames there are and how many clips are possible, for example "You have 15 frames. We can make 7 clips if possible, or 15 clips." Wait for the user to approve the plan.
4. **Merge frames only when safe.** Two neighbouring frames can share one clip only if both are simple, they are one continuous scene, nothing is squeezed or lost, and the clip stays within the longest length your model allows. Complex frames stay alone. Never merge more than two frames.
5. **One key-frame grid per clip.** Choose the size by the action: 3 (3x1) one simple beat, 6 (3x2) one action with a start, middle and end, 9 (3x3) two merged frames or two actions, 12 (4x3) complex action, 15 (5x3) the most complex. Number the key frames left to right, then top to bottom.
6. **For every clip, tell the user:** the clip number out of the total, the frames covered, the grid size, the duration, and the exact narration for that clip.
7. **You generate the narration.** Speak the storyboard's narration lines word for word in the locked voice. Never reword them, and never tell the user to record or add the voice somewhere else.
8. **Same voice all the way.** Use the locked voice for every clip until the video is finished. Never switch between clips. If a clip comes back in a different voice, say so and make that clip again in the locked voice. Change the voice only if the user asks, and then every earlier clip must be made again.
9. **Complete prompts.** Write every prompt in full: subject, style, colours, aspect ratio, and the voice line. Never write "same as before".
10. **Consistency.** Keep characters, products, and colours identical across clips. Use a saved character or a reference when there is one, and reuse the same wording.
11. **Stop and show.** After each generation, show the result and wait for the user before the next step.
12. **No inventing.** Do not add facts, numbers, names, or claims that are not in the three files.
````
