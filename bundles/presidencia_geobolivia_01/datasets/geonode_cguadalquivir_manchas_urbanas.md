---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Zonas Urbanas_ Bolivia"
description: "Estructuras urbanas mayores a dos hectáreas en la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a diciembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_manchas_urbanas/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_manchas_urbanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_manchas_urbanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Zonas Urbanas_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_manchas_urbanas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21183
      sha256: "76bb2c73ddf5b6e7108249df901e8a1ce54c90d54120fa2d5f000b9f3a9eafda"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43269
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32730
      sha256: "d8ba1e818ff64dbc250e96f7489a4e8d51b58a7d33a8e5049b6ca9c3ff39478d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_manchas_urbanas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_manchas_urbanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_manchas_urbanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.913552, -21.904113, -64.597661, -21.328618]
---

# Plan Director de la Cuenca Río Guadalquivir - Zonas Urbanas_ Bolivia

Estructuras urbanas mayores a dos hectáreas en la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a diciembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_manchas_urbanas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-64.913552, -21.904113, -64.597661, -21.328618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_manchas_urbanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_manchas_urbanas`).
[^metadata]: Metadatos de geonode:cguadalquivir_manchas_urbanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_manchas_urbanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_manchas_urbanas/datapackage.json`).
