---
type: "Dataset"
title: "comunidades_con_acceso_a_educacion"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_con_acceso_a_educacion/metadata.json"
    title: "Metadatos de geonode:comunidades_con_acceso_a_educacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_con_acceso_a_educacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "comunidades_con_acceso_a_educacion"
    alt_label:
      - "geonode:comunidades_con_acceso_a_educacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 927267
      sha256: "f9506c96f6bc7e3f6f14ecc720478728f0277151f538b0f3b6467b5f49833757"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6037691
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_con_acceso_a_educacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_con_acceso_a_educacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_con_acceso_a_educacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.636041, -22.8517, -57.505953, -9.699599]
---

# comunidades_con_acceso_a_educacion

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:comunidades_con_acceso_a_educacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18261
- **Extensión WGS84:** `[-69.636041, -22.8517, -57.505953, -9.699599]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_con_acceso_a_educacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_con_acceso_a_educacion`).
[^metadata]: Metadatos de geonode:comunidades_con_acceso_a_educacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_con_acceso_a_educacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_con_acceso_a_educacion/datapackage.json`).
