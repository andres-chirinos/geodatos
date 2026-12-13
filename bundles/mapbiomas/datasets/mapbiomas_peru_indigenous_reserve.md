---
type: "Dataset"
title: "indigenous_reserve"
description: "Capa vectorial mapbiomas-peru:indigenous_reserve de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_indigenous_reserve/metadata.json"
    title: "Metadatos de mapbiomas-peru:indigenous_reserve en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_indigenous_reserve/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_reserve"
    alt_label:
      - "mapbiomas-peru:indigenous_reserve"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 205591
      sha256: "dd2bc9202441f51daca628980ec52b99a3bcf083259d135edf0c3f4d48db8ab9"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 732853
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56200
      sha256: "6b3062b2172b06dc490ae82ba0f357e04b73a8657a90fc90618b642d80ab1d30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_indigenous_reserve/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_indigenous_reserve/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_indigenous_reserve/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.9379, -11.0149, -71.161, -1.0343]
---

# indigenous_reserve

Capa vectorial mapbiomas-peru:indigenous_reserve de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:indigenous_reserve`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-75.9379, -11.0149, -71.161, -1.0343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_indigenous_reserve/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_indigenous_reserve`).
[^metadata]: Metadatos de mapbiomas-peru:indigenous_reserve en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_indigenous_reserve/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_indigenous_reserve/datapackage.json`).
