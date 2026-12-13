---
type: "Dataset"
title: "river-basins-static-layer"
description: "Capa vectorial mapbiomas-arida:river-basins-static-layer de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_river_basins_static_layer/metadata.json"
    title: "Metadatos de mapbiomas-arida:river-basins-static-layer en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_river_basins_static_layer/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "river-basins-static-layer"
    alt_label:
      - "mapbiomas-arida:river-basins-static-layer"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1128119
      sha256: "39d54a879ec23437a874abc014ae83f83872f2eddbc8ebeae9176ff4a3816673"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6331107
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 522702
      sha256: "d686e8debbe1304d1f0c03f44176e8c6f79fd71cf9c640012c037a33368d03f4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_river_basins_static_layer/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_river_basins_static_layer/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_river_basins_static_layer/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9909, -33.7509, -34.7932, 5.2722]
---

# river-basins-static-layer

Capa vectorial mapbiomas-arida:river-basins-static-layer de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:river-basins-static-layer`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 95
- **Extensión WGS84:** `[-73.9909, -33.7509, -34.7932, 5.2722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_river_basins_static_layer/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_river_basins_static_layer`).
[^metadata]: Metadatos de mapbiomas-arida:river-basins-static-layer en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_river_basins_static_layer/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_river_basins_static_layer/datapackage.json`).
