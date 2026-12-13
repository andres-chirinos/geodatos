---
type: "Dataset"
title: "watershed_otto_3"
description: "Capa vectorial mapbiomas-ecuador:watershed_otto_3 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_3/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:watershed_otto_3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "watershed_otto_3"
    alt_label:
      - "mapbiomas-ecuador:watershed_otto_3"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1302126
      sha256: "d441baa17edf0609f7860a63b5e8ebc4fc56412c1bbc57bee70988986ff3313a"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7071411
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 260536
      sha256: "d39a34b2274d0d3c3c293dc68be76caa5a17000d70f41bb327d9ca454a75fd39"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_3/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_3/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-91.6618, -5.0156, -75.189, 1.4696]
---

# watershed_otto_3

Capa vectorial mapbiomas-ecuador:watershed_otto_3 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:watershed_otto_3`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-91.6618, -5.0156, -75.189, 1.4696]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_watershed_otto_3`).
[^metadata]: Metadatos de mapbiomas-ecuador:watershed_otto_3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_watershed_otto_3/datapackage.json`).
