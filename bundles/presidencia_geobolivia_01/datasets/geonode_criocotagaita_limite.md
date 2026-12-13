---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Límite Cuenca_ Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Cotagaita ubicada en el departamento de Potosí, con una superficie aproximada de 6.246, 5 Km2, a escala 1:250.000. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_limite/metadata.json"
    title: "Metadatos de geonode:criocotagaita_limite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_limite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Límite Cuenca_ Bolivia"
    alt_label:
      - "geonode:criocotagaita_limite"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118365
      sha256: "e37a7c274de4cb6eb1b73ddcbdc5f02a59f98be88fa872186d55b7b0b49e43e5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 222807
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53951
      sha256: "99597fb18876e8db95b4a4db2adbd031c9cb2ea67a930d7426eb9b0e471bc9dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_limite/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_limite/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_limite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370912, -21.375665, -65.415736, -20.295408]
---

# Plan Director Cuenca Río Cotagaita - Límite Cuenca_ Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Cotagaita ubicada en el departamento de Potosí, con una superficie aproximada de 6.246, 5 Km2, a escala 1:250.000. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criocotagaita_limite`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.370912, -21.375665, -65.415736, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_limite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_limite`).
[^metadata]: Metadatos de geonode:criocotagaita_limite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_limite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_limite/datapackage.json`).
