# PID-LAND — Information Representation Engine

<p align="center">
  <img src="images/PIDLAND-welcome.png">
</p>

> PID-LAND represents the visible layer of a FAIR Digital Object-Oriented Data Center (FDO-ODC):
>
> an ecosystem where Persistent Identifiers resolve FAIR Digital Objects into machine-actionable information services rather than simply locating digital resources.

## Overview

PID-LAND is an **Information Representation Engine** that transforms Persistent Identifier resolution into the materialization of **context-aware representations** of FAIR Digital Objects.

Rather than simply locating digital resources, PID-LAND provides machine-actionable access to multiple coherent representations — including metadata, provenance, waveform data, documentation, citable references, and domain-specific dataset views — while preserving the identity of the underlying FAIR Digital Object.

Each representation exposes a different view of the same FAIR Digital Object.

The information remains persistent.

Representations are materialized on demand.

---

## Architecture and Developer Guide

PID-LAND is built upon **PRISM**, an Information Representation Engine
designed to separate representation execution from domain-specific knowledge.

PRISM defines the architectural model behind PID-LAND and provides
the development principles for implementing and extending its representations.

**Explore the architecture, design principles and developer guidelines:**

<p align="center">
  <a href="PRISM.md">
    <img src="images/PRISM.png" width="420">
  </a>
  <br>
  <b><a href="PRISM.md">PRISM — The FDO Representation Engine</a></b>
  <br>
  Architecture · Design Principles · Developer Guide
</p>


---

# From Resolution to Representation

Traditional PID resolution follows a resource-centric model.

```text
PID
 │
 ▼
URL
 │
 ▼
Resource
```

PID-LAND adopts a representation-centric approach.

```text
PID
 │
 ▼
FAIR Digital Object
 │
 ▼
PRISM Representation Engine
 │
 ├── Metadata
 ├── Provenance
 ├── Waveforms
 ├── Citations
 ├── Documentation
 └── Domain-specific Representations
```

A single PID.

Multiple coherent representations.

One FAIR Digital Object.

---

# The Representation Engine Approach — PRISM

PRISM builds upon the FAIR Digital Object model to explain how a FAIR Digital Object may expose multiple independent representations.

It describes how the information associated with a FAIR Digital Object remains stable while its representations evolve independently.

Within PID-LAND:

- a PID identifies a FAIR Digital Object;
- the associated information remains persistent;
- representations are materialized according to the requested context.

Representations may differ in:

- purpose;
- format;
- level of abstraction;
- delivery protocol.

The identity of the FAIR Digital Object does not change.

Only its representations evolve.

<p align="center">
  <img src="images/readme_prism.png" width="600">
</p>

<p align="center">
  <b>A PID identifies a FAIR Digital Object.</b>
</p>

<p align="center">
  <b>PRISM materializes context-aware representations of that object.</b>
</p>

---

## Resolver Architecture

### Single Resolver Endpoint

PID-LAND exposes a single, stable **public resolver endpoint**:

```text
https://hdl.handle.net/<prefix>/<pid>
```

The PID (`<prefix>/<pid>`) always identifies the same FAIR Digital Object.

It does not encode:

- file paths;
- storage locations;
- backend services;
- access protocols;
- representation formats.

### Public and Project Endpoints

While `hdl.handle.net` (or another global resolver) provides a universal public entry point, the actual data and services are hosted on the project infrastructure through a project-specific resolver endpoint (e.g. `https://my-resolver.net`).

When a user resolves a PID through the global resolver, the Handle System redirects the request to the project-specific endpoint:

```text
User
  |
  v
https://hdl.handle.net/<prefix>/<pid>
  |
  | redirect
  v
PID-LAND — project resolver
  |
  v
https://my-resolver.net/<prefix>/<pid>
```

This approach ensures that:

- the PID remains persistent and stable;
- underlying storage, services, and protocols can change without breaking the PID;
- users access the FAIR Digital Object without needing to know internal infrastructure details.

---

### Information-Centric Design Rationale

Traditional data services often adopt a **system-centric** approach, where identifiers are tightly coupled to specific services, storage locations, or representations. This typically leads to:

- different URLs for data, metadata, and provenance;
- fragmentation of identifiers;
- reduced long-term persistence and interoperability.

PID-LAND deliberately follows an **information-centric approach**, where the PID is the stable reference and systems and services are interchangeable.

Representations can evolve independently of:

- storage backends;
- file paths;
- software components;
- representation formats.

This design aligns with established PID infrastructures, such as Handle and DOI, and extends their use towards FAIR Digital Objects and information services.

---

## Resolver Contract and Representations

PID-LAND implements a clear **resolver contract**: different representations are obtained by specifying the requested view through the `urlappend` parameter.

| Resolution request | Resulting representation |
|---|---|
| `<prefix>/<pid>` | Latest waveform dataset (miniSEED) |
| `<prefix>/<pid>?urlappend=?q=metadata` | WF-Handle metadata (JSON-LD) |
| `<prefix>/<pid>?urlappend=?q=provenance` | WF-Provenance record (JSON-LD) |
| `<prefix>/<pid>?urlappend=?q=document` | Human-readable data description (JSON) |
| `<prefix>/<pid>?urlappend=?q=version=n` | N historical waveform version (miniSEED) |
| `<prefix>/<pid>?urlappend=?q=version=0/start/.../end/...` | Time-window extraction from a historical version |
| `<prefix>/wf-search?urlappend=?q=...` | Aggregated dataset (WF-Manifest, RO-Crate JSON-LD) |
| `<prefix>/wf-select?urlappend=?q=...` | Deterministic dataset (WF-Manifest, RO-Crate JSON-LD) |

All views are resolved through the same PID-LAND infrastructure, ensuring semantic coherence between data, metadata, provenance, and derived dataset representations.

### View Selection via `urlappend`

All representations — static or query-derived — are selected using the same resolution mechanism:

```text
<prefix>/<pid>?urlappend=?q=<view>
```

Supported views include:

- `metadata` → WF-Handle metadata;
- `provenance` → WF-Provenance record;
- `document` → human-readable data description;
- `version=<n>` → a specific historical version;
- `wf-search` → deterministic spatial and temporal dataset selection;
- `wf-select` → deterministic seismic network and stations selection.

The default resolution of a waveform PID returns the latest dataset state.

A specific historical version is selected explicitly using its version number. Version numbering starts at zero: `version=0` identifies the first historical version, not the latest one.

A time-window extraction can be requested by adding `start` and `end` parameters to a specific version request.

This uniform contract keeps identifier semantics stable while allowing representations to evolve.

---

# Seismological Use Case

The seismological use case provides a practical example of how PID-LAND operates.

## WF-Handle: What the Data Is

**WF-Handle** is a JSON Schema designed to describe information-centric metadata for waveform digital objects.

WF-Handle focuses on **what the data is**, while the complementary WF-Provenance schema describes **how the data was produced**.

Repository: https://github.com/INGV/wf-handle

### Example

```text
https://hdl.handle.net/11099/be9b7af6-f71f-11ee-aae9-0242ac120004?urlappend=?q=metadata
```

---

## WF-Provenance: How the Data Was Generated

**WF-Provenance** is a JSON Schema designed to describe workflow-level provenance information for waveform digital objects.

The schema supports public use, automatic validation, and long-term traceability of waveform digital objects.

Repository: https://github.com/INGV/wf-provenance

### Example

```text
https://hdl.handle.net/11099/be9b7af6-f71f-11ee-aae9-0242ac120004?urlappend=?q=provenance
```

---

## Data: Binary Payload

In the seismological domain, the data component typically consists of timestamped ground-motion samples stored in **miniSEED (mSEED)** format, a widely recognized standard within the International Federation of Digital Seismograph Networks (FDSN).

The default resolution returns the latest waveform dataset associated with the PID.

### Example

```text
https://hdl.handle.net/11099/be9b7af6-f71f-11ee-aae9-0242ac120004
```

---

## Document: Human-Readable Data Description

PID-LAND also provides a human-readable description of the identified data object.

For the current seismological implementation, this representation describes the waveform data and its distribution characteristics.

### Example

```text
https://hdl.handle.net/11099/be9b7af6-f71f-11ee-aae9-0242ac120004?urlappend=?q=document
```

---

# Special PIDs: Queries as Persistent Objects

PID-LAND introduces the concept of **Special PIDs**, extending persistent identification beyond static datasets.

A Special PID identifies a **query-defined dataset**, rather than a pre-existing stored object.

In this model:

- the selection logic defines the object;
- the PID identifies that logic;
- resolution materializes a dataset representation.

> **The query itself becomes a persistent, citable object.**

Special PIDs are not simply API calls. They are persistent identifiers whose resolution produces a dataset derived from well-defined selection criteria.

## Conceptual Model of a Special PID

A Special PID:

- represents a stable conceptual dataset;
- resolves through the same PID-LAND infrastructure;
- produces a materialized dataset representation;
- maintains explicit links to WF-Handle metadata and WF-Provenance records;
- remains machine-actionable and suitable for FAIR data workflows.

Although resolution is dynamic, the identified object is conceptually stable.

### Temporal Reproducibility: `asof`

The `asof` parameter allows a Special PID to reconstruct the state of datasets valid at a specific point in time.

By specifying an `asof` date, the resolver evaluates the selection criteria against the historical state of the available waveform objects.

This makes it possible to reproduce a dataset selection even when the underlying data holdings evolve over time.

The `asof` parameter is used by WF-Search and WF-Select.

---

## WF-Manifest: Materialized Dataset Views

When a Special PID is resolved, PID-LAND generates a **WF-Manifest**, a structured dataset representation encoded as an **RO-Crate JSON-LD** document.

The WF-Manifest:

- represents the output of a query-defined conceptual object;
- aggregates waveform files as `MediaObject` entities;
- links each file to its metadata and provenance;
- provides a machine-actionable description of the resulting dataset.

WF-Manifest is not a separate service, but the natural consequence of resolving a Special PID.

Repository: https://github.com/INGV/wf-manifest

---

# Machine-Actionable by Design

PID-LAND provides structured representations suitable for both human and machine consumption.

Depending on the requested representation, resolver outputs include:

- **WF-Handle metadata** — JSON-LD;
- **WF-Provenance records** — JSON-LD;
- **WF-Manifest** — RO-Crate JSON-LD;
- **Document** — JSON;
- **Waveform data** — miniSEED binary.

Metadata and dataset representations are validated using JSON Schema and, where applicable, constrained using SHACL.

This approach supports structural validation, semantic consistency, and automated integration into scientific workflows.

---

# Examples

## WF-Search: Spatial and Temporal Selection

WF-Search identifies waveform objects according to spatial and temporal criteria.

The query can specify a geographical area through latitude, longitude, and radius, together with a time interval and an optional historical reference date.

### Example

```text
https://hdl.handle.net/11099/wf-search?urlappend=?q=/lat/40.7867/lon/15.9427/rad/10/start/2024-04-09T12:00:00/end/2024-04-10T12:30:00/asof/2025-01-01
```

The resolver produces an aggregated RO-Crate manifest describing the matching waveform objects.

Typical use cases include regional discovery, event-based analysis, and automated data packaging.

---

## WF-Select: Deterministic Waveform Selection

WF-Select identifies waveform objects according to explicit FDSN-style selection criteria.

The query supports network, station, location, channel, and time interval parameters.

### Example

```text
https://hdl.handle.net/11099/wf-select?urlappend=?q=/net/IV/sta/ACER/loc/*/cha/HNE/start/2024-04-08T12:00:00/end/2024-04-10T12:30:00/asof/2025-01-01
```

The resolver produces a deterministic dataset view, suitable for reproducible scientific workflows.

### Wildcard Selection

WF-Select supports controlled wildcard matching:

- `?` matches exactly one character;
- up to two `?` wildcards are allowed in station and channel patterns;
- `*` is not allowed in network or station identifiers;
- channel `*` matches any three-character alphanumeric channel code;
- location `*` matches any location code, including an empty location code;
- an empty location value explicitly selects records with no location code.

These rules provide flexible selection while preserving deterministic matching semantics.

---

## Independent FAIRness Assessment

PID-LAND objects can be evaluated using the F-UJI Automated FAIR Data Assessment Tool.

Assessment tool: https://www.f-uji.net/?action=test

Copy one of the example PIDs above and paste it into the **Research Data Object (URL/PID)** field.

Rather than emphasizing the numerical FAIRness score itself, this assessment demonstrates that Persistent Identifiers within PID-LAND act as machine-actionable entry points to an information ecosystem whose FAIR characteristics can be evaluated by an independent assessment framework.

---

# Technical Information

PID-LAND demonstrates how Persistent Identifiers can become stable entry points to FAIR Digital Objects rather than to individual resources.

By separating FAIR Digital Objects from their possible representations, the same object can be materialized through multiple coherent views while remaining independent of storage systems, software components, transport protocols, and evolving technologies.

---

# Internal Architecture

PID-LAND is powered by **[PRISM](PRISM.md)**, an Information Representation Engine that separates representation execution from domain-specific knowledge.

PRISM organizes its internal architecture around four main concepts:

### PRISM — Representation Engine

PRISM is the central execution and dispatching component. It receives representation requests and routes them to the appropriate domain-specific environment.

### Palette — Domain-Specific Representation Environment

A Palette defines the domain-specific representation environment. It organizes the available Hues and reusable Modules required to implement the representations supported by a particular application domain.

### Hues — Representation Workflows

A Hue implements a representation workflow. It orchestrates the required operations and returns a structured result describing the representation to be delivered.

Hues express **what must be done** to materialize a representation, without directly handling HTTP response delivery.

### Modules — Reusable Operations

Modules implement reusable domain or infrastructure operations. They provide the functional building blocks used by Hues and can be shared across different representation workflows.

### HTTP Handler — Response Delivery

The HTTP Handler translates the structured results returned by Hues into HTTP responses. It is responsible for the communication layer, keeping HTTP-specific concerns separate from representation workflows.

The resulting architecture separates:

- representation dispatching;
- domain-specific orchestration;
- reusable operations;
- HTTP response delivery.

The complete architectural design is described in:

- [**PRISM.md**](PRISM.md) — Representation Engine Architecture
- [**BICYCLE.md**](https://github.com/INGV/rum-framework/blob/main/BICYCLE.md) — Design Philosophy

---
## Installation and Deployment


For installation instructions, repository setup, Docker configuration and deployment procedures, see the [PID-LAND Installation and Deployment Guide](INSTALL.md).

---

# Final Principle

FAIR Digital Objects are intended to remain persistent while technologies continue to evolve.

Information is the long-lived asset. Technology is only its current vehicle.

> **Technology changes.**
>
> **Information continues the journey.**