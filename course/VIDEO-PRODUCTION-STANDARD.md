# CurioMotion Explains — Classroom Teaching and 1080p Production Standard

This permanent standard applies to every new CurioMotion Explains JEE Physics lesson. Teaching style: classroom-first digital board with a visible teaching cursor, progressive handwriting and explanatory diagrams. Delivery target: 1920×1080 Full HD at 30 FPS. This is a production contract, not a claim that an unrendered video has passed quality review.

## 1. Teacher-led cursor and live writing

Use `scenes/teaching_tools.py` in each new Manim lesson:

```python
from scenes.teaching_tools import TeachingToolsMixin

class NewLesson(TeachingToolsMixin, Scene):
    def construct(self):
        formula = MathTex(r"v = \frac{dx}{dt}")
        self.write_step(formula, run_time=1.5)
        self.point_at(formula)
        self.hide_cursor()
```

Required teaching behaviour:
- A visible cursor/stylus follows the explanation, not random decorative movement.
- Point to the exact symbol, axis, vector, graph segment, diagram object or algebraic step being discussed.
- Write equations one line/step at a time; move the cursor as the writing appears.
- Trace trajectories, vectors, slopes, tangent lines, graph areas and moving objects.
- Pause on important results and visually highlight them.
- Cursor movement must be smooth and deliberate; hide it during full-screen visual demonstrations when it would distract.

## 2. Diagram and graph policy

- Draw a diagram whenever spatial relationships, directions, forces, paths, frames, vectors or geometry matter.
- Label axes, origin, positive direction, units, initial/final states and relevant angles.
- Animate physical movement before presenting the corresponding equation where that improves intuition.
- For graphs, animate axes, plot, cursor tracing, tangent/slope or shaded signed area in the order explained.
- Never use a graph as decoration: explain what each axis, slope, area and sign means.
- Keep one main idea on screen at a time. Avoid dense slides and tiny labels.

## 3. Explanation and pacing

- Use Ryan Piper voice consistently.
- Explain from intuition to definition, assumptions, derivation, examples and exam application.
- Do not skip algebra steps in a derivation or jump to a formula without explaining its conditions.
- Include foundation, JEE Main and (where appropriate) JEE Advanced difficulty.
- Keep each focused teaching lesson around 10–15 minutes. Split genuinely large topics rather than rushing.
- Use a clean digital-classroom layout: dark navy teaching board, high-contrast handwriting, consistent typography, clear section headings and restrained transitions. Prioritize explanation over cinematic effects; do not add decorative 3D scenes unless they directly clarify the physics.
- Review on a phone-sized frame: no clipping, overlap, unreadable text or equation overflow.

## 4. Actual JEE Main PYQ sourcing

Use the following source order:
1. **NTA official paper and final answer key** as the authority for exact wording, diagrams, shift, question and correct answer.
2. **Career360** for shift-wise paper discovery and PDFs: https://engineering.careers360.com/articles/jee-main-2026-question-paper
3. **ALLEN** for shift-wise paper/solution cross-checks and expert solution comparison:
   - January 2026: https://allen.in/jee-main/january-2026-question-paper-with-solutions
   - April 2026: https://allen.in/jee-main/april-2026-answer-key-and-solutions
   - Previous-year papers: https://allen.in/jee-main/previous-year-papers
4. **NTA documents**: https://jeemain.nta.nic.in/documents/

Career360 and ALLEN are discovery/cross-check sources, not substitutes for official verification. Some coaching pages may label early solutions as memory-based; do not treat a memory-based reconstruction as an exact official paper unless it is checked against the released paper.

For every selected PYQ, create a source record containing:
- exam: JEE Main;
- year, session, date and shift;
- subject and question number/reference;
- exact source page/PDF and page number;
- question text and diagram transcription checked against the paper;
- official final answer key / accepted answer;
- concept tags (for example: position-time graph, relative velocity, projectile motion);
- independent solution and unit/sign check;
- any correction or ambiguity noted.

Do not fabricate, paraphrase inaccurately, combine two questions, or claim a question is a PYQ without the source record. If an exact source or answer cannot be verified, label it as an original practice question instead.

## 5. PYQ teaching segment

After the relevant concept has been taught:
1. Show the question with its exam/date/shift attribution.
2. Give viewers a short pause to attempt it.
3. Identify the tested concept and the useful diagram/reference frame.
4. Solve step by step with cursor-led writing and animated diagram/graph.
5. Explain why the other options are wrong when useful.
6. Check units, signs and limiting cases.
7. Finish with the key shortcut/lesson and a source note.

Use Career360 and ALLEN to discover and cross-check questions, then verify with the official NTA paper and final answer key. Do not copy a coaching institute's solution narration or presentation; create an independent explanation.

## 6. Full HD export standard

- Render at 1920×1080 (16:9), 30 FPS, H.264 MP4 with AAC audio.
- Keep equations and labels inside safe margins and readable on a phone.
- Run an automated `ffprobe` check for 1920×1080 dimensions and 30 FPS before an artifact is accepted.

## 7. Quality gate before upload

A video is not release-ready until:
- the full narration has been listened to;
- every equation, sign, unit, graph, diagram and answer has been checked;
- every claimed PYQ has a complete source record;
- cursor movement follows the spoken explanation;
- the complete video has been reviewed for mobile readability and pacing;
- thumbnail, title, description and playlist have been checked.

The quality gate must run before any automated upload step. A failed check must stop the workflow. Do not start a render or upload merely because this standard or its workflow files were edited; only a later explicit workflow run or a configured matching automation event may start production.
