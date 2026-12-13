---
type: "Dataset"
title: "isoyetas_prec_anual_sacaca"
description: "Capa vectorial geonode:isoyetas_prec_anual_sacaca de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_sacaca/metadata.json"
    title: "Metadatos de geonode:isoyetas_prec_anual_sacaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_sacaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "isoyetas_prec_anual_sacaca"
    alt_label:
      - "geonode:isoyetas_prec_anual_sacaca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58639
      sha256: "f7722e6c74975c87bd9383ef200e011c6bd2ff6fb0f6802153037760eb7df6ce"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 124678
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42953
      sha256: "534f29b8e501bb84e102d077ae69d503c28ce50ae88fea160837924df2205f15"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_sacaca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_sacaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_sacaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.567805, -18.394455, -66.138905, -17.905683]
---

# isoyetas_prec_anual_sacaca

Capa vectorial geonode:isoyetas_prec_anual_sacaca de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:isoyetas_prec_anual_sacaca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.567805, -18.394455, -66.138905, -17.905683]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_sacaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isoyetas_prec_anual_sacaca`).
[^metadata]: Metadatos de geonode:isoyetas_prec_anual_sacaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_sacaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isoyetas_prec_anual_sacaca/datapackage.json`).
