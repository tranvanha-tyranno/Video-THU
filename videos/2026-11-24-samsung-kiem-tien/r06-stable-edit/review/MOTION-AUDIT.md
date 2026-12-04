# Samsung r06 stable edit - bounded source motion audit

24 November 2026. **P1 continuity problems remain beyond camera/report pumping. No P0 identified in this source-only scope.** These findings concern the old source, not an unseen r06 proof/final. No rendering, continuous viewing or listening was performed.

Read: samsung-energy/index.tsx (SHA256 8c0841850106fae797ec8978bbe877f9eeab770fc16ea8bf1417327b1449e1e0), its art.tsx helper, r05 timeline.json/media-windows.json and the report compositor in samsung_full_images.py. Applied video-director quality and iart-animation-principles. Lines below refer to old index.tsx. Frames are zero-based at30fps; ranges inclusive unless [a,b). Calculated jumps exclude the parity camera, so remain after its removal. The 7103-frame timeline and full/inset footage coverage determine which source defects are exposed.

## Main's already identified fixes

Remove part-parity1.08 camera transforms (lines68-69) entirely. Switches follow shot parts, not a universal four-second cadence. Replace report sin-squared90%-100%-90% zoom with identical contained full-page bounds and reading holds: annual188-278, quarter279-368, DS1257-1440, MX1633-1811, latest5673-5937. Old Evidence (line16) also enters via45px translateY and restarts at evidence-latest -> latest-result f5884; ensure the old layer cannot leak into the hold. Keep full-page context, repaired no-logo derivatives, exact audio/captions/footage/16:9/owl and original cue timing.

## P1 - identical bottleneck diagram restarts its packets

**Range:** e06 f2312-2501; seam2414->2415 (80.500s), inspect2412-2455. Lines26,54,71.

Both phases are bottleneck, but phaseStart changes7.933333->11.366667 and Feed receives t=0 again. Packet travel=min(.72-j*.075,t*.6+j*.1). Before the seam the settled packet x positions are1161.2/1126.7/1092.2/1057.7; on reset830/876/922/968. First packet jumps331.2px upstream while the same blocked result remains on screen. Full live10/11 starts2502, so the seam is exposed.

**Fix:** retain blocked packet state through both clauses using a shared mechanism clock or terminal-state carry. Separate any new cue clock. No replay of arrival solely on clause change. Proof: neighboring encoded frames and the following second show no upstream reset.

## P1 - closing comparison bar empties and refills

**Range:** e15 share6258-6317 -> payoff6318-6458; seam6318 (210.600s), inspect6315-6347. Lines24,52,71.

Both views dispatch Share. The completed gold bar (~1183px wide) becomes zero at payoff t=0, then fills again, although53.7/57.2 stays printed. This is a same-result reversal, independent of camera parity. live17 is an inset6318-6383, not a full cover.

**Fix:** reveal comparison once and retain result across payoff/inset. Keep later cues on separate clocks. Bar width should match across6317/6318 with no second empty/full cycle.

## P1 - tracked hands teleport on release/receipt

**Shop/purchase, lines18,49:** e03 f788-889; seam832->833 (27.767s), inspect827-842. Seller follows px while hand<.85, then instantly targets x1270. Direct formula evaluation: seller world x924.73 at832 becomes1270 at833 while phone continues to905.20. A345px hand jump is not release follow-through. e05 and corresponding e15 thresholds are covered by full footage; e03 is visible.

**Delivery, lines23,51:** q>.55 switches tracked and resting hand targets in one frame while the tray/slip continues moving. First threshold is phase frame27 (t=.9). Exposed seams: e03 order-in993->994 (33.133s), e07 deliver2894->2895 (96.500s), e08 order-in3134->3135 (104.500s), e10 deliver4297->4298 (143.267s). Inspect +/-6 frames. e03 deliver's threshold1069 is hidden by live04 and is not an exposed defect with preserved footage.

**Install/accept, lines34,61:** e12 f5041-5095; seam5070->5071 (169.033s), inspect5065-5077. receiver=handoff>.5 switches both hands. Direct evaluation: chip moves(1286.15,465)->(1301.52,465), technician hand jumps(1286.15,465)->(1090.5,727), buyer hand jumps(1468.5,770.1)->(1301.52,465). live15 ended5008; this is visible.

**Fix:** receiver reaches before contact, both hands meet the actual moving object, then giver releases/retracts continuously over bounded follow-through. Interpolate hand targets; preserve object action/contact/Foley times. Shared clocks alone do not fix ternary position branches. Recheck complete short handoffs, not just terminal stills.

## P1 - closing city windows flash back to their initial state

**Range:** e16 host6619-6784 / host6785-6901 / host6902-7001 / end7002-7102. Reset seams6784->6785 (226.167s),6901->6902 (230.067s),7001->7002 (233.400s). Lines35,65,71.

Opacity=j*2+i<t+2?.8:.2 uses phase-local t. Each clause darkens already lit windows then relights them in the same fixed city. Full live20 ends6736, so all three resets are exposed.

**Fix:** carry one city clock or retain lit-window state through host/host/host/end; farewell text can change independently. Inspect +/-3 frames at all three seams: no window darkens absent an intentional event.

## P1 - installed factory machines jump upward before build

**Range:** e11 button4461-4573 -> build4574-4654; seam4574 (152.467s), inspect4570-4600. Lines32,59.

Same shell and three machines remain, but button places them at y500 and build's t=0 places them at y200 before dropping to500. Each machine jumps300px upward in one frame. This is before live13 and visible. Button/tray visibility also branches at that cut.

**Fix:** retain installed positions when this is one continuous factory demonstration, or establish a motivated different construction stage with a clear scene cut. Do not silently undo installation in the same set. Unifying t alone does not fix the view=build starting-state branch.

## P2 and limits - preserve working continuity

- Test4699-4782 (line33): second gold tray appears fully opaque at t>1.1, around4733, x650/y610. Inspect4729-4738 for an avoidable in-place pop; a continuous entry could help. It represents a new item, so this is not a proven same-item reset.
- art.tsx lerp eases its argument; many callers already pass eased go(). Double shaping is continuous and does not itself create pops. Do not replace helpers or add springs globally: contact timing may change.
- Sequence key=shot.id remounts (line72), but parent phaseT stays continuous within a phase. Remount alone does not restart deterministic SVG motion. OffthreadVideo playback can restart on remount; current split e15 shop media is fully hidden by preserved full footage6459-6618. No exposed media restart is established here. Keep external footage on its original frame clock.
- e08 shortage/three-deliveries/waiting/price-power already carries time relative to shortage (line55). Preserve it; third tray is still finishing at3238. Money base/raise/result and Install accept/settled deliberately retain endpoint values; do not classify every view change as a reset.
- Fixed owl CSS box does not establish optical anchor continuity between different sprites. No sprite geometry audit was performed; inspect pose changes in the later proof without replacing the required varied owl.

## Handoff

Priority proof targets:2415,6318; handoffs833/994/2895/3135/4298/5071; city6785/6902/7002; factory4574; report hold5884. Use neighboring frames plus complete short actions to check retained states, contact and original audio/SFX cues. Main owns source repair, verification and packaging. This source audit does not claim final encoded defects, full-film clearance or user approval. Only this MOTION-AUDIT.md was written; no render/source/media changes.
