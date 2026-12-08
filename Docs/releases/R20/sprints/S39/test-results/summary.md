# S39 summary (R20, EPIC-API-04: the presence gate)

Written for: the project team and the owner.

**Built (8 of 8 tasks):** the gate rules (height and size, centre zone, head angles, foreground face), the gate service that applies them in order, the frame analysis over two new ports (face detector, head pose), the model-failure refusal, the guidance hints, and the limits port.

**Results:** back end 2055 passed, 4 xfailed, 0 failed (+26). All gates pass.

**Working values added (HLD Appendix E):** centre offset is the larger of the sideways and up-down distance of the face centre from the frame centre, in percent of the frame width or height; the largest face decides; a face below detector confidence 0.72 is not counted; rules run in the order height, centre, head angles, second face.
