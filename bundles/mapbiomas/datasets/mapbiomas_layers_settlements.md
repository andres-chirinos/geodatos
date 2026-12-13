---
type: "Dataset"
title: "settlements"
description: "Capa vectorial mapbiomas-layers:settlements de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_settlements"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_settlements)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_settlements/metadata.json"
    title: "Metadatos de mapbiomas-layers:settlements en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_settlements/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "settlements"
    alt_label:
      - "mapbiomas-layers:settlements"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_settlements"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_settlements/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8522584
      sha256: "3b83d6504da4883b1181853e7247db88f7ec3b434e33282e8dd3730d881fbd1e"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_settlements/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43841309
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_settlements/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2162753
      sha256: "585ce39157e19af3c987352e9b282379718b9c6f2bfc0d82d42bd7d7d0ec0975"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_settlements/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_settlements/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_settlements/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5131, -32.2119, -34.8105, 3.9592]
---

# settlements

Capa vectorial mapbiomas-layers:settlements de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:settlements`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_settlements`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_settlements)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 7182
- **Extensión WGS84:** `[-73.5131, -32.2119, -34.8105, 3.9592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_settlements/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_settlements) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_settlements`).
[^metadata]: Metadatos de mapbiomas-layers:settlements en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_settlements/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_settlements/datapackage.json`).
