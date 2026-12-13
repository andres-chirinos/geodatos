---
type: "Dataset"
title: "titled_native_community"
description: "Capa vectorial mapbiomas-peru:titled_native_community de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_native_community/metadata.json"
    title: "Metadatos de mapbiomas-peru:titled_native_community en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_native_community/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "titled_native_community"
    alt_label:
      - "mapbiomas-peru:titled_native_community"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4088289
      sha256: "7fb508ec044ea00bb14cf7bef1733edf9599ec9c7f522bedb1ca546382cfcd18"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23003165
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1529489
      sha256: "e2984b4daf96e90fdeee3583dd44a1c8471547f16b1902a81111cea42ae133ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_native_community/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_native_community/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_native_community/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.9151, -13.174, -68.6723, -0.0422]
---

# titled_native_community

Capa vectorial mapbiomas-peru:titled_native_community de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:titled_native_community`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1911
- **Extensión WGS84:** `[-78.9151, -13.174, -68.6723, -0.0422]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_native_community/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_titled_native_community`).
[^metadata]: Metadatos de mapbiomas-peru:titled_native_community en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_native_community/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_titled_native_community/datapackage.json`).
