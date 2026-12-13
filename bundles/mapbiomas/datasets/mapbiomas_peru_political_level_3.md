---
type: "Dataset"
title: "political_level_3"
description: "Capa vectorial mapbiomas-peru:political_level_3 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_3/metadata.json"
    title: "Metadatos de mapbiomas-peru:political_level_3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political_level_3"
    alt_label:
      - "mapbiomas-peru:political_level_3"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3398155
      sha256: "9bed72deb217b619d28fbb2f3ff5ffa0670c35f2d2658df04c1f57772a2b9986"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15001959
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 871127
      sha256: "bc681ab30636ab6d8f73cc8ccb251207b84f0b64aebf383a27d4ac7e3f7b159e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_3/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_3/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.3285, -18.3506, -68.652, -0.0388]
---

# political_level_3

Capa vectorial mapbiomas-peru:political_level_3 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:political_level_3`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 196
- **Extensión WGS84:** `[-81.3285, -18.3506, -68.652, -0.0388]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_3`).
[^metadata]: Metadatos de mapbiomas-peru:political_level_3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_3/datapackage.json`).
