---
type: "Dataset"
title: "socio_bosque_program"
description: "Capa vectorial mapbiomas-ecuador:socio_bosque_program de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_socio_bosque_program/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:socio_bosque_program en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_socio_bosque_program/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "socio_bosque_program"
    alt_label:
      - "mapbiomas-ecuador:socio_bosque_program"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1832240
      sha256: "c8d38be62796ae6c2bbef60af84a80808068c2b3463d0fd6f328da56e7e2e046"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11351422
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 804363
      sha256: "92cefb69294dd3f9e4e00881a5e68a7a773f8baf4ca748a4d6a0f95c83aa9f35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_socio_bosque_program/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_socio_bosque_program/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_socio_bosque_program/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.78, -4.9669, -75.2159, 1.4087]
---

# socio_bosque_program

Capa vectorial mapbiomas-ecuador:socio_bosque_program de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:socio_bosque_program`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 2725
- **Extensión WGS84:** `[-80.78, -4.9669, -75.2159, 1.4087]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_socio_bosque_program/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_socio_bosque_program`).
[^metadata]: Metadatos de mapbiomas-ecuador:socio_bosque_program en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_socio_bosque_program/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_socio_bosque_program/datapackage.json`).
