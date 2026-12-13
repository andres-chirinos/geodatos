---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Comunidades_ Bolivia"
description: "El mapa muestra la cobertura de la población por comunidades del INE según censo 2012, ubicados dentro de la Cuenca del Rio Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_comunidades/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_comunidades en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_comunidades/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Comunidades_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_comunidades"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14006
      sha256: "26bf6fe2fd9ae60c4c66a47522946cd3f0d472ecbcd1f1519a5167458183e5f9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58525
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40460
      sha256: "e71cf5b4caa33c24dcd0cd6b0bf8781646bc6d3589443bf467a4307e599b282c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_comunidades/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_comunidades/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_comunidades/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.984261, -22.00111, -64.433248, -21.218056]
---

# Plan Director de la Cuenca Río Guadalquivir - Comunidades_ Bolivia

El mapa muestra la cobertura de la población por comunidades del INE según censo 2012, ubicados dentro de la Cuenca del Rio Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_comunidades`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 160
- **Extensión WGS84:** `[-64.984261, -22.00111, -64.433248, -21.218056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_comunidades/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_comunidades`).
[^metadata]: Metadatos de geonode:cguadalquivir_comunidades en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_comunidades/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_comunidades/datapackage.json`).
