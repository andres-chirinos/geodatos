---
type: "Dataset"
title: "comunidades_acceso_salud"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_acceso_salud/metadata.json"
    title: "Metadatos de geonode:comunidades_acceso_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_acceso_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "comunidades_acceso_salud"
    alt_label:
      - "geonode:comunidades_acceso_salud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 894259
      sha256: "14c663cebc5b89639aa7e16e349ef0c6423ae8f5c192dc4e0146b05f36349e4c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5864340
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_acceso_salud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_acceso_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_acceso_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.636041, -22.8517, -57.505953, -9.788782]
---

# comunidades_acceso_salud

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:comunidades_acceso_salud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18261
- **Extensión WGS84:** `[-69.636041, -22.8517, -57.505953, -9.788782]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_acceso_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidades_acceso_salud`).
[^metadata]: Metadatos de geonode:comunidades_acceso_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_acceso_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidades_acceso_salud/datapackage.json`).
