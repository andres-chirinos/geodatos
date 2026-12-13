---
type: "Dataset"
title: "wildlife_refuge"
description: "Capa vectorial mapbiomas-venezuela:wildlife_refuge de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_refuge/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:wildlife_refuge en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_refuge/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "wildlife_refuge"
    alt_label:
      - "mapbiomas-venezuela:wildlife_refuge"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19705
      sha256: "70c27d89e62c9ee8a50f7e3a0f093ab4e908dbfd2ca672a5759d06b29744fff5"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51699
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23620
      sha256: "ed93561296248a05736c1452469a086b9b2f4a2db5b766efe2b4fa3d358bfeb1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_refuge/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_refuge/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_refuge/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.555, 6.39, -63.4087, 15.871]
---

# wildlife_refuge

Capa vectorial mapbiomas-venezuela:wildlife_refuge de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:wildlife_refuge`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-71.555, 6.39, -63.4087, 15.871]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_refuge/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_wildlife_refuge`).
[^metadata]: Metadatos de mapbiomas-venezuela:wildlife_refuge en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_refuge/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_wildlife_refuge/datapackage.json`).
