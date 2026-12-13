---
type: "Dataset"
title: "focos_ramsar_0206_2708"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2708/metadata.json"
    title: "Metadatos de geonode:focos_ramsar_0206_2708 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2708/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "focos_ramsar_0206_2708"
    alt_label:
      - "geonode:focos_ramsar_0206_2708"
      - "geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15759
      sha256: "bf9b7aa55a47c65b001baa8ad235be9e0b83dda7c696e6e584c55dc6230523be"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 76177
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2708/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2708/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2708/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11569, -21.90932, -57.73134, -10.84366]
---

# focos_ramsar_0206_2708

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:focos_ramsar_0206_2708`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 178
- **Extensión WGS84:** `[-69.11569, -21.90932, -57.73134, -10.84366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2708/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_ramsar_0206_2708`).
[^metadata]: Metadatos de geonode:focos_ramsar_0206_2708 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2708/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_ramsar_0206_2708/datapackage.json`).
