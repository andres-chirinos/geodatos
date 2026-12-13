---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Límite Cuenca, Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Tupiza ubicada en el departamento de Potosí, con una superficie aproximada de 2.313,62 Km2, a escala 1:250.000. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_limite/metadata.json"
    title: "Metadatos de geonode:criotupiza_limite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_limite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - Límite Cuenca, Bolivia"
    alt_label:
      - "geonode:criotupiza_limite"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 206678
      sha256: "7398af8737e380bcf2ef8c2b5ab56b2b801c8d44d6d3edc0857b541c550e3d3b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 439783
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44454
      sha256: "6854a08bb6adeb72deb6a16780c15de1674e74724deaf8524ef525390a6c042e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_limite/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_limite/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_limite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.32178, -21.517297, -65.657074, -21.061343]
---

# Plan Director Cuenca Río Tupiza - Límite Cuenca, Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Tupiza ubicada en el departamento de Potosí, con una superficie aproximada de 2.313,62 Km2, a escala 1:250.000. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criotupiza_limite`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.32178, -21.517297, -65.657074, -21.061343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_limite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criotupiza_limite`).
[^metadata]: Metadatos de geonode:criotupiza_limite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_limite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criotupiza_limite/datapackage.json`).
