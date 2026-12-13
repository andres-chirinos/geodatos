---
type: "Dataset"
title: "marine_coastal_system"
description: "Capa vectorial mapbiomas-layers:marine_coastal_system de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_marine_coastal_system/metadata.json"
    title: "Metadatos de mapbiomas-layers:marine_coastal_system en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_marine_coastal_system/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "marine_coastal_system"
    alt_label:
      - "mapbiomas-layers:marine_coastal_system"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1057081
      sha256: "fe9c92da59fe6f391da0a1c2b69fee9afdaef6efaa9e28ea769156c33f03e6ba"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3813973
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 116115
      sha256: "4f81e824177397696151a0f4196b6e2d50617be51b37536768498894e45ba304"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_marine_coastal_system/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_marine_coastal_system/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_marine_coastal_system/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-53.6644, -34.9594, -31.8277, 7.0538]
---

# marine_coastal_system

Capa vectorial mapbiomas-layers:marine_coastal_system de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:marine_coastal_system`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-53.6644, -34.9594, -31.8277, 7.0538]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_marine_coastal_system/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_marine_coastal_system`).
[^metadata]: Metadatos de mapbiomas-layers:marine_coastal_system en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_marine_coastal_system/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_marine_coastal_system/datapackage.json`).
