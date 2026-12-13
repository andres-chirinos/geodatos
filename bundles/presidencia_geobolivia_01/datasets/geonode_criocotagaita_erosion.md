---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Erosión_ Bolivia"
description: "Muestra la información relevante de zonas bajo riesgo en la cuenca, en el marco del Plan Director de la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_erosion/metadata.json"
    title: "Metadatos de geonode:criocotagaita_erosion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_erosion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Erosión_ Bolivia"
    alt_label:
      - "geonode:criocotagaita_erosion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 382857
      sha256: "a23fc8ffcabd0d016da8ef34a7f96d0ce4ddb364c2fdd1ca1a4624031bf4980a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 869428
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 166900
      sha256: "917d44e5cfbcfed41e22ba8172068792deedeae447eb62dbd7ad51b5afb9798b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_erosion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_erosion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_erosion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370477, -21.375014, -65.415501, -20.294419]
---

# Plan Director Cuenca Río Cotagaita - Erosión_ Bolivia

Muestra la información relevante de zonas bajo riesgo en la cuenca, en el marco del Plan Director de la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criocotagaita_erosion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-66.370477, -21.375014, -65.415501, -20.294419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_erosion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_erosion`).
[^metadata]: Metadatos de geonode:criocotagaita_erosion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_erosion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_erosion/datapackage.json`).
