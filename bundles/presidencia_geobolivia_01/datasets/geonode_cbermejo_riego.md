---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Proyectos de Riego_ Bolivia"
description: "El mapa muestra proyectos de Riego en la Cuenca del Río Bermejo del Departamento de Tarija, datos del Viceministerio de Agua Potable y Saneamiento Básico, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_riego/metadata.json"
    title: "Metadatos de geonode:cbermejo_riego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_riego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Proyectos de Riego_ Bolivia"
    alt_label:
      - "geonode:cbermejo_riego"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10003
      sha256: "4a49336bbac262cf6343e080c652e96273a3c12cd6181a3fcb28adf983b2cd6c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23859
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26729
      sha256: "c71b86adc98a2e664ac32e29a99d4e03c1c70576ccf158740060272db6f802ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_riego/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_riego/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_riego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.927958, -22.705939, -63.875284, -21.371348]
---

# Plan Director Cuenca Río Bermejo - Proyectos de Riego_ Bolivia

El mapa muestra  proyectos de Riego en la Cuenca del Río Bermejo del Departamento de Tarija, datos del Viceministerio de Agua Potable y Saneamiento Básico, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_riego`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-64.927958, -22.705939, -63.875284, -21.371348]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_riego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_riego`).
[^metadata]: Metadatos de geonode:cbermejo_riego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_riego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_riego/datapackage.json`).
