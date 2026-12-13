---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Botaderos_ Bolivia"
description: "El mapa muestra los 14 botaderos que se hallan en la Cuenca Katari y Lago Menor del Titicaca, son lugares donde de forma irregular se arrojan y amontonan los desecho. Información del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_botaderos/metadata.json"
    title: "Metadatos de geonode:ckylmt_botaderos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_botaderos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Botaderos_ Bolivia"
    alt_label:
      - "geonode:ckylmt_botaderos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5132
      sha256: "81fbd8445aa4bfa2693934778dc925fc272c37aee20aa10ef4671076ae7d2bbb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6450
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24958
      sha256: "7573c6837ca1a62ebff2709678e7f32025bfbd2b4d88c66207a776af6f027f2c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_botaderos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_botaderos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_botaderos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11315, -16.927527, -68.115914, -16.183621]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Botaderos_ Bolivia

El mapa muestra los 14 botaderos que se hallan en la Cuenca Katari y Lago Menor del Titicaca, son lugares donde de forma irregular se arrojan y amontonan los desecho. Información del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_botaderos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.11315, -16.927527, -68.115914, -16.183621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_botaderos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_botaderos`).
[^metadata]: Metadatos de geonode:ckylmt_botaderos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_botaderos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_botaderos/datapackage.json`).
