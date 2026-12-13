---
type: "Dataset"
title: "watershed_otto_4"
description: "Capa vectorial mapbiomas-ecuador:watershed_otto_4 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_4/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:watershed_otto_4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "watershed_otto_4"
    alt_label:
      - "mapbiomas-ecuador:watershed_otto_4"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1706181
      sha256: "ca574b8484fccd2a5b7187a0f825be5e9b31dd7ffe7826867b56053719e59771"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8946380
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 422388
      sha256: "bfb376aeefccb21312012ac91027359a6e38b7774c4693386ce5173b8c5eee31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_4/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_4/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-91.6618, -5.0156, -75.189, 1.4696]
---

# watershed_otto_4

Capa vectorial mapbiomas-ecuador:watershed_otto_4 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:watershed_otto_4`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-91.6618, -5.0156, -75.189, 1.4696]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_4`).
[^metadata]: Metadatos de mapbiomas-ecuador:watershed_otto_4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_4/datapackage.json`).
