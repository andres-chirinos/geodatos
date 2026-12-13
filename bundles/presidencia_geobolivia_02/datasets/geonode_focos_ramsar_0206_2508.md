---
type: "Dataset"
title: "focos_ramsar_0206_2508"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2508/metadata.json"
    title: "Metadatos de geonode:focos_ramsar_0206_2508 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2508/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "focos_ramsar_0206_2508"
    alt_label:
      - "geonode:focos_ramsar_0206_2508"
      - "geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15384
      sha256: "c9db43f2e2cd812c3dbd719deda94eb7d603d6083422cd8a5f449105f3cfb77c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73242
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2508/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2508/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2508/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11569, -21.90932, -57.73134, -10.84366]
---

# focos_ramsar_0206_2508

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:focos_ramsar_0206_2508`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 171
- **Extensión WGS84:** `[-69.11569, -21.90932, -57.73134, -10.84366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2508/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2508`).
[^metadata]: Metadatos de geonode:focos_ramsar_0206_2508 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2508/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2508/datapackage.json`).
