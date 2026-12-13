---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Comunidades, Bolivia"
description: "Cobertura de la población por comunidades del INE según censo 2012, ubicados dentro de la Cuenca del Rio Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_comunidades_377fc6e5/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_comunidades_377fc6e5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_comunidades_377fc6e5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Comunidades, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_comunidades_377fc6e5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13497
      sha256: "cd894b384a3237c6f35bc3a7dffe87c852037ad538033c56469a4aba39da6dcb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60657
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40384
      sha256: "fb2c5d9ab53cd02b3f6464dd9db5edd18fd530236def5aaaced551c84c329b9e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_comunidades_377fc6e5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_comunidades_377fc6e5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_comunidades_377fc6e5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.984261, -22.00111, -64.433248, -21.218056]
---

# Plan Director de la Cuenca Río Guadalquivir - Comunidades, Bolivia

Cobertura de la población por comunidades del INE según censo 2012, ubicados dentro de la Cuenca del Rio Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_comunidades_377fc6e5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 160
- **Extensión WGS84:** `[-64.984261, -22.00111, -64.433248, -21.218056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_comunidades_377fc6e5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_comunidades_377fc6e5`).
[^metadata]: Metadatos de geonode:cguadalquivir_comunidades_377fc6e5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_comunidades_377fc6e5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_comunidades_377fc6e5/datapackage.json`).
