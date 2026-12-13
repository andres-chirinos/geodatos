---
type: "Dataset"
title: "ecorregions_dinerstein"
description: "Capa vectorial mapbiomas-paraguay:ecorregions_dinerstein de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_dinerstein/metadata.json"
    title: "Metadatos de mapbiomas-paraguay:ecorregions_dinerstein en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_dinerstein/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ecorregions_dinerstein"
    alt_label:
      - "mapbiomas-paraguay:ecorregions_dinerstein"
      - "geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 140956
      sha256: "c1fc33b80c1fd349d70e3f06fe1914fc4e034e8366956de7bb9ebf24567526b2"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 501829
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88804
      sha256: "ffde6165b9fcaf16eb5ca0bb9cc7fe8dcd7ffd3ae85559201e93296f7aa15667"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_dinerstein/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_dinerstein/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_dinerstein/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.6438, -27.5715, -54.2571, -19.2896]
---

# ecorregions_dinerstein

Capa vectorial mapbiomas-paraguay:ecorregions_dinerstein de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-paraguay:ecorregions_dinerstein`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-62.6438, -27.5715, -54.2571, -19.2896]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_dinerstein/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ecorregions_dinerstein`).
[^metadata]: Metadatos de mapbiomas-paraguay:ecorregions_dinerstein en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_dinerstein/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ecorregions_dinerstein/datapackage.json`).
