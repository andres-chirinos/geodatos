---
type: "Dataset"
title: "titled_peasant_community"
description: "Capa vectorial mapbiomas-peru:titled_peasant_community de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_peasant_community/metadata.json"
    title: "Metadatos de mapbiomas-peru:titled_peasant_community en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_peasant_community/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "titled_peasant_community"
    alt_label:
      - "mapbiomas-peru:titled_peasant_community"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8640020
      sha256: "239cb0f22fa22525f302a6832f6ce47b19fff42116ee71c9cc82334f604d06d2"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46052354
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3310843
      sha256: "160b8829c68cded57f682fb9638c8eae3d8ba353e8495cf6f2e35e104970e027"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_peasant_community/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_peasant_community/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_peasant_community/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.2056, -18.0098, -68.9367, -2.9437]
---

# titled_peasant_community

Capa vectorial mapbiomas-peru:titled_peasant_community de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:titled_peasant_community`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 3956
- **Extensión WGS84:** `[-81.2056, -18.0098, -68.9367, -2.9437]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_peasant_community/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_peasant_community`).
[^metadata]: Metadatos de mapbiomas-peru:titled_peasant_community en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_peasant_community/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_peasant_community/datapackage.json`).
