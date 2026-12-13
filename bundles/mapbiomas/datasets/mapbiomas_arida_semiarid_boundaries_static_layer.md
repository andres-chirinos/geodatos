---
type: "Dataset"
title: "semiarid-boundaries-static-layer"
description: "Capa vectorial mapbiomas-arida:semiarid-boundaries-static-layer de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_semiarid_boundaries_static_layer/metadata.json"
    title: "Metadatos de mapbiomas-arida:semiarid-boundaries-static-layer en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_semiarid_boundaries_static_layer/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "semiarid-boundaries-static-layer"
    alt_label:
      - "mapbiomas-arida:semiarid-boundaries-static-layer"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 548209
      sha256: "3c5fcfa8bdfdd45fff871830d486fa4a43e07a7dbc354968fce4f1b6623dfe91"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1994614
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 103603
      sha256: "7e38e0eeb6b0a39035c040c407e6d04b1c2bb7ba64de1ffc8ddca868b5a745b8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_semiarid_boundaries_static_layer/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_semiarid_boundaries_static_layer/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_semiarid_boundaries_static_layer/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-46.6171, -17.9952, -35.2635, -2.684]
---

# semiarid-boundaries-static-layer

Capa vectorial mapbiomas-arida:semiarid-boundaries-static-layer de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:semiarid-boundaries-static-layer`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-46.6171, -17.9952, -35.2635, -2.684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_semiarid_boundaries_static_layer/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_semiarid_boundaries_static_layer`).
[^metadata]: Metadatos de mapbiomas-arida:semiarid-boundaries-static-layer en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_semiarid_boundaries_static_layer/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_semiarid_boundaries_static_layer/datapackage.json`).
