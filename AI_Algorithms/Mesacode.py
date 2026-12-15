from mesa import Agent, Model
from mesa.time import RandomActivation
from PIL import Image
import random

class ImageProcessingAgent(Agent):
    def __init__(self, unique_id, model, task_type):
        super().__init__(unique_id, model)
        self.task_type = task_type

    def step(self):
        # Perform different tasks based on the agent's type
        if self.task_type == 'deduplication':
            self.deduplicate_images()
        elif self.task_type == 'quality_analysis':
            self.analyze_image_quality()
        elif self.task_type == 'classification':
            self.classify_images()

    def deduplicate_images(self):
        # Simulate deduplication by checking image size or simple comparison
        print(f"Agent {self.unique_id} is deduplicating images...")

    def analyze_image_quality(self):
        # Simulate image quality analysis (e.g., checking resolution)
        print(f"Agent {self.unique_id} is analyzing image quality...")

    def classify_images(self):
        # Simulate image classification (e.g., tagging image categories)
        print(f"Agent {self.unique_id} is classifying images...")


class ImageProcessingModel(Model):
    def __init__(self, num_agents):
        self.num_agents = num_agents
        self.schedule = RandomActivation(self)

        # Create agents with different task types
        task_types = ['deduplication', 'quality_analysis', 'classification']
        for i in range(self.num_agents):
            task_type = random.choice(task_types)
            agent = ImageProcessingAgent(i, self, task_type)
            self.schedule.add(agent)

    def step(self):
        """Advance the model by one step."""
        self.schedule.step()


# Run the model
if __name__ == "__main__":
    num_agents = 3  # Number of agents in the simulation
    model = ImageProcessingModel(num_agents)

    for i in range(5):  # Run the model for 5 steps
        print(f"Step {i + 1}")
        model.step()
        print("-" * 30)
