# NxN Puzzle Cube Solver

50-hour self-inflicted term project from hell. Look upon my folly and weep. (joke)

Generalized solution engine for 2x2 and 3x3 puzzle cubes. Support for arbitrary sizes will be added once I somehow gaslight myself into working on this again.

## Primary use cases

- **Building understanding of permutation puzzles**: All steps can be separated into up to two sublevels of fineness, and no black-box approaches are used. Extensive notes are provided on the underlying theory (`notes.ipynb`).
- **Large cubes**: Once arbitrary size support is added, this will be a decent option for cleaning up larger cubes.

## Use cases to avoid
- **Fast or casual solves:** The emphasis on solution transparency means that this solver is going to take the long way around in pretty much all cases. In particular, it will often be overly cautious in preserving the positions of unsolved pieces.

## How to use

The library root exposes the following interfaces:

- `generate_solution(faces, fineness=0, noisy=False)`: Generates a solution for the given set of `faces`, a list of six NxN list-based matrices. `fineness` can be set as high as 2 and will increase the level of nesting used to delineate sequence steps. If `noisy` is set, the function will print to the console each time it begins a new step.
- `rotate_cube(faces, seq)`: Mutator function on `faces`. Applies the sequence of moves provided by `seq` to the cube.
- `faces_to_string(faces)`: Pretty-print formatter for `faces`.
- `print_faces(faces)`: Alias for `print(faces_to_string(faces))`.
- `gen_solved_NxN(n)`: Generates a `faces` array wherein all faces are solved.
- `gen_checkerboard_NxN(n)`: Generates a `faces` array in a checkerboard pattern. If `n` is even, then the top and bottom face will not be checkerboarded, as a full checkerboard would be an illegal state.
- `optimize_sequence(seq)`: Applies a light optimization pass to `seq`. Back-to-back rotations that cancel each other out are removed, and repetitions of >2 of the same rotation are removed or reduced into complements as appropriate.