---
type: "Dataset"
title: "forest_concessions"
description: "Capa vectorial mapbiomas-layers:forest_concessions de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_forest_concessions/metadata.json"
    title: "Metadatos de mapbiomas-layers:forest_concessions en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_forest_concessions/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "forest_concessions"
    alt_label:
      - "mapbiomas-layers:forest_concessions"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 100630
      sha256: "8ba92325b1695d1351fb65632518426b4f6c6f5ef8e8ac03a2d4222d6dc25733"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 328461
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39873
      sha256: "4421057dd1faddfa4179f8fde8eb7c7860009324bcdfcbec1733bb42ba51b4b5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_forest_concessions/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_forest_concessions/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_forest_concessions/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.2029, -9.4627, -51.3674, 1.8642]
---

# forest_concessions

Capa vectorial mapbiomas-layers:forest_concessions de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:forest_concessions`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-63.2029, -9.4627, -51.3674, 1.8642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_forest_concessions/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_forest_concessions`).
[^metadata]: Metadatos de mapbiomas-layers:forest_concessions en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_forest_concessions/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_forest_concessions/datapackage.json`).
