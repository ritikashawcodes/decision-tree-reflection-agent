from agent import ReflectionAgent
import os

current_dir = os.path.dirname(__file__)
tree_path = os.path.join(current_dir, "..", "tree", "reflection-tree.tsv")

agent = ReflectionAgent(tree_path)
agent.run()