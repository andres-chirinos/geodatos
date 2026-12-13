---
type: "Dataset"
title: "departmental_natural_protected_area"
description: "Capa vectorial mapbiomas-colombia:departmental_natural_protected_area de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_departmental_natural_protected_area/metadata.json"
    title: "Metadatos de mapbiomas-colombia:departmental_natural_protected_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_departmental_natural_protected_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "departmental_natural_protected_area"
    alt_label:
      - "mapbiomas-colombia:departmental_natural_protected_area"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4694085
      sha256: "dbbcced550e96c0c824150dd25eaa8c57ed066f6cf667821b556b2a0b116cb62"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38034986
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1248438
      sha256: "fd7d67431f96f858ed7f318a8e390ee8d7f902c1270c8bdc6a5e1828d5f62a42"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_departmental_natural_protected_area/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_departmental_natural_protected_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_departmental_natural_protected_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.6926, 0.458, -67.4338, 13.3512]
---

# departmental_natural_protected_area

Capa vectorial mapbiomas-colombia:departmental_natural_protected_area de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:departmental_natural_protected_area`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1462
- **Extensión WGS84:** `[-81.6926, 0.458, -67.4338, 13.3512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_departmental_natural_protected_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_departmental_natural_protected_area`).
[^metadata]: Metadatos de mapbiomas-colombia:departmental_natural_protected_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_departmental_natural_protected_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_departmental_natural_protected_area/datapackage.json`).
