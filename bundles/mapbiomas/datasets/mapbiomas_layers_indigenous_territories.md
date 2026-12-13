---
type: "Dataset"
title: "indigenous_territories"
description: "Capa vectorial mapbiomas-layers:indigenous_territories de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_indigenous_territories/metadata.json"
    title: "Metadatos de mapbiomas-layers:indigenous_territories en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_indigenous_territories/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_territories"
    alt_label:
      - "mapbiomas-layers:indigenous_territories"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6001277
      sha256: "fd564ece4bd43fc1b1e8b65d8a5b1fda3f52f6606f277e8c22de35cbc8d7b471"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32694033
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1021191
      sha256: "7efb1da9a9dbe8470c7f5ea906213577e0ba17bcdfe8563ab7fc3192e8462dde"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_indigenous_territories/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_indigenous_territories/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_indigenous_territories/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.7252, -31.2052, -34.929, 5.2721]
---

# indigenous_territories

Capa vectorial mapbiomas-layers:indigenous_territories de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:indigenous_territories`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 627
- **Extensión WGS84:** `[-73.7252, -31.2052, -34.929, 5.2721]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_indigenous_territories/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_indigenous_territories`).
[^metadata]: Metadatos de mapbiomas-layers:indigenous_territories en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_indigenous_territories/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_indigenous_territories/datapackage.json`).
