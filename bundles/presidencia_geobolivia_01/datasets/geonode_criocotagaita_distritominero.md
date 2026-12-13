---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Distritos Mineros_ Bolivia"
description: "El mapa muestra la ubicación y la información relevante de los distritos mineros en la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_distritominero/metadata.json"
    title: "Metadatos de geonode:criocotagaita_distritominero en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_distritominero/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Distritos Mineros_ Bolivia"
    alt_label:
      - "geonode:criocotagaita_distritominero"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51961
      sha256: "b38b438f7416602128de13fc426e0cb70b6d5b05204230ed510b6bdd41cd3245"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 96260
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43599
      sha256: "1fe2d25125fdfe88e4eff2d31f961c5ae68a2dd4452cdf11e082f2e7fcd2fdb6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_distritominero/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_distritominero/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_distritominero/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370477, -21.367688, -65.53893, -20.346965]
---

# Plan Director Cuenca Río Cotagaita - Distritos Mineros_ Bolivia

El mapa muestra la ubicación y la información relevante de los distritos mineros en la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criocotagaita_distritominero`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-66.370477, -21.367688, -65.53893, -20.346965]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_distritominero/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_distritominero`).
[^metadata]: Metadatos de geonode:criocotagaita_distritominero en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_distritominero/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_distritominero/datapackage.json`).
