---
type: "Dataset"
title: "biosphere_reserve"
description: "Capa vectorial mapbiomas-layers:biosphere_reserve de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biosphere_reserve/metadata.json"
    title: "Metadatos de mapbiomas-layers:biosphere_reserve en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biosphere_reserve/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "biosphere_reserve"
    alt_label:
      - "mapbiomas-layers:biosphere_reserve"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3292516
      sha256: "499d2901d8c358c02c86bdf8e13c033adc896cdddbb69bd6a2b023046c2d7f2e"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12220771
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 452571
      sha256: "a05b85828080ba4cd14a0cafc81a189debcf1016559695811239dbd7f74a5eae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biosphere_reserve/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biosphere_reserve/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biosphere_reserve/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1396, -33.886, -28.6754, 0.9849]
---

# biosphere_reserve

Capa vectorial mapbiomas-layers:biosphere_reserve de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:biosphere_reserve`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.1396, -33.886, -28.6754, 0.9849]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biosphere_reserve/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_biosphere_reserve`).
[^metadata]: Metadatos de mapbiomas-layers:biosphere_reserve en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biosphere_reserve/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_biosphere_reserve/datapackage.json`).
