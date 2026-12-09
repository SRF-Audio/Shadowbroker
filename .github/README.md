<p align="center">
  <img src="../frontend/public/brand/sb-mark.webp" alt="ShadowBroker logo" width="96" />
</p>

<h1 align="center">ShadowBroker-C2</h1>

<p align="center"><strong>A fork of ShadowBroker with air command and control ergonomics, and a Kubernetes-first deployment story.</strong></p>

---

## Thank you, BigBodyCobain

ShadowBroker is the work of [BigBodyCobain](https://github.com/BigBodyCobain) and its contributors. The map, the data feeds, the mesh and radio tooling, and the agent channel all come from [BigBodyCobain/Shadowbroker](https://github.com/BigBodyCobain/Shadowbroker). This fork exists because that project is good enough to be worth building on. Thank you for publishing it in the open under AGPL-3.0.

## Why this fork exists

This fork focuses on quality of life improvements to ShadowBroker from the perspective of real world tactical and operational-level command, control, communications, computers, intelligence, surveillance, and reconnaissance (C4ISR) platforms. The repo maintainer is a former [weapons director](https://en.wikipedia.org/wiki/Weapons_Director_Badge) that has used a variety of geospatial tool features that enhance what ShadowBroker already does.

In practice that means two areas of work:

1. **Quality-of-life improvements drawn from real C2 platforms.** Small, practical interaction and display changes that make the picture faster to read and act on.
2. **Architectural improvements.** Kubernetes and Helm as the primary deployment path, plus the tooling to build, lint and verify changes consistently.

It is a personal project. It is not affiliated with or endorsed by the upstream project.

## Features that differ from ShadowBroker

- **Scale bar** remembers the distance unit you chose.
- **Meshtastic chat** keeps the text box when you reply directly.
- **Pinned popups and the AI Intel panel** allow text selection and copying.

## Roadmap

These are plans, not features. None of them exist yet.

- Hover quick-view on tracks, in the style of C2 hover tooltips
- Primary and secondary track selection, with a swappable measurement line showing bearing and range to the target, units selectable with nautical miles and knots as the default
- Velocity vectors
- Reference point and bullseye-relative readouts
- Better responsiveness when clicking on a crowded map
- A Helm chart and deployment flow that is the main supported path
- Data source: ICAO codes
- Data source: airspace charts, air navaids, air routes and MOAs, where available
- Data source: public NGA data feeds and other geospatial government sources
- Maritime charts

Where it makes sense, bug fixes will be offered back to upstream first.

## For everything else, go upstream

If your question is not about the changes above, please use the upstream project. That includes setup help, data sources and API keys, general feature requests, bug reports that also reproduce upstream, the website, and the community.

- Project: [BigBodyCobain/Shadowbroker](https://github.com/BigBodyCobain/Shadowbroker)
- Website: [shadowbroker.dev](https://shadowbroker.dev)
- Discord: [join the server](https://discord.gg/hTWprYS6gC)
- Discussions: [upstream forum](https://github.com/BigBodyCobain/Shadowbroker/discussions)
- Issues: [upstream issues](https://github.com/BigBodyCobain/Shadowbroker/issues)

The full upstream documentation is the [README.md](../README.md) at the root of this repository. It is kept as it arrives from upstream, so it describes ShadowBroker as a whole and does not describe this fork's changes.

Issues here are welcome only for things specific to this fork's changes.

## License

AGPL-3.0, the same as upstream. See [LICENSE](../LICENSE).
