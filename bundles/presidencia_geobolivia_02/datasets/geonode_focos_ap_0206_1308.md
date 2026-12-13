---
type: "Dataset"
title: "focos_ap_0206_1308"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ap_0206_1308/metadata.json"
    title: "Metadatos de geonode:focos_ap_0206_1308 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ap_0206_1308/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "focos_ap_0206_1308"
    alt_label:
      - "geonode:focos_ap_0206_1308"
      - "geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35895
      sha256: "58fd809dce07bfc92d7bef7e28b156b1f10f717805b7ceff2098e902e9cdcbcf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 262977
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ap_0206_1308/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ap_0206_1308/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ap_0206_1308/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.06444, -21.98357, -58.27065, -9.84922]
---

# focos_ap_0206_1308

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:focos_ap_0206_1308`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 599
- **Extensión WGS84:** `[-69.06444, -21.98357, -58.27065, -9.84922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ap_0206_1308/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ap_0206_1308`).
[^metadata]: Metadatos de geonode:focos_ap_0206_1308 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ap_0206_1308/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ap_0206_1308/datapackage.json`).
