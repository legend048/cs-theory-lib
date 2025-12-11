import graphviz
from typing import List, Tuple

class PDAVisualizer:
    def __init__(self, name: str = "PDA_Artifact"):
        self.dot = graphviz.Digraph(name, comment='Pushdown Automaton')
        self.dot.attr(rankdir='LR')  # Left to Right layout
        
    def add_state(self, name: str, is_start: bool = False, is_final: bool = False):
        """Adds a state to the diagram with appropriate styling."""
        shape = 'doublecircle' if is_final else 'circle'
        
        if is_start:
            # Create a hidden pointer node for the start state
            self.dot.node('start_ptr', '', shape='none', width='0', height='0')
            self.dot.edge('start_ptr', name)
            
        self.dot.node(name, name, shape=shape)

    def add_transition(self, src: str, dest: str, input_char: str, pop_char: str, push_char: str):
        """
        Adds a transition edge: input, pop -> push
        E.g., "a, Z -> AZ"
        """
        label = f"{input_char}, {pop_char} → {push_char}"
        self.dot.edge(src, dest, label=label)

    def render(self, output_name: str = "pda_output"):
        """Renders the graph to a PNG file."""
        try:
            path = self.dot.render(output_name, format='png', cleanup=True)
            print(f"PDA Diagram generated: {path}")
        except Exception as e:
            print(f"Error rendering Graphviz: {e}")
            print("Ensure Graphviz is installed on your system PATH.")

# Example Usage helper
def demo_palindrome_pda():
    """Creates a PDA for even-length palindromes (ww^R)."""
    pda = PDAVisualizer("Palindrome_PDA")
    
    pda.add_state("q0", is_start=True)
    pda.add_state("q1")
    pda.add_state("q2", is_final=True)
    
    # Transitions
    pda.add_transition("q0", "q0", "a", "Z", "aZ") # Push a
    pda.add_transition("q0", "q0", "b", "Z", "bZ") # Push b
    pda.add_transition("q0", "q1", "ε", "Z", "Z")  # Non-deterministic guess middle
    pda.add_transition("q1", "q1", "a", "a", "ε")  # Match a
    pda.add_transition("q1", "q1", "b", "b", "ε")  # Match b
    pda.add_transition("q1", "q2", "ε", "Z", "Z")  # Accept empty stack
    
    pda.render("palindrome_pda")