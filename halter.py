"""CadQuery model for a neck-opening holder.

Builds a circular holder with a tapered inner loft, a spacer, and a countersunk
hole, then provides a simple CLI entry point that previews and exports the part.
"""

from cadquery import cq, exporters

from ocp_vscode import show_object


SPACER_HEIGHT: float = 4.5
SPACER_WIDTH: float = 5.0

HEAD_HEIGHT: float = 2.0
HEAD_HEIGHT_INNER: float = 0.5
HEAD_DIAMETER: float = 15.0

COUNTER_DIAMETER: float = 4.0


def holder():
    """Build and return the holder solid as a CadQuery object."""
    # Create a simple holder shape using a combination of basic shapes
    result = (
        cq.Workplane("XY")
        .circle(HEAD_DIAMETER / 2)  # Base circle for the holder
        .extrude(HEAD_HEIGHT)  # Extrude to create the main body
        .faces(">Z")  # Select the top face
        .circle(HEAD_DIAMETER / 2)  # Base circle for the holder
        .workplane(offset=HEAD_HEIGHT_INNER)  # Create a new workplane on the top face
        .circle(SPACER_WIDTH / 2)  # Circle for the inner part of the holder
        .loft()  # Loft to create the tapered shape of the holder
        .faces(">Z")  # Select the top face of the holder
        .circle(SPACER_WIDTH / 2)  # Circle for the spacer
        .extrude(SPACER_HEIGHT)  # Extrude to create the spacer
        .faces("<Z")  # Select the top face of the spacer
        .workplane()  # Create a new workplane on the top face of the spacer
        .circle(COUNTER_DIAMETER / 2)  # Circle for the neck opening
        .cskHole(
            COUNTER_DIAMETER, COUNTER_DIAMETER * 2, 82
        )  # Create a countersunk hole for the neck opening
    )

    return result


if __name__ == "__main__":
    holder_model = holder()
    show_object(holder_model)

    # export the model to a file
    exporters.export(holder_model, "halter.stl")
    exporters.export(holder_model, "halter.step")
