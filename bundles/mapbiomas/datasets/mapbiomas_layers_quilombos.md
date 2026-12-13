---
type: "Dataset"
title: "quilombos"
description: "Capa vectorial mapbiomas-layers:quilombos de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_quilombos/metadata.json"
    title: "Metadatos de mapbiomas-layers:quilombos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_quilombos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "quilombos"
    alt_label:
      - "mapbiomas-layers:quilombos"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 789150
      sha256: "f5219b7262ab7098a9cf8060e2f81bb0e01b87b628cf77cbc5097930201404f5"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4025407
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87058
      sha256: "9018ccc1864a1651f950ac5d2c44f8f23b24227634c41bee888428ad76477fb9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_quilombos/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_quilombos/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_quilombos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.1939, -31.6003, -34.8094, 3.8419]
---

# quilombos

Capa vectorial mapbiomas-layers:quilombos de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:quilombos`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 495
- **Extensión WGS84:** `[-64.1939, -31.6003, -34.8094, 3.8419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_quilombos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_quilombos`).
[^metadata]: Metadatos de mapbiomas-layers:quilombos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_quilombos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_quilombos/datapackage.json`).
