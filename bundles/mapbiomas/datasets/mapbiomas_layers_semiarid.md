---
type: "Dataset"
title: "semiarid"
description: "Capa vectorial mapbiomas-layers:semiarid de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_semiarid/metadata.json"
    title: "Metadatos de mapbiomas-layers:semiarid en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_semiarid/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "semiarid"
    alt_label:
      - "mapbiomas-layers:semiarid"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 820978
      sha256: "90d9d4259069fdca4b021b4cc7d142d90775ae8f520e01e683de9617fa073d5d"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3311551
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 133863
      sha256: "18968a97f89ebed6af1e21a49d9d3e60355c4805ec35eef1edd28dad7085a4f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_semiarid/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_semiarid/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_semiarid/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-46.5773, -20.2061, -34.9854, -2.6757]
---

# semiarid

Capa vectorial mapbiomas-layers:semiarid de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:semiarid`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-46.5773, -20.2061, -34.9854, -2.6757]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_semiarid/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_semiarid`).
[^metadata]: Metadatos de mapbiomas-layers:semiarid en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_semiarid/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_semiarid/datapackage.json`).
