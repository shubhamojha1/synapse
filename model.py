from enum import Enum

class TaskStage(Enum):
    """Represents the stage of task execution."""
    PLANNING = "planning"
    EXECUTION = "execution"
    VALIDATION = "validation"
    SYNTHESIS = "synthesis"

class AgentRole(Enum):
    """Represents different agent roles in the system."""
    PLANNER = "planner"
    RESEARCHER = "researcher"
    ANALYST = "analyst"
    VALIDATOR = "validator"
    SYNTHESIZER = "synthesizer"
    CUSTOM = "custom"