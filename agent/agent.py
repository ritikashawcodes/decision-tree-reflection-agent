import csv
import os
import re


class ReflectionAgent:
    def __init__(self, tree_file):
        self.nodes = {}

        # Load TSV
        with open(tree_file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter="\t")
            for row in reader:
                node = {
                    "id": row["id"],
                    "parentId": None if row["parentId"] == "null" else row["parentId"],
                    "type": row["type"],
                    "text": row["text"],
                    "options": row["options"],
                    "target": row["target"],
                    "signal": row["signal"]
                }
                self.nodes[node["id"]] = node

        # State
        self.state = {
            "answers": {},
            "signals": {}
        }

        print(f"✅ Loaded {len(self.nodes)} nodes")

    # -------------------------
    # UI HELPERS
    # -------------------------
    def print_section(self, title):
        print("\n" + "=" * 50)
        print(title)
        print("=" * 50)

    def print_text(self, text):
        print(f"\n{text}")

    # -------------------------
    # INTERPOLATION
    # -------------------------
    def interpolate(self, text):
        matches = re.findall(r"{(.*?)}", text)
        for m in matches:
            node_id, field = m.split(".")
            value = self.state["answers"].get(node_id, "")
            text = text.replace(f"{{{m}}}", value)
        return text

    # -------------------------
    # SIGNAL TRACKING
    # -------------------------
    def update_signal(self, signal):
        if not signal:
            return

        axis, value = signal.split(":")
        if axis not in self.state["signals"]:
            self.state["signals"][axis] = {}

        self.state["signals"][axis][value] = \
            self.state["signals"][axis].get(value, 0) + 1

    def get_dominant(self, axis):
        if axis not in self.state["signals"]:
            return "unknown"
        return max(self.state["signals"][axis],
                   key=self.state["signals"][axis].get)

    # -------------------------
    # DECISION LOGIC
    # -------------------------
    def parse_decision(self, rule, last_answer):
        parts = rule.split(";")

        for part in parts:
            cond, target = part.split(":")
            _, values = cond.split("=")
            values = values.split("|")

            if last_answer in values:
                return target

        return None

    # -------------------------
    # TREE NAVIGATION
    # -------------------------
    def get_child(self, parent_id):
        for node in self.nodes.values():
            if node["parentId"] == parent_id:
                return node["id"]
        return None

    # -------------------------
    # MAIN ENGINE
    # -------------------------
    def run(self):
        current_id = "START"

        while True:
            node = self.nodes[current_id]
            node_type = node["type"]
            text = self.interpolate(node.get("text", ""))

            # -------- START --------
            if node_type == "start":
                self.print_section("START")
                self.print_text(text)
                next_node = self.get_child(current_id)

            # -------- QUESTION --------
            elif node_type == "question":
                self.print_section("QUESTION")
                self.print_text(text)

                options = node["options"].split("|")

                for i, opt in enumerate(options, 1):
                    print(f"{i}. {opt}")

                print("\nSelect one option:")

                while True:
                    try:
                        choice = int(input("> ")) - 1
                        if 0 <= choice < len(options):
                            break
                    except:
                        pass
                    print("Invalid input. Try again.")

                answer = options[choice]

                self.state["answers"][current_id] = answer
                self.update_signal(node.get("signal"))

                next_node = self.get_child(current_id)

            # -------- DECISION --------
            elif node_type == "decision":
                parent_q = node["parentId"]
                last_answer = self.state["answers"][parent_q]

                next_node = self.parse_decision(
                    node["options"], last_answer
                )

            # -------- REFLECTION --------
            elif node_type == "reflection":
                self.print_section("REFLECTION")
                self.print_text(text)

                self.update_signal(node.get("signal"))

                input("\nPress Enter to continue...")

                next_node = self.get_child(current_id)

            # -------- BRIDGE --------
            elif node_type == "bridge":
                self.print_section("TRANSITION")
                self.print_text(text)

                next_node = node["target"] or self.get_child(current_id)

            # -------- SUMMARY --------
            elif node_type == "summary":
                self.print_section("SUMMARY")

                axis1 = self.get_dominant("axis1")
                axis2 = self.get_dominant("axis2")
                axis3 = self.get_dominant("axis3")

                print("\nYou showed:")
                print(f"- Agency (Axis 1): {axis1}")
                print(f"- Orientation (Axis 2): {axis2}")
                print(f"- Radius (Axis 3): {axis3}")

                print("\n" + text)

                next_node = self.get_child(current_id)

            # -------- END --------
            elif node_type == "end":
                self.print_section("END")
                self.print_text(text)
                break

            current_id = next_node


# -------------------------
# RUN
# -------------------------
if __name__ == "__main__":
    current_dir = os.path.dirname(__file__)
    tree_path = os.path.join(current_dir, "..", "tree", "reflection-tree.tsv")

    agent = ReflectionAgent(tree_path)
    agent.run()