# Invoice-label final recheck

**Closed: no remaining invoice-label blocker observed in this narrow sampled scope.** Prior causal findings remain closed per critic-recheck.md. This is not aesthetic or user approval.

- **s15 local6.000s, frame180:** actual1152×648 pixels show `KỲ SAU / MỚI TRẢ` fully contained on the red backing, approximately x280–380,y339–385. No outer white letters disappear onto the white invoice. Checked the same frame at360px width; both lines remain contained and distinguishable as supporting text.
- **s20 local14.500s, frame435:** actual pixels show `ĐẾN HẠN / HÔM NAY` fully contained on the red backing, approximately x797–898,y261–309. The360px reduction retains the complete two-line label. No requirement to enlarge supporting text to headline size.
- **Travel edges:** inspected s15 at4.7,4.9,5.1,5.4,6.0,6.5,6.8s and s20 at11.5,11.8,12.2,12.8,13.5,14.5,15.9s. No label/backing overflow, frame-edge clipping or intervening occlusion was visible in those samples. The early s15 fade is an entrance, not clipped lettering.

Reviewed current MP4 SHA256s:

- proof-s15.mp4: `6f7749f4346cf0134509a68b0f80262ebe072dec677ebaa96a11d65a49af4bfd`
- proof-s20.mp4: `040dd59bf3bbd214c31264b64cfe7b05af0c030658a715134754f0d58bd83139`

Evidence was independently extracted from those MP4s, not inferred from source or font-width checks. Native stills,360px reductions and travel sheets are in temporary directory `C:/Users/tyranno/AppData/Local/Temp/r08-invoice-final-3xs4ou39/`.

Limits: selected-frame inspection only; no continuous AV review, every-frame travel certification, s12 review or master QA. Only this report was written. **The specifically identified invoice-label P1 is closed; no further invoice correction requested before main proceeds with its master workflow.**
