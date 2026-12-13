---
type: "Dataset"
title: "state_protected_area_sustainable_use"
description: "Capa vectorial mapbiomas-brasil:state_protected_area_sustainable_use de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state_protected_area_sustainable_use/metadata.json"
    title: "Metadatos de mapbiomas-brasil:state_protected_area_sustainable_use en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state_protected_area_sustainable_use/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "state_protected_area_sustainable_use"
    alt_label:
      - "mapbiomas-brasil:state_protected_area_sustainable_use"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3443648
      sha256: "f2e2d3319c0599322718f6c46678951ca96176b9bd3027bcb7515f10556042c0"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15428161
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 456713
      sha256: "c20d1e7b4c4e075d1c64b93d8aa732252753647ca5a662bb98b1cb0af4dfd67d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state_protected_area_sustainable_use/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state_protected_area_sustainable_use/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state_protected_area_sustainable_use/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.0702, -30.7936, -34.4917, 3.7932]
---

# state_protected_area_sustainable_use

Capa vectorial mapbiomas-brasil:state_protected_area_sustainable_use de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:state_protected_area_sustainable_use`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 726
- **Extensión WGS84:** `[-73.0702, -30.7936, -34.4917, 3.7932]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state_protected_area_sustainable_use/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_state_protected_area_sustainable_use`).
[^metadata]: Metadatos de mapbiomas-brasil:state_protected_area_sustainable_use en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state_protected_area_sustainable_use/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_state_protected_area_sustainable_use/datapackage.json`).
