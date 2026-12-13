---
type: "Dataset"
title: "watershed"
description: "Capa vectorial mapbiomas-venezuela:watershed de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_watershed/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:watershed en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_watershed/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "watershed"
    alt_label:
      - "mapbiomas-venezuela:watershed"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2495026
      sha256: "66f8c03874f4c027ac309911ae70266d6148d73abb068a43da15a09289c40730"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16150137
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 888601
      sha256: "73f61faad947a3ad6d5e5d5c8514c55b36160342790463128d61863047bb1302"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_watershed/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_watershed/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_watershed/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.3668, 0.6469, -59.7404, 12.1969]
---

# watershed

Capa vectorial mapbiomas-venezuela:watershed de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:watershed`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 117
- **Extensión WGS84:** `[-73.3668, 0.6469, -59.7404, 12.1969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_watershed/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_watershed`).
[^metadata]: Metadatos de mapbiomas-venezuela:watershed en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_watershed/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_watershed/datapackage.json`).
