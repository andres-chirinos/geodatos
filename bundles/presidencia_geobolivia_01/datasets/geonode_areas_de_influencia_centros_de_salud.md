---
type: "Dataset"
title: "areas_de_influencia_centros_de_salud"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_centros_de_salud/metadata.json"
    title: "Metadatos de geonode:areas_de_influencia_centros_de_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_centros_de_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "areas_de_influencia_centros_de_salud"
    alt_label:
      - "geonode:areas_de_influencia_centros_de_salud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3608325
      sha256: "59285022a61ee4e532d95e9e9f65c41367cb417dc249c9d3bd2d0dd82ddc516f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11380339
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_centros_de_salud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_centros_de_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_centros_de_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.582623, -22.869508, -57.69331, -9.686401]
---

# areas_de_influencia_centros_de_salud

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:areas_de_influencia_centros_de_salud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3205
- **Extensión WGS84:** `[-69.582623, -22.869508, -57.69331, -9.686401]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_centros_de_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_de_influencia_centros_de_salud`).
[^metadata]: Metadatos de geonode:areas_de_influencia_centros_de_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_centros_de_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_de_influencia_centros_de_salud/datapackage.json`).
