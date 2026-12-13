---
type: "Dataset"
title: "indigenous_territory"
description: "Capa vectorial mapbiomas-ecuador:indigenous_territory de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_indigenous_territory/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:indigenous_territory en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_indigenous_territory/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_territory"
    alt_label:
      - "mapbiomas-ecuador:indigenous_territory"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1189860
      sha256: "772952748660766ca68d93db9c34be220fd7ed9b6f84dbc5030f95c28836b29e"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5735595
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 558303
      sha256: "0f8fba010e2fb440e555e5dbfff44213f4e93d7bce6f5990fcb3e84aa5657bd0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_indigenous_territory/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_indigenous_territory/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_indigenous_territory/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.8476, -4.8669, -75.2145, 1.4064]
---

# indigenous_territory

Capa vectorial mapbiomas-ecuador:indigenous_territory de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:indigenous_territory`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 664
- **Extensión WGS84:** `[-80.8476, -4.8669, -75.2145, 1.4064]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_indigenous_territory/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_indigenous_territory`).
[^metadata]: Metadatos de mapbiomas-ecuador:indigenous_territory en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_indigenous_territory/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_indigenous_territory/datapackage.json`).
