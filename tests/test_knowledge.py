from rover.environment import Environment
from rover.knowledge import RoverKnowledge
from rover.position import Position
from rover.sensing import observe


def test_knowledge_records_observed_cells() -> None:
    environment = Environment(
        width=5,
        height=4,
        obstacles=frozenset({Position(2, 1)}),
    )
    observation = observe(Position(1, 1), environment)
    knowledge = RoverKnowledge()

    knowledge.update(observation)

    assert knowledge.is_traversable(Position(1, 2)) is True
    assert knowledge.is_traversable(Position(2, 1)) is False
    assert knowledge.is_traversable(Position(3, 1)) is None


def test_knowledge_updates_reobserved_cells() -> None:
    environment = Environment(width=3, height=3)
    knowledge = RoverKnowledge()

    knowledge.update(observe(Position(1, 1), environment))

    assert knowledge.is_known(Position(2, 1))
    assert knowledge.is_traversable(Position(2, 1)) is True
