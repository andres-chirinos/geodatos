---
type: "Dataset"
title: "political_level_4"
description: "Capa vectorial mapbiomas-peru:political_level_4 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_4/metadata.json"
    title: "Metadatos de mapbiomas-peru:political_level_4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "political_level_4"
    alt_label:
      - "mapbiomas-peru:political_level_4"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6970836
      sha256: "b546d28b87c893c41b83be9ad1938b1f209c517a069c2fdea9ad1cef994b2774"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33328472
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2663546
      sha256: "c6c8aa742536f20da25de7f8fc311a79ec87fc26df75976f023929283b895aca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_4/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_4/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.3285, -18.3506, -68.652, -0.0388]
---

# political_level_4

Capa vectorial mapbiomas-peru:political_level_4 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:political_level_4`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1866
- **Extensión WGS84:** `[-81.3285, -18.3506, -68.652, -0.0388]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_political_level_4`).
[^metadata]: Metadatos de mapbiomas-peru:political_level_4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_political_level_4/datapackage.json`).
