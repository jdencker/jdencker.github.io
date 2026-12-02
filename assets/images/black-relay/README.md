# Black Relay detection architecture drafts

Two static D2 diagrams, based on local black-relay-2026 main at 44f39cc. These depict documented architecture, not verified field outcomes. Public-release review remains pending. No website files were modified.

- detection-overview: sensing subsystems, central processing, and operator outputs.
- central-server: central service data paths. All paths use grayscale orthogonal connectors; dashed connections show stream configuration or a planned consumer. The TAK bridge is future work.

The physical bridge can run on a separate host or on the central server; its placement outside the server in this diagram represents its publisher role, not a fixed deployment requirement. The overview groups it with the physical subsystem for clarity.

Supporting infrastructure omitted from the data-flow diagram: container registry, device secrets store, RF bootstrap, NTP/chrony, and network guard. RF-to-camera cue delivery and management paths are also omitted; cues are shown at their broker publication point only. Remote access and WAN transport are outside scope. Do not interpret operator outputs as a claim of a completed unified UI.

Sources: detection/FUSION-ARCHITECTURE.md, detection/README.md, detection/rf-subsystem/README.md, RF analytics CLI, and repo-root compose.yaml.

D2 v0.9.0 with ELK layout. Updated styling uses larger rectangular nodes, centered labels, neutral fills, and square connector bends. Rebuild with:

    d2 --center detection-overview.d2 --center detection-overview.svg
    d2 --center central-server.d2 --center central-server.svg

Replace the output extension with .png for raster previews. SVGs are static and can be embedded as images without a client-side diagram library.

## Overview routing adjustment

The overview uses a three-column D2 grid to keep section midpoints aligned. After rendering its SVG, run `python3 route-overview.py` to apply the fixed right-angle connector routes and move their labels. These coordinates depend on the current overview dimensions; revise the route table if node geometry changes. The central-server diagram remains a direct D2 export with narrower 340/370-pixel boxes.

The current overview uses direct straight connectors from the D2 grid. Do not run route-overview.py for the current design; that helper is retained only for the optional right-angle variant.
