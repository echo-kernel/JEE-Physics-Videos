import unittest

from engine.voice.discovery import (
    Edge,
    Operator,
    Program,
    StructuralConstraints,
    counterfactual_step,
    enumerate_edits,
    minimal_program,
    structural_score,
)


class VoiceDiscoverySimulatorTests(unittest.TestCase):
    def test_minimal_program_is_valid(self):
        program = minimal_program()
        program.validate()
        self.assertEqual(len(program.nodes), 4)

    def test_rejects_incompatible_edge(self):
        program = minimal_program()
        broken = Program(
            program.nodes,
            (
                Edge("source", "source", 0),
                Edge("source", "shape", 0),
                Edge("shape", "out", 0),
            ),
        )
        with self.assertRaises(ValueError):
            broken.validate()

    def test_rejects_cycle(self):
        program = minimal_program()
        cyclic = Program(
            program.nodes,
            (
                Edge("clock", "source", 0),
                Edge("shape", "source", 0),
                Edge("source", "shape", 0),
                Edge("shape", "out", 0),
            ),
        )
        with self.assertRaises(ValueError):
            cyclic.validate()

    def test_edit_enumeration_is_deterministic_and_valid(self):
        program = minimal_program()
        first = enumerate_edits(program)
        second = enumerate_edits(program)
        self.assertEqual(first, second)
        self.assertTrue(first)
        for _, candidate in first:
            candidate.validate()

    def test_counterfactual_step_logs_every_candidate(self):
        program = minimal_program()
        constraints = StructuralConstraints(required_operators=(Operator.DELAY,))
        chosen, records = counterfactual_step(program, constraints)
        self.assertEqual(len(records), len(enumerate_edits(program)))
        self.assertEqual(structural_score(chosen, constraints), 0)
        self.assertEqual(sum(record.accepted for record in records), 1)

    def test_parameter_edits_stay_in_bounds(self):
        for _, candidate in enumerate_edits(minimal_program()):
            for node in candidate.nodes:
                for _, value in node.parameters:
                    self.assertGreaterEqual(value, 0.0)
                    self.assertLessEqual(value, 4.0)


if __name__ == "__main__":
    unittest.main()
