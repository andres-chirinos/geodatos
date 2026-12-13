---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Botaderos, Bolivia"
description: "Información geoespacial de los 14 botaderos que se hallan en la Cuenca Katari y Lago Menor del Titicaca, son lugares donde de forma irregular se arrojan y amontonan los desecho. Información del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_botaderos_aa24e2c4/metadata.json"
    title: "Metadatos de geonode:ckylmt_botaderos_aa24e2c4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_botaderos_aa24e2c4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Botaderos, Bolivia"
    alt_label:
      - "geonode:ckylmt_botaderos_aa24e2c4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5234
      sha256: "3b36fe3221f9ed3665522f30b1d87a824a1b03631129e06e3734090dba118774"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6637
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24958
      sha256: "7573c6837ca1a62ebff2709678e7f32025bfbd2b4d88c66207a776af6f027f2c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_botaderos_aa24e2c4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_botaderos_aa24e2c4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_botaderos_aa24e2c4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11315, -16.927527, -68.115914, -16.183621]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Botaderos, Bolivia

Información geoespacial de los 14 botaderos que se hallan en la Cuenca Katari y Lago Menor del Titicaca, son lugares donde de forma irregular se arrojan y amontonan los desecho. Información del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_botaderos_aa24e2c4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.11315, -16.927527, -68.115914, -16.183621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_botaderos_aa24e2c4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_botaderos_aa24e2c4`).
[^metadata]: Metadatos de geonode:ckylmt_botaderos_aa24e2c4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_botaderos_aa24e2c4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_botaderos_aa24e2c4/datapackage.json`).
